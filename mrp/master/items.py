
class Item:
    def __init__(
        self,
        item_id,
        description,
        make_or_buy,
        lead_time_days=0,
        safety_stock=0
    ):
        self.item_id = item_id
        self.description = description
        self.make_or_buy = make_or_buy
        self.lead_time_days = lead_time_days
        self.safety_stock = safety_stock

    def display_details(self):
        print("Item ID:", self.item_id)
        print("Description:", self.description)
        print("Make or Buy:", self.make_or_buy)
        print("Lead Time:", self.lead_time_days)
        print("Safety Stock:", self.safety_stock)
