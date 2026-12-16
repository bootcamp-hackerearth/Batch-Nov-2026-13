
from datetime import datetime, timedelta, timezone
from decimal import Decimal, ROUND_CEILING
from math import ceil
from uuid import uuid4

from sqlalchemy import select, delete

from extensions import db

from models.item import Item
from models.bom_line import bom_line
from models.mps_line import mps_line
from models.inventory import inventory
from models.mrp_run import mrp_run
from models.requirement import requirement
from models.exception import exception


# ==================================================
# 1. COMMON HELPERS
# ==================================================

def to_decimal(value):
    if value is None:
        return Decimal("0")

    return Decimal(str(value))


def get_week_start(value):
    return value - timedelta(days=value.weekday())


def calculate_release_week(week_start, lead_time_days):
    lead_time_days = lead_time_days or 0
    lead_weeks = ceil(lead_time_days / 7)

    return week_start - timedelta(weeks=lead_weeks)


# ==================================================
# 2. LOT SIZE CALCULATION
# ==================================================

def calculate_lot_size(net_quantity, item):
    net_quantity = to_decimal(net_quantity)

    if net_quantity <= 0:
        return Decimal("0")

    rule = item.lot_size_rule

    if rule == "L4L":
        return net_quantity

    if rule == "FOQ":
        foq = to_decimal(item.foq_qty)

        if foq <= 0:
            raise ValueError(
                f"Invalid FOQ quantity for {item.item_id}"
            )

        multiples = (
            net_quantity / foq
        ).to_integral_value(rounding=ROUND_CEILING)

        return multiples * foq

    if rule == "POQ":
        raise ValueError(
            "POQ requires period-based lot sizing"
        )

    raise ValueError(
        f"Unsupported lot size rule: {rule}"
    )


# ==================================================
# 3. BOM EFFECTIVITY
# ==================================================

def get_active_bom_lines(parent_item, week_start):
    query = select(bom_line).where(
        bom_line.c.parent_item == parent_item
    )

    rows = db.session.execute(query).mappings().all()

    active_lines = []

    for line in rows:
        effective_from = line["effective_from"]
        effective_to = line["effective_to"]

        if effective_from is None:
            continue

        if effective_from <= week_start:
            if effective_to is None or effective_to >= week_start:
                active_lines.append(line)

    return active_lines


# ==================================================
# 4. LOAD INVENTORY
# ==================================================

def load_inventory():
    rows = db.session.execute(
        select(inventory)
    ).mappings().all()

    result = {}

    for row in rows:
        result[row["item_id"]] = {
            "on_hand": to_decimal(row["on_hand"]),
            "scheduled_receipts": row["scheduled_receipts"]
        }

    return result


def get_scheduled_receipt(receipt_data, week_start):
    if not receipt_data:
        return Decimal("0")

    week_key = week_start.isoformat()

    if isinstance(receipt_data, dict):
        return to_decimal(receipt_data.get(week_key, 0))

    if isinstance(receipt_data, list):
        total = Decimal("0")

        for entry in receipt_data:
            if not isinstance(entry, dict):
                continue

            if entry.get("week_start") == week_key:
                total += to_decimal(
                    entry.get("quantity", 0)
                )

        return total

    return Decimal("0")


# ==================================================
# 5. LOAD MPS
# ==================================================

def load_mps(start_date, end_date):
    query = select(mps_line).where(
        mps_line.c.week_start >= start_date,
        mps_line.c.week_start <= end_date
    )

    rows = db.session.execute(query).mappings().all()

    result = {}

    for row in rows:
        key = (row["item_id"], row["week_start"])

        result[key] = (
            result.get(key, Decimal("0"))
            + to_decimal(row["quantity"])
        )

    return result


# ==================================================
# 6. LOAD BOM RELATIONSHIPS
# ==================================================

def load_bom_relationships():
    rows = db.session.execute(
        select(bom_line)
    ).mappings().all()

    parent_map = {}

    for line in rows:
        child = line["child_item"]
        parent = line["parent_item"]

        parent_map.setdefault(child, [])

        if parent not in parent_map[child]:
            parent_map[child].append(parent)

    return parent_map


# ==================================================
# 7. CALCULATE GROSS REQUIREMENTS
# ==================================================

def calculate_gross_requirements(
    item,
    weeks,
    mps_data,
    parent_releases
):
    gross_data = {}

    # Start with MPS demand.
    for week in weeks:
        gross_data[week] = mps_data.get(
            (item.item_id, week),
            Decimal("0")
        )

    # Parent planned-order releases create
    # dependent component requirements.
    parent_query = select(bom_line).where(
        bom_line.c.child_item == item.item_id
    )

    parent_lines = (
        db.session.execute(parent_query)
        .mappings()
        .all()
    )

    for line in parent_lines:
        parent_item = line["parent_item"]

        for week in weeks:
            parent_quantity = parent_releases.get(
                (parent_item, week),
                Decimal("0")
            )

            if parent_quantity <= 0:
                continue

            active_lines = get_active_bom_lines(
                parent_item,
                week
            )

            for active_line in active_lines:
                if active_line["child_item"] != item.item_id:
                    continue

                quantity_per = to_decimal(
                    active_line["qty_per"]
                )

                scrap_pct = to_decimal(
                    active_line["scrap_pct"]
                )

                required_quantity = (
                    parent_quantity
                    * quantity_per
                    * (
                        Decimal("1")
                        + scrap_pct / Decimal("100")
                    )
                )

                gross_data[week] += required_quantity

    return gross_data


# ==================================================
# 8. L4L AND FOQ PLANNING
# ==================================================

def plan_l4l_or_foq(
    item,
    weeks,
    gross_data,
    scheduled_data,
    opening_balance
):
    results = []

    projected_balance = opening_balance
    safety_stock = to_decimal(item.safety_stock)

    for week in weeks:
        gross = gross_data[week]
        scheduled = scheduled_data[week]

        available = projected_balance + scheduled

        net = max(
            Decimal("0"),
            gross + safety_stock - available
        )

        planned_receipt = calculate_lot_size(
            net,
            item
        )

        projected_balance = (
            available
            + planned_receipt
            - gross
        )

        release_week = calculate_release_week(
            week,
            item.lead_time_days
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


# ==================================================
# 9. POQ PLANNING
# ==================================================

def plan_poq(
    item,
    weeks,
    gross_data,
    scheduled_data,
    opening_balance
):
    period = item.poq_periods

    if not period or period <= 0:
        raise ValueError(
            f"Invalid POQ period for {item.item_id}"
        )

    results = []

    projected_balance = opening_balance
    safety_stock = to_decimal(item.safety_stock)

    index = 0

    while index < len(weeks):
        bucket = weeks[index:index + period]

        # Calculate total net requirement for this bucket.
        temporary_balance = projected_balance
        bucket_net = Decimal("0")

        for week in bucket:
            available = (
                temporary_balance
                + scheduled_data[week]
            )

            net = max(
                Decimal("0"),
                gross_data[week]
                + safety_stock
                - available
            )

            bucket_net += net

            temporary_balance = (
                available - gross_data[week]
            )

        # POQ receipt is placed in the first week
        # of the period.
        planned_receipt = bucket_net

        for position, week in enumerate(bucket):
            gross = gross_data[week]
            scheduled = scheduled_data[week]

            available = projected_balance + scheduled

            week_receipt = (
                planned_receipt
                if position == 0
                else Decimal("0")
            )

            net = max(
                Decimal("0"),
                gross + safety_stock - available
            )

            projected_balance = (
                available
                + week_receipt
                - gross
            )

            release_week = calculate_release_week(
                week,
                item.lead_time_days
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


# ==================================================
# 10. EXCEPTION GENERATION
# ==================================================

def create_run_exceptions(
    run_id,
    item,
    item_results,
    parent_map,
    run_date
):
    exception_rows = []

    parents = sorted(
        parent_map.get(item.item_id, [])
    )

    earliest_parent = parents[0] if parents else None

    for result in item_results:
        net = result["net"]

        if net <= 0:
            continue

        release_week = result["release_week"]

        if release_week < run_date:
            exception_type = "past_due"
        else:
            exception_type = "shortage"

        exception_rows.append({
            "exception_id": str(uuid4()),
            "run_id": run_id,
            "item_id": item.item_id,
            "week_start": result["week_start"],
            "type": exception_type,
            "quantity": net,
            "earliest_parent": earliest_parent,
            "message": (
                f"{exception_type.replace('_', ' ').title()} "
                f"for item {item.item_id}. "
                f"Quantity: {net}"
            )
        })

    return exception_rows


# ==================================================
# 11. MAIN MRP ENGINE
# ==================================================

def run_mrp(run_id):

    run_query = select(mrp_run).where(
        mrp_run.c.run_id == run_id
    )

    run_record = (
        db.session.execute(run_query)
        .mappings()
        .first()
    )

    if run_record is None:
        raise ValueError("MRP run not found")

    if run_record["status"] != "running":
        raise ValueError("MRP run is not running")

    try:
        horizon_weeks = run_record["horizon_weeks"]

        if not horizon_weeks or horizon_weeks <= 0:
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

        # Load items in low-level-code order.
        items = db.session.execute(
            select(Item)
        ).scalars().all()

        items.sort(
            key=lambda item: (
                item.low_level_code
                if item.low_level_code is not None
                else 0,
                item.item_id
            )
        )

        # Validate BOM cycles using the item graph.
        graph = {
            item.item_id: []
            for item in items
        }

        all_bom = (
            db.session.execute(
                select(bom_line)
            )
            .mappings()
            .all()
        )

        for line in all_bom:
            graph.setdefault(line["parent_item"], [])
            graph[line["parent_item"]].append(
                line["child_item"]
            )

        visiting = set()
        visited = set()

        def check_cycle(node):
            if node in visiting:
                raise ValueError(
                    "BOM cycle detected"
                )

            if node in visited:
                return

            visiting.add(node)

            for child in graph.get(node, []):
                check_cycle(child)

            visiting.remove(node)
            visited.add(node)

        for node in graph:
            check_cycle(node)

        inventory_data = load_inventory()

        mps_data = load_mps(
            horizon_start,
            horizon_end
        )

        parent_map = load_bom_relationships()

        parent_releases = {}

        requirement_rows = []
        exception_rows = []

        # Remove only previous results belonging to this run.
        db.session.execute(
            delete(requirement).where(
                requirement.c.run_id == run_id
            )
        )

        db.session.execute(
            delete(exception).where(
                exception.c.run_id == run_id
            )
        )

        # Process parents before dependent components.
        for item in items:

            item_inventory = inventory_data.get(
                item.item_id,
                {
                    "on_hand": Decimal("0"),
                    "scheduled_receipts": {}
                }
            )

            opening_balance = item_inventory["on_hand"]

            scheduled_data = {
                week: get_scheduled_receipt(
                    item_inventory["scheduled_receipts"],
                    week
                )
                for week in weeks
            }

            gross_data = calculate_gross_requirements(
                item,
                weeks,
                mps_data,
                parent_releases
            )

            if item.lot_size_rule == "POQ":
                item_results = plan_poq(
                    item,
                    weeks,
                    gross_data,
                    scheduled_data,
                    opening_balance
                )
            else:
                item_results = plan_l4l_or_foq(
                    item,
                    weeks,
                    gross_data,
                    scheduled_data,
                    opening_balance
                )

            for result in item_results:

                # Save parent planned-order quantity
                # against its release week.
                release_key = (
                    item.item_id,
                    result["release_week"]
                )

                parent_releases[release_key] = (
                    parent_releases.get(
                        release_key,
                        Decimal("0")
                    )
                    + result["planned_receipt"]
                )

                requirement_rows.append({
                    "run_id": run_id,
                    "item_id": item.item_id,
                    "week_start": result["week_start"],
                    "gross": result["gross"],
                    "scheduled_receipts": result[
                        "scheduled_receipts"
                    ],
                    "projected_on_hand": result[
                        "projected_on_hand"
                    ],
                    "net": result["net"],
                    "planned_receipt": result[
                        "planned_receipt"
                    ],
                    "release_week": result["release_week"]
                })

            exception_rows.extend(
                create_run_exceptions(
                    run_id,
                    item,
                    item_results,
                    parent_map,
                    run_date
                )
            )

        # Save all requirement rows.
        if requirement_rows:
            db.session.execute(
                requirement.insert(),
                requirement_rows
            )

        # Save all exception rows.
        if exception_rows:
            db.session.execute(
                exception.insert(),
                exception_rows
            )

        # Mark run as complete.
        db.session.execute(
            mrp_run.update()
            .where(mrp_run.c.run_id == run_id)
            .values(
                status="complete",
                finished_at=datetime.now(timezone.utc)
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
            mrp_run.update()
            .where(mrp_run.c.run_id == run_id)
            .values(
                status="failed",
                finished_at=datetime.now(timezone.utc)
            )
        )

        db.session.commit()

        raise
