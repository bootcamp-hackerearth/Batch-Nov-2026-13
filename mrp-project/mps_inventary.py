
from dataclasses import dataclass, field
from datetime import date


@dataclass
class MPSLine:
    item_id: str
    week_start: date
    quantity: float

    def __post_init__(self):

        if self.week_start.weekday() != 0:
            raise ValueError("Week must start on Monday")

        if self.quantity < 0:
            raise ValueError("Quantity cannot be negative")


@dataclass
class Inventory:
    item_id: str
    on_hand: float = 0
    scheduled_receipts: dict = field(default_factory=dict)

    def __post_init__(self):

        if self.on_hand < 0:
            raise ValueError("Stock cannot be negative")
