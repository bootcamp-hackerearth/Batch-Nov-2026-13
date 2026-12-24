
from app import db


class Requirement(db.Model):
    __tablename__ = "requirement"

    run_id = db.Column(
        db.String(36),
        db.ForeignKey("mrp_run.run_id"),
        primary_key=True
    )

    item_id = db.Column(
        db.String(50),
        db.ForeignKey("item.item_id"),
        primary_key=True
    )

    week_start = db.Column(db.Date, primary_key=True)

    gross = db.Column(db.Numeric(12, 2), nullable=False)
    scheduled_receipts = db.Column(db.Numeric(12, 2), nullable=False)
    projected_on_hand = db.Column(db.Numeric(12, 2), nullable=False)
    net = db.Column(db.Numeric(12, 2), nullable=False)
    planned_receipt = db.Column(db.Numeric(12, 2), nullable=False)

    release_week = db.Column(db.Date, nullable=True)

    def __repr__(self):
        return f"<Requirement {self.run_id} {self.item_id} {self.week_start}>"
