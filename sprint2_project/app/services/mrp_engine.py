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


# ==========================================================
# R-03: ROUND PLANNED ORDER QUANTITY TO A WHOLE NUMBER
# ==========================================================

def round_up_order_quantity(quantity, item):
    """
    Round planned receipt up to a whole number.
    Also respect the item's minimum order quantity (MOQ).
    """

    quantity = Decimal(str(quantity or ZERO))

    if quantity < ZERO:
        raise ValueError(
            f"R-03: Planned receipt cannot be negative for {item.item_id}"
        )

    if quantity == ZERO:
        return ZERO

    moq = Decimal(str(getattr(item, "moq", ZERO) or ZERO))

    if moq < ZERO:
        raise ValueError(
            f"MOQ cannot be negative for {item.item_id}"
        )

    quantity = max(quantity, moq)

    return quantity.to_integral_value(rounding=ROUND_CEILING)


# ==========================================================
# CALCULATE LOT SIZE
# ==========================================================

def calculate_lot_size(net_requirement, item):
    """
    Calculate planned receipt using the item's lot-size rule.
    All planned order quantities must be whole numbers.
    """

    net = Decimal(str(net_requirement or ZERO))

    if net <= ZERO:
        return ZERO

    rule = item.lot_size_rule

    # Lot-for-lot
    if rule == "L4L":
        return round_up_order_quantity(net, item)

    # Fixed order quantity
    if rule == "FOQ":

        quantity = Decimal(str(item.foq_qty or ZERO))

        if quantity <= ZERO:
            raise ValueError(
                f"FOQ quantity must be positive for {item.item_id}"
            )

        # FOQ multiples must produce whole-number quantities.
        if quantity != quantity.to_integral_value():
            raise ValueError(
                f"FOQ quantity must be a whole number for {item.item_id}"
            )

        moq = Decimal(str(getattr(item, "moq", ZERO) or ZERO))

        if moq < ZERO:
            raise ValueError(
                f"MOQ cannot be negative for {item.item_id}"
            )

        required_quantity = max(net, moq)

        multiples = (
            required_quantity / quantity
        ).to_integral_value(rounding=ROUND_CEILING)

        return multiples * quantity

    # Period order quantity
    if rule == "POQ":
        return round_up_order_quantity(net, item)

    raise ValueError(
        f"Unsupported lot-size rule: {rule}"
    )


# ==========================================================
# CALCULATE PLANNED ORDER RELEASE WEEK
# ==========================================================

def calculate_release_week(week_start, lead_time_days):
    """Calculate planned order release week."""

    lead_time = int(lead_time_days or 0)

    weeks = (lead_time + 6) // 7

    return week_start - timedelta(weeks=weeks)


# ==========================================================
# R-04: CALCULATE GROSS REQUIREMENT INCLUDING SCRAP
# ==========================================================

def calculate_gross_from_parent(parent_quantity, bom_line):
    """Calculate component demand including BOM scrap."""

    quantity = Decimal(str(parent_quantity or ZERO))

    qty_per = Decimal(str(bom_line.qty_per or ZERO))

    scrap = Decimal(str(bom_line.scrap_pct or ZERO))

    if qty_per <= ZERO:
        raise ValueError(
            f"Quantity per must be positive for BOM line "
            f"{bom_line.parent_item} -> {bom_line.child_item}"
        )

    if scrap < ZERO or scrap > Decimal("25"):
        raise ValueError(
            f"Scrap percentage must be between 0 and 25 for "
            f"{bom_line.parent_item} -> {bom_line.child_item}"
        )

    return quantity * qty_per * (ONE + scrap / HUNDRED)


# ==========================================================
# CALCULATE POQ RECEIPTS
# ==========================================================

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


# ==========================================================
# GET PARENT-FIRST TOPOLOGICAL ORDER
# R-01: DETECT BOM CYCLES
# ==========================================================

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


# ==========================================================
# MAIN MRP CALCULATION
# ==========================================================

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

        # --------------------------------------------------
        # LOAD DATABASE RECORDS
        # --------------------------------------------------

        items = Item.query.all()

        bom_lines = BOMLine.query.all()

        mps_lines = MPSLine.query.all()

        inventories = Inventory.query.all()


        # --------------------------------------------------
        # INITIALIZE WEEKLY GROSS DEMAND FROM MPS
        # --------------------------------------------------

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


        # --------------------------------------------------
        # INVENTORY MAP
        # --------------------------------------------------

        inventory_map = {
            inventory.item_id: inventory
            for inventory in inventories
        }


        # --------------------------------------------------
        # PROCESS EVERY PARENT BEFORE ITS COMPONENTS
        # --------------------------------------------------

        ordered_items = get_parent_first_order(
            items,
            bom_lines
        )


        # --------------------------------------------------
        # REMOVE PREVIOUS RESULTS FOR THIS RUN
        # --------------------------------------------------

        Requirement.query.filter_by(run_id=run_id).delete()

        MRPException.query.filter_by(run_id=run_id).delete()

        planned_orders = {}


        # ==================================================
        # PROCESS EACH ITEM
        # ==================================================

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


            # ==============================================
            # POQ CALCULATION
            # ==============================================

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

                    # Calculate minimum receipt needed
                    # to cover all weeks in the POQ period.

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

                    # R-03: Round up grouped receipt.
                    # Respect MOQ and whole-number quantity.

                    planned_values[index] = round_up_order_quantity(
                        group_receipt,
                        item
                    )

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


            # ==============================================
            # L4L AND FOQ CALCULATION
            # ==============================================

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


            # ==============================================
            # SAVE WEEKLY REQUIREMENT ROWS
            # ==============================================

            for index, week in enumerate(weeks):

                planned = planned_values[index]


                # R-03: FINAL BACKEND VALIDATION

                if planned < ZERO:
                    raise ValueError(
                        f"R-03: Planned receipt cannot be negative "
                        f"for {item.item_id}"
                    )

                if planned != planned.to_integral_value():
                    raise ValueError(
                        f"R-03: Planned receipt must be a whole "
                        f"number for {item.item_id}"
                    )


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


            # ==============================================
            # BOM EXPLOSION
            # ==============================================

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

                    # R-02:
                    # Check BOM effectivity against the
                    # parent's required/receipt week.

                    effective = (
                        line.effective_from <= receipt_week
                        and (
                            line.effective_to is None
                            or receipt_week <= line.effective_to
                        )
                    )

                    if not effective:
                        continue

                    # R-04:
                    # Include scrap in child quantity.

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


        # ==================================================
        # COMPLETE MRP RUN
        # ==================================================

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