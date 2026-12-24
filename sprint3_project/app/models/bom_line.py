
from sqlalchemy import CheckConstraint
from app import db


class BOMLine(db.Model):
    __tablename__ = "bom_line"

    __table_args__ = (
        CheckConstraint(
            "qty_per > 0",
            name="chk_bom_qty"
        ),
        CheckConstraint(
            "scrap_pct BETWEEN 0 AND 25",
            name="chk_bom_scrap"
        ),
    )

    parent_item = db.Column(
        db.String(50),
        db.ForeignKey("item.item_id"),
        primary_key=True
    )

    child_item = db.Column(
        db.String(50),
        db.ForeignKey("item.item_id"),
        primary_key=True
    )

    qty_per = db.Column(db.Numeric(12, 4))
    scrap_pct = db.Column(db.Numeric(5, 2))
    operation_seq = db.Column(db.Integer)

    effective_from = db.Column(db.Date, primary_key=True)
    effective_to = db.Column(db.Date)

    def __repr__(self):
        return f"<BOMLine {self.parent_item} -> {self.child_item}>"
