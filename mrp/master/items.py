
class Item:
    def __init__(
        self,
        item_id,
        description,
        make_or_buy,
        lot_size_rule,
        foq_qty,
        poq_periods,
        lead_time_days,
        safety_stock,
        moq,
        unit_cost,
        low_level_code
    ):
        self.item_id = item_id
        self.description = description
        self.make_or_buy = make_or_buy
        self.lot_size_rule = lot_size_rule
        self.foq_qty = foq_qty
        self.poq_periods = poq_periods
        self.lead_time_days = lead_time_days
        self.safety_stock = safety_stock
        self.moq = moq
        self.unit_cost = unit_cost
        self.low_level_code = low_level_code

    def display_details(self):
        print("Item ID:", self.item_id)
        print("Description:", self.description)
        print("Make or Buy:", self.make_or_buy)
        print("Lot Size Rule:", self.lot_size_rule)
        print("FOQ Quantity:", self.foq_qty)
        print("POQ Periods:", self.poq_periods)
        print("Lead Time:", self.lead_time_days)
        print("Safety Stock:", self.safety_stock)
        print("Minimum Order Quantity:", self.moq)
        print("Unit Cost:", self.unit_cost)
        print("Low Level Code:", self.low_level_code)
