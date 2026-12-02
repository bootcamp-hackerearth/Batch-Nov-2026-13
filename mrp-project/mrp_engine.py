
from dataclasses import dataclass
from datetime import timedelta
from math import ceil


@dataclass
class PlannedOrder:
    item_id: str
    quantity: float
    receipt_week: object
    release_week: object
    past_due: bool = False


@dataclass
class Requirement:
    item_id: str
    week_start: object
    gross: float
    scheduled_receipts: float
    net: float
    planned_receipt: float
    projected_on_hand: float


@dataclass
class MRPException:
    item_id: str
    week_start: object
    exception_type: str
    quantity: float
    message: str


def apply_lot_size(net, item):

    if net <= 0:
        return 0

    if item.lot_size_rule == "L4L":
        quantity = net

    elif item.lot_size_rule == "FOQ":
        quantity = ceil(net / item.foq_qty) * item.foq_qty

    else:
        quantity = net

    if item.moq > 0:
        quantity = max(quantity, item.moq)

    return quantity


class MRPEngine:

    def __init__(self, items, bom_lines, mps_lines, inventories):

        self.items = items
        self.bom_lines = bom_lines
        self.mps_lines = mps_lines
        self.inventories = inventories

        self.requirements = []
        self.planned_orders = []
        self.exceptions = []

    def run(self, start_week, horizon_weeks=26):

        self.requirements = []
        self.planned_orders = []
        self.exceptions = []

        weeks = [
            start_week + timedelta(weeks=i)
            for i in range(horizon_weeks)
        ]

        gross = {
            item_id: {week: 0 for week in weeks}
            for item_id in self.items
        }

        # Add production demand from MPS
        for line in self.mps_lines:

            if line.item_id in gross and line.week_start in gross[line.item_id]:
                gross[line.item_id][line.week_start] += line.quantity

        # Process items according to low-level code
        ordered_items = sorted(
            self.items.values(),
            key=lambda item: (item.low_level_code, item.item_id)
        )

        for item in ordered_items:

            inventory = self.inventories.get(item.item_id)

            projected = inventory.on_hand if inventory else 0
            receipts = inventory.scheduled_receipts if inventory else {}

            for week in weeks:

                scheduled = receipts.get(week, 0)

                available = projected + scheduled

                gross_qty = gross[item.item_id][week]

                net = max(
                    0,
                    gross_qty + item.safety_stock - available
                )

                # Calculate planned quantity
                if item.lot_size_rule == "POQ" and net > 0:

                    index = weeks.index(week)

                    end = min(
                        index + item.poq_periods,
                        len(weeks)
                    )

                    batch_need = 0

                    for future_week in weeks[index:end]:
                        batch_need += max(
                            0,
                            gross[item.item_id][future_week]
                        )

                    planned = apply_lot_size(batch_need, item)

                else:
                    planned = apply_lot_size(net, item)

                projected = (
                    available + planned - gross_qty
                )

                self.requirements.append(
                    Requirement(
                        item.item_id,
                        week,
                        gross_qty,
                        scheduled,
                        net,
                        planned,
                        projected
                    )
                )

                # Generate planned order
                if planned > 0:

                    lead_weeks = ceil(
                        item.lead_time_days / 7
                    )

                    release_week = (
                        week - timedelta(weeks=lead_weeks)
                    )

                    past_due = release_week < start_week

                    order = PlannedOrder(
                        item.item_id,
                        planned,
                        week,
                        release_week,
                        past_due
                    )

                    self.planned_orders.append(order)

                    if past_due:

                        self.exceptions.append(
                            MRPException(
                                item.item_id,
                                week,
                                "past_due",
                                planned,
                                f"{item.item_id}: order for {planned:g} is past due"
                            )
                        )

                    # BOM explosion
                    for line in self.bom_lines:

                        if (
                            line.parent_item == item.item_id
                            and line.is_active(week)
                            and release_week in weeks
                            and line.child_item in gross
                        ):

                            child_need = planned * line.qty_per

                            child_need *= (
                                1 + line.scrap_pct / 100
                            )

                            gross[line.child_item][release_week] += child_need

        return self

    def print_report(self):

        print("\nPLANNED ORDERS")
        print("-" * 70)

        if not self.planned_orders:
            print("No planned orders")

        for order in self.planned_orders:

            status = " PAST DUE" if order.past_due else ""

            print(
                f"{order.item_id}: "
                f"Quantity={order.quantity:g}, "
                f"Receipt={order.receipt_week}, "
                f"Release={order.release_week}{status}"
            )

        print("\nEXCEPTIONS")
        print("-" * 70)

        if not self.exceptions:
            print("No exceptions")

        for exception in self.exceptions:
            print(exception.message)

        print("\nTIME-PHASED REQUIREMENTS")
        print("-" * 70)

        for row in self.requirements:

            print(
                f"{row.item_id} | {row.week_start} | "
                f"Gross={row.gross:g} | "
                f"Net={row.net:g} | "
                f"Planned={row.planned_receipt:g} | "
                f"Stock={row.projected_on_hand:g}"
            )
