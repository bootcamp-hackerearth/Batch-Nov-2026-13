
class BOMLine:
    def __init__(
        self,
        parent_item,
        child_item,
        qty_per,
        scrap_pct=0
    ):
        self.parent_item = parent_item
        self.child_item = child_item
        self.qty_per = qty_per
        self.scrap_pct = scrap_pct

    def display_details(self):
        print("Parent Item:", self.parent_item)
        print("Child Item:", self.child_item)
        print("Quantity Required:", self.qty_per)
        print("Scrap Percentage:", self.scrap_pct)
