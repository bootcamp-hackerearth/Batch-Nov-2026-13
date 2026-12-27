
from sqlalchemy import CheckConstraint
from app import db


class Item(db.Model):
    __tablename__ = "item"

    __table_args__ = (
        CheckConstraint(
            "lead_time_days BETWEEN 0 AND 365",
            name="chk_item_lead_time"
        ),
        CheckConstraint(
            "lot_size_rule IN ('L4L', 'FOQ', 'POQ')",
            name="chk_item_lot_size_rule"
        ),
    )

    item_id = db.Column(db.String(50), primary_key=True)
    description = db.Column(db.Text)
    make_or_buy = db.Column(db.String(10))
    lot_size_rule = db.Column(db.String(10))

    foq_qty = db.Column(db.Numeric(12, 2))
    poq_periods = db.Column(db.Integer)
    lead_time_days = db.Column(db.Integer)

    safety_stock = db.Column(db.Numeric(12, 2))
    moq = db.Column(db.Numeric(12, 2))
    unit_cost = db.Column(db.Numeric(12, 2))

    low_level_code = db.Column(db.Integer)

    def __repr__(self):
        return f"<Item {self.item_id}>"
