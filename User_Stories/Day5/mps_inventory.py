class MPSLine:
    def __init__(self, item_id, week_start, quantity, source):
        self.item_id = item_id
        self.week_start = week_start
        self.quantity = quantity
        self.source = source


class Inventory:
    def __init__(self, item_id, on_hand, scheduled_receipts, as_of):
        self.item_id = item_id
        self.on_hand = on_hand
        self.scheduled_receipts = scheduled_receipts
        self.as_of = as_of


if __name__ == "__main__":
    mps = MPSLine("ITEM001", "2026-12-14", 500, "Production Plan")
    inventory = Inventory("ITEM001", 200, 100, "2026-12-09")

    print("MPS LINE")
    print(mps.item_id, mps.week_start, mps.quantity, mps.source)

    print("\nINVENTORY")
    print(
        inventory.item_id,
        inventory.on_hand,
        inventory.scheduled_receipts,
        inventory.as_of
    )