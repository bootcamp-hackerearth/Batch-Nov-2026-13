from datetime import datetime, timedelta, timezone
from decimal import Decimal, ROUND_CEILING
from math import ceil
from uuid import uuid4

from sqlalchemy import delete, select

from extensions import db
from models.item import Item
from models.bom_line import bom_line
from models.mps_line import mps_line
from models.inventory import inventory
from models.mrp_run import mrp_run
from models.requirement import requirement
from models.exception import exception


def to_decimal(value):
    return Decimal("0") if value is None else Decimal(str(value))


def get_week_start(value):
    return value - timedelta(days=value.weekday())


def calculate_release_week(week_start, lead_time_days):
    lead_weeks = ceil((lead_time_days or 0) / 7)
    return week_start - timedelta(weeks=lead_weeks)


def has_bom_cycle(graph):
    """Return True when the directed parent -> child BOM graph has a cycle."""
    visiting = set()
    visited = set()

    def visit(node):
        if node in visiting:
            return True
        if node in visited:
            return False
        visiting.add(node)
        for child in graph.get(node, []):
            if visit(child):
                return True
        visiting.remove(node)
        visited.add(node)
        return False

    return any(visit(node) for node in graph)


def calculate_lot_size(net_quantity, item):
    net_quantity = to_decimal(net_quantity)
    if net_quantity <= 0:
        return Decimal("0")

    rule = item.lot_size_rule
    if rule == "L4L":
        planned = net_quantity
    elif rule == "FOQ":
        foq = to_decimal(getattr(item, "foq_qty", None))
        if foq <= 0:
            raise ValueError(f"Invalid FOQ quantity for {item.item_id}")
        planned = (net_quantity / foq).to_integral_value(
            rounding=ROUND_CEILING
        ) * foq
    elif rule == "POQ":
        raise ValueError("POQ requires period-based lot sizing")
    else:
        raise ValueError(f"Unsupported lot size rule: {rule}")

    # R-03: order quantities are whole units; F-05: honour minimum order qty.
    planned = planned.to_integral_value(rounding=ROUND_CEILING)
    moq = to_decimal(getattr(item, "moq", None))
    if moq > 0 and planned < moq:
        planned = moq.to_integral_value(rounding=ROUND_CEILING)
    return planned



def get_active_bom_lines(parent_item, week_start):
    query = select(bom_line).where(
        bom_line.c.parent_item == parent_item,
        bom_line.c.effective_from <= week_start,
        (bom_line.c.effective_to.is_(None)
         | (bom_line.c.effective_to >= week_start))
    ).order_by(bom_line.c.child_item)

    rows = db.session.execute(query).mappings().all()

    # Apply effectivity validation in Python as well.
    active_lines = [
        line for line in rows
        if line["effective_from"] <= week_start
        and (
            line["effective_to"] is None
            or line["effective_to"] >= week_start
        )
    ]

    return active_lines


def load_inventory():
    rows = db.session.execute(select(inventory)).mappings().all()
    return {
        row["item_id"]: {
            "on_hand": to_decimal(row["on_hand"]),
            "scheduled_receipts": row["scheduled_receipts"]
        }
        for row in rows
    }


def get_scheduled_receipt(receipt_data, week_start):
    if not receipt_data:
        return Decimal("0")
    week_key = week_start.isoformat()
    if isinstance(receipt_data, dict):
        return to_decimal(receipt_data.get(week_key, 0))
    if isinstance(receipt_data, list):
        return sum(
            (to_decimal(entry.get("quantity", 0))
             for entry in receipt_data
             if isinstance(entry, dict)
             and entry.get("week_start") == week_key),
            Decimal("0")
        )
    return Decimal("0")


def load_mps(start_date, end_date):
    rows = db.session.execute(
        select(mps_line).where(
            mps_line.c.week_start >= start_date,
            mps_line.c.week_start <= end_date
        )
    ).mappings().all()
    result = {}
    for row in rows:
        key = (row["item_id"], row["week_start"])
        result[key] = result.get(key, Decimal("0")) + to_decimal(row["quantity"])
    return result


def load_bom_relationships():
    rows = db.session.execute(select(bom_line)).mappings().all()
    parent_map = {}
    for line in rows:
        parents = parent_map.setdefault(line["child_item"], [])
        if line["parent_item"] not in parents:
            parents.append(line["parent_item"])
    for parents in parent_map.values():
        parents.sort()
    return parent_map


def calculate_gross_requirements(item, weeks, mps_data, parent_releases):
    gross_data = {
        week: to_decimal(mps_data.get((item.item_id, week), 0))
        for week in weeks
    }

    parent_lines = db.session.execute(
        select(bom_line).where(bom_line.c.child_item == item.item_id)
    ).mappings().all()

    parent_ids = sorted({line["parent_item"] for line in parent_lines})
    for parent_item in parent_ids:
        for week in weeks:
            parent_quantity = to_decimal(
                parent_releases.get((parent_item, week), 0)
            )
            if parent_quantity <= 0:
                continue
            for active_line in get_active_bom_lines(parent_item, week):
                if active_line["child_item"] != item.item_id:
                    continue
                qty_per = to_decimal(active_line["qty_per"])
                scrap_pct = to_decimal(active_line["scrap_pct"])
                gross_data[week] += (
                    parent_quantity * qty_per
                    * (Decimal("1") + scrap_pct / Decimal("100"))
                )
    return gross_data


def plan_l4l_or_foq(item, weeks, gross_data, scheduled_data, opening_balance):
    results = []
    projected_balance = to_decimal(opening_balance)
    safety_stock = to_decimal(getattr(item, "safety_stock", 0))
    lead_time_days = getattr(item, "lead_time_days", 0) or 0

    for week in weeks:
        gross = to_decimal(gross_data.get(week, 0))
        scheduled = to_decimal(scheduled_data.get(week, 0))
        available = projected_balance + scheduled
        net = max(Decimal("0"), gross + safety_stock - available)
        planned_receipt = calculate_lot_size(net, item)
        projected_balance = available + planned_receipt - gross
        release_week = (
            calculate_release_week(week, lead_time_days)
            if planned_receipt > 0 else None
        )
        results.append({
            "week_start": week,
            "gross": gross,
            "scheduled_receipts": scheduled,
            "projected_on_hand": projected_balance,
            "net": net,
            "planned_receipt": planned_receipt,
            "release_week": release_week
        })
    return results


def plan_poq(item, weeks, gross_data, scheduled_data, opening_balance):
    period = getattr(item, "poq_periods", None)
    if not isinstance(period, int) or period <= 0:
        raise ValueError(f"Invalid POQ period for {item.item_id}")

    results = []
    projected_balance = to_decimal(opening_balance)
    safety_stock = to_decimal(getattr(item, "safety_stock", 0))
    lead_time_days = getattr(item, "lead_time_days", 0) or 0
    index = 0

    while index < len(weeks):
        bucket = weeks[index:index + period]
        temporary_balance = projected_balance
        bucket_net = Decimal("0")

        for week in bucket:
            scheduled = to_decimal(scheduled_data.get(week, 0))
            gross = to_decimal(gross_data.get(week, 0))
            available = temporary_balance + scheduled
            net = max(Decimal("0"), gross + safety_stock - available)
            bucket_net += net
            temporary_balance = available - gross

        planned_receipt = bucket_net
        if planned_receipt > 0:
            planned_receipt = planned_receipt.to_integral_value(
                rounding=ROUND_CEILING
            )
            moq = to_decimal(getattr(item, "moq", None))
            if moq > 0 and planned_receipt < moq:
                planned_receipt = moq.to_integral_value(
                    rounding=ROUND_CEILING
                )

        for position, week in enumerate(bucket):
            gross = to_decimal(gross_data.get(week, 0))
            scheduled = to_decimal(scheduled_data.get(week, 0))
            available = projected_balance + scheduled
            week_receipt = planned_receipt if position == 0 else Decimal("0")
            net = max(Decimal("0"), gross + safety_stock - available)
            projected_balance = available + week_receipt - gross
            release_week = (
                calculate_release_week(week, lead_time_days)
                if week_receipt > 0 else None
            )
            results.append({
                "week_start": week,
                "gross": gross,
                "scheduled_receipts": scheduled,
                "projected_on_hand": projected_balance,
                "net": net,
                "planned_receipt": week_receipt,
                "release_week": release_week
            })
        index += period
    return results


def create_run_exceptions(run_id, item, item_results, parent_map, run_date):
    exception_rows = []
    parents = sorted(parent_map.get(item.item_id, []))
    earliest_parent = parents[0] if parents else None

    for result in item_results:
        net = to_decimal(result.get("net", 0))
        release_week = result.get("release_week")
        if net <= 0 or release_week is None:
            continue
        exception_type = "past_due" if release_week < run_date else "shortage"
        exception_rows.append({
            "exception_id": str(uuid4()),
            "run_id": run_id,
            "item_id": item.item_id,
            "week_start": result["week_start"],
            "type": exception_type,
            "quantity": net,
            "earliest_parent": earliest_parent,
            "message": (
                f"{item.item_id} short {net} units in week of "
                f"{result['week_start'].isoformat()}"
                + (f" for order {earliest_parent}" if earliest_parent else "")
            )
        })
    return exception_rows


def run_mrp(run_id):
    run_record = db.session.execute(
        select(mrp_run).where(mrp_run.c.run_id == run_id)
    ).mappings().first()
    if run_record is None:
        raise ValueError("MRP run not found")
    if run_record["status"] != "running":
        raise ValueError("MRP run is not running")

    try:
        horizon_weeks = run_record["horizon_weeks"]
        if not isinstance(horizon_weeks, int) or horizon_weeks <= 0:
            raise ValueError("Invalid planning horizon")
        if run_record["started_at"] is None:
            raise ValueError("Run start date is missing")

        run_date = run_record["started_at"].date()
        horizon_start = get_week_start(run_date)
        weeks = [
            horizon_start + timedelta(weeks=i)
            for i in range(horizon_weeks)
        ]
        horizon_end = weeks[-1]

        items = db.session.execute(select(Item)).scalars().all()
        items.sort(key=lambda item: (
            item.low_level_code if item.low_level_code is not None else 0,
            item.item_id
        ))

        all_bom = db.session.execute(select(bom_line)).mappings().all()
        graph = {item.item_id: [] for item in items}
        for line in all_bom:
            graph.setdefault(line["parent_item"], []).append(line["child_item"])
        if has_bom_cycle(graph):
            raise ValueError("BOM cycle detected")

        inventory_data = load_inventory()
        mps_data = load_mps(horizon_start, horizon_end)
        parent_map = load_bom_relationships()
        parent_releases = {}
        requirement_rows = []
        exception_rows = []

        # This implementation safely performs a full recalculation for both
        # modes until persisted change snapshots are available in the schema.
        db.session.execute(delete(requirement).where(requirement.c.run_id == run_id))
        db.session.execute(delete(exception).where(exception.c.run_id == run_id))

        for item in items:
            item_inventory = inventory_data.get(
                item.item_id,
                {"on_hand": Decimal("0"), "scheduled_receipts": {}}
            )
            opening_balance = item_inventory["on_hand"]
            scheduled_data = {
                week: get_scheduled_receipt(
                    item_inventory["scheduled_receipts"], week
                )
                for week in weeks
            }
            gross_data = calculate_gross_requirements(
                item, weeks, mps_data, parent_releases
            )
            if item.lot_size_rule == "POQ":
                item_results = plan_poq(
                    item, weeks, gross_data, scheduled_data, opening_balance
                )
            else:
                item_results = plan_l4l_or_foq(
                    item, weeks, gross_data, scheduled_data, opening_balance
                )

            for result in item_results:
                if result["planned_receipt"] > 0 and result["release_week"]:
                    key = (item.item_id, result["release_week"])
                    parent_releases[key] = (
                        parent_releases.get(key, Decimal("0"))
                        + result["planned_receipt"]
                    )
                requirement_rows.append({
                    "run_id": run_id,
                    "item_id": item.item_id,
                    "week_start": result["week_start"],
                    "gross": result["gross"],
                    "scheduled_receipts": result["scheduled_receipts"],
                    "projected_on_hand": result["projected_on_hand"],
                    "net": result["net"],
                    "planned_receipt": result["planned_receipt"],
                    "release_week": result["release_week"]
                })

            exception_rows.extend(create_run_exceptions(
                run_id, item, item_results, parent_map, run_date
            ))

        if requirement_rows:
            db.session.execute(requirement.insert(), requirement_rows)
        if exception_rows:
            db.session.execute(exception.insert(), exception_rows)

        db.session.execute(
            mrp_run.update().where(mrp_run.c.run_id == run_id).values(
                status="complete", finished_at=datetime.now(timezone.utc)
            )
        )
        db.session.commit()
        return {
            "run_id": run_id,
            "status": "complete",
            "horizon_weeks": horizon_weeks,
            "requirements_count": len(requirement_rows),
            "exceptions_count": len(exception_rows)
        }
    except Exception:
        db.session.rollback()
        db.session.execute(
            mrp_run.update().where(mrp_run.c.run_id == run_id).values(
                status="failed", finished_at=datetime.now(timezone.utc)
            )
        )
        db.session.commit()
        raise
