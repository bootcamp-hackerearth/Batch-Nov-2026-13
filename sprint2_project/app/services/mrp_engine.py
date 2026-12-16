
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, ROUND_CEILING
import uuid

from app import db
from app.models import (
    Item,
    BOMLine,
    MPSLine,
    Inventory,
    Requirement,
    MRPException,
    MRPRun,
)


ZERO = Decimal("0")
ONE = Decimal("1")
HUNDRED = Decimal("100")


def calculate_lot_size(net_requirement, item):
    """Calculate planned receipt using the item's lot-size rule."""

    net = Decimal(str(net_requirement or ZERO))

    if net <= ZERO:
        return ZERO

    rule = item.lot_size_rule

    if rule == "L4L":
        return net

    if rule == "FOQ":
        quantity = Decimal(str(item.foq_qty or ZERO))

        if quantity <= ZERO:
            raise ValueError(
                f"FOQ quantity must be positive for {item.item_id}"
            )

        multiples = (net / quantity).to_integral_value(
            rounding=ROUND_CEILING
        )

        return multiples * quantity

    if rule == "POQ":
        return net

    raise ValueError(f"Unsupported lot-size rule: {rule}")


def calculate_release_week(week_start, lead_time_days):
    """Calculate planned order release week."""

    lead_time = int(lead_time_days or 0)
    weeks = (lead_time + 6) // 7

    return week_start - timedelta(weeks=weeks)


def calculate_gross_from_parent(parent_quantity, bom_line):
    """Calculate component demand including BOM scrap."""

    quantity = Decimal(str(parent_quantity or ZERO))
    qty_per = Decimal(str(bom_line.qty_per or ZERO))
    scrap = Decimal(str(bom_line.scrap_pct or ZERO))

    return quantity * qty_per * (ONE + scrap / HUNDRED)


def calculate_poq_receipts(net_requirements, poq_periods):
    """Group net requirements into POQ planned receipts."""

    periods = int(poq_periods or 0)

    if periods <= 0:
        raise ValueError("POQ periods must be positive")

    requirements = [
        Decimal(str(value or ZERO))
        for value in net_requirements
    ]

    receipts = [ZERO] * len(requirements)

    index = 0

    while index < len(requirements):

        if requirements[index] <= ZERO:
            index += 1
            continue

        end = min(index + periods, len(requirements))

        receipts[index] = sum(
            requirements[index:end],
            ZERO
        )

        index = end

    return receipts


def get_parent_first_order(items, bom_lines):
    """
    Return items in parent-first topological order.

    A component is processed only after all its parent items.
    Also detects BOM cycles.
    """

    item_map = {
        item.item_id: item
        for item in items
    }

    children_by_parent = {
        item_id: []
        for item_id in item_map
    }

    indegree = {
        item_id: 0
        for item_id in item_map
    }

    for line in bom_lines:

        parent = line.parent_item
        child = line.child_item

        if parent not in item_map or child not in item_map:
            raise ValueError(
                f"Invalid BOM relationship: {parent} -> {child}"
            )

        children_by_parent[parent].append(child)
        indegree[child] += 1

    ready = sorted(
        item_id
        for item_id, count in indegree.items()
        if count == 0
    )

    ordered_items = []

    while ready:

        parent_id = ready.pop(0)
        ordered_items.append(item_map[parent_id])

        for child_id in sorted(children_by_parent[parent_id]):

            indegree[child_id] -= 1

            if indegree[child_id] == 0:
                ready.append(child_id)
                ready.sort()

    if len(ordered_items) != len(items):
        raise ValueError("BOM cycle detected")

    return ordered_items


def run_mrp_calculation(run_id, planning_start=None):
    """
    Execute weekly MRP calculations and save requirements.
    """

    run = db.session.get(MRPRun, run_id)

    if run is None:
        raise ValueError("MRP run not found")

    if planning_start is None:
        today = date.today()
        planning_start = today - timedelta(days=today.weekday())

    horizon = run.horizon_weeks

    weeks = [
        planning_start + timedelta(weeks=index)
        for index in range(horizon)
    ]

    try:

        items = Item.query.all()
        bom_lines = BOMLine.query.all()
        mps_lines = MPSLine.query.all()
        inventories = Inventory.query.all()

        # Initialize weekly gross demand from MPS.
        gross_demand = {
            item.item_id: {
                week: ZERO
                for week in weeks
            }
            for item in items
        }

        for line in mps_lines:

            if line.item_id in gross_demand:
                if line.week_start in weeks:
                    gross_demand[line.item_id][line.week_start] += (
                        Decimal(str(line.quantity or ZERO))
                    )

        inventory_map = {
            inventory.item_id: inventory
            for inventory in inventories
        }

        # Process every parent before its components.
        ordered_items = get_parent_first_order(
            items,
            bom_lines
        )

        # Remove previous results for this run.
        Requirement.query.filter_by(run_id=run_id).delete()
        MRPException.query.filter_by(run_id=run_id).delete()

        planned_orders = {}

        for item in ordered_items:

            inventory = inventory_map.get(item.item_id)

            balance = (
                Decimal(str(inventory.on_hand or ZERO))
                if inventory else ZERO
            )

            scheduled = (
                inventory.scheduled_receipts or {}
                if inventory else {}
            )

            scheduled_by_week = {
                week: Decimal(
                    str(scheduled.get(week.isoformat(), 0) or 0)
                )
                for week in weeks
            }

            gross_values = [
                gross_demand[item.item_id][week]
                for week in weeks
            ]

            planned_values = [ZERO] * horizon
            net_values = [ZERO] * horizon
            projected_values = [ZERO] * horizon

            safety = Decimal(str(item.safety_stock or ZERO))

            # -----------------------------------------
            # POQ calculation
            # -----------------------------------------
            if item.lot_size_rule == "POQ":

                periods = int(item.poq_periods or 0)

                if periods <= 0:
                    raise ValueError(
                        f"Invalid POQ periods for {item.item_id}"
                    )

                index = 0

                while index < horizon:

                    end = min(index + periods, horizon)

                    cumulative_gross = ZERO
                    cumulative_scheduled = ZERO
                    group_receipt = ZERO

                    # Calculate the minimum receipt needed
                    # to cover all weeks in this POQ period.
                    for current in range(index, end):

                        cumulative_gross += gross_values[current]

                        cumulative_scheduled += (
                            scheduled_by_week[weeks[current]]
                        )

                        required = max(
                            ZERO,
                            cumulative_gross
                            + safety
                            - balance
                            - cumulative_scheduled
                        )

                        group_receipt = max(
                            group_receipt,
                            required
                        )

                    # Place the grouped receipt in the first week.
                    planned_values[index] = group_receipt

                    # Calculate inventory for every week.
                    for current in range(index, end):

                        week = weeks[current]

                        available = (
                            balance + scheduled_by_week[week]
                        )

                        planned = planned_values[current]

                        net = max(
                            ZERO,
                            gross_values[current] + safety - available
                        )

                        balance = (
                            available
                            + planned
                            - gross_values[current]
                        )

                        net_values[current] = net
                        projected_values[current] = balance

                    index = end

            # -----------------------------------------
            # L4L and FOQ calculation
            # -----------------------------------------
            else:

                for index, week in enumerate(weeks):

                    available = (
                        balance + scheduled_by_week[week]
                    )

                    net = max(
                        ZERO,
                        gross_values[index] + safety - available
                    )

                    planned = calculate_lot_size(net, item)

                    balance = (
                        available
                        + planned
                        - gross_values[index]
                    )

                    net_values[index] = net
                    planned_values[index] = planned
                    projected_values[index] = balance

            # -----------------------------------------
            # Save weekly requirement rows
            # -----------------------------------------
            for index, week in enumerate(weeks):

                planned = planned_values[index]

                lead_days = item.lead_time_days or 0

                release_week = (
                    calculate_release_week(week, lead_days)
                    if planned > ZERO else None
                )

                requirement = Requirement(
                    run_id=run_id,
                    item_id=item.item_id,
                    week_start=week,
                    gross=gross_values[index],
                    scheduled_receipts=scheduled_by_week[week],
                    projected_on_hand=projected_values[index],
                    net=net_values[index],
                    planned_receipt=planned,
                    release_week=release_week,
                )

                db.session.add(requirement)

                if planned > ZERO:

                    planned_orders[(item.item_id, week)] = {
                        "quantity": planned,
                        "release_week": release_week,
                    }

            # -----------------------------------------
            # BOM explosion
            # -----------------------------------------
            child_lines = [
                line
                for line in bom_lines
                if line.parent_item == item.item_id
            ]

            for (parent_id, receipt_week), order in list(
                planned_orders.items()
            ):

                if parent_id != item.item_id:
                    continue

                release_week = order["release_week"]
                parent_quantity = order["quantity"]

                if release_week is None:
                    continue

                for line in child_lines:

                    effective = (
                        line.effective_from <= release_week
                        and (
                            line.effective_to is None
                            or release_week <= line.effective_to
                        )
                    )

                    if not effective:
                        continue

                    component_gross = calculate_gross_from_parent(
                        parent_quantity,
                        line
                    )

                    if release_week in weeks:

                        gross_demand[line.child_item][release_week] += (
                            component_gross
                        )

                    else:

                        db.session.add(
                            MRPException(
                                exception_id=str(uuid.uuid4()),
                                run_id=run_id,
                                item_id=line.child_item,
                                week_start=release_week,
                                exception_type="shortage",
                                quantity=component_gross,
                                earliest_parent=parent_id,
                                message=(
                                    "Component demand requires a release "
                                    "before the planning horizon"
                                ),
                            )
                        )

        run.status = "complete"
        run.finished_at = datetime.now(timezone.utc)

        db.session.commit()

        return {
            "run_id": run_id,
            "status": "complete",
            "requirements_created": Requirement.query.filter_by(
                run_id=run_id
            ).count(),
        }

    except Exception:

        db.session.rollback()

        failed_run = db.session.get(MRPRun, run_id)

        if failed_run:
            failed_run.status = "failed"
            failed_run.finished_at = datetime.now(timezone.utc)
            db.session.commit()

        raise
