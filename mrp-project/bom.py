
from dataclasses import dataclass
from datetime import date


@dataclass
class BomLine:
    parent_item: str
    child_item: str
    qty_per: float
    scrap_pct: float = 0.0
    operation_seq: int = 1
    effective_from: date = date.min
    effective_to: date | None = None

    def __post_init__(self):
        if self.qty_per <= 0:
            raise ValueError("Quantity must be greater than zero")

        if not 0 <= self.scrap_pct <= 25:
            raise ValueError("Scrap must be between 0 and 25")

    def is_active(self, required_week):
        return (
            self.effective_from <= required_week
            and (
                self.effective_to is None
                or required_week <= self.effective_to
            )
        )


class BillOfMaterials:

    def __init__(self):
        self.lines = []

    def add_line(self, line):
        self.lines.append(line)

    def get_components(self, parent_item, required_week):
        return [
            line for line in self.lines
            if line.parent_item == parent_item
            and line.is_active(required_week)
        ]
