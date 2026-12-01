
class BOMLine:
    def __init__(
        self,
        parent_item,
        child_item,
        qty_per,
        scrap_pct,
        operation_seq,
        effective_from,
        effective_to
    ):
        self.parent_item = parent_item
        self.child_item = child_item
        self.qty_per = qty_per
        self.scrap_pct = scrap_pct
        self.operation_seq = operation_seq
        self.effective_from = effective_from
        self.effective_to = effective_to

    def display_details(self):
        print("Parent Item:", self.parent_item)
        print("Child Item:", self.child_item)
        print("Quantity Required:", self.qty_per)
        print("Scrap Percentage:", self.scrap_pct)
        print("Operation Sequence:", self.operation_seq)
        print("Effective From:", self.effective_from)
        print("Effective To:", self.effective_to)
