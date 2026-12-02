
from dataclasses import dataclass


@dataclass
class Item:
    item_id: str
    description: str
    make_or_buy: str = "BUY"
    lot_size_rule: str = "L4L"
    foq_qty: int = 0
    poq_periods: int = 1
    lead_time_days: int = 0
    safety_stock: int = 0
    moq: int = 0
    unit_cost: float = 0.0
    low_level_code: int = 0

    def __post_init__(self):
        self.make_or_buy = self.make_or_buy.upper()
        self.lot_size_rule = self.lot_size_rule.upper()

        if self.make_or_buy not in ("MAKE", "BUY"):
            raise ValueError("Type must be MAKE or BUY")

        if self.lot_size_rule not in ("L4L", "FOQ", "POQ"):
            raise ValueError("Invalid lot size rule")

        if self.lead_time_days < 0:
            raise ValueError("Lead time cannot be negative")

        if self.safety_stock < 0 or self.moq < 0:
            raise ValueError("Stock and MOQ cannot be negative")

        if self.unit_cost < 0 or self.foq_qty < 0:
            raise ValueError("Cost and FOQ cannot be negative")

        if self.lot_size_rule == "FOQ" and self.foq_qty <= 0:
            raise ValueError("FOQ quantity must be greater than zero")


class ItemMaster:

    def __init__(self):
        self.items = {}

    def add_item(self, item):
        if item.item_id in self.items:
            raise ValueError("Item ID already exists")

        self.items[item.item_id] = item

    def get_item(self, item_id):
        if item_id not in self.items:
            raise KeyError("Item not found")

        return self.items[item_id]

    def view_items(self):
        return list(self.items.values())
