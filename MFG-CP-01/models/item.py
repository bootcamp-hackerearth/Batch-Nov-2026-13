
from sqlalchemy import CheckConstraint, Integer, Numeric, String, Text
from extensions import db


class Item(db.Model):
    __tablename__ = "item"

    item_id = db.Column(String(255), primary_key=True)
    description = db.Column(Text)
    make_or_buy = db.Column(Text)
    lot_size_rule = db.Column(Text)
    foq_qty = db.Column(Numeric(12, 2))
    poq_periods = db.Column(Integer)
    lead_time_days = db.Column(Integer)
    safety_stock = db.Column(Numeric(12, 2))
    moq = db.Column(Numeric(12, 2))
    unit_cost = db.Column(Numeric(12, 2))
    low_level_code = db.Column(Integer)

    __table_args__ = (
        CheckConstraint(
            "make_or_buy IN ('make', 'buy')",
            name="ck_item_make_or_buy"
        ),
        CheckConstraint(
            "lot_size_rule IN ('L4L', 'FOQ', 'POQ')",
            name="ck_item_lot_size_rule"
        ),
        CheckConstraint(
            "lead_time_days BETWEEN 0 AND 365",
            name="ck_item_lead_time"
        ),
    )
