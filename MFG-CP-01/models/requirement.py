
from extensions import db


class Requirement(db.Model):
    __tablename__ = "requirement"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    run_id = db.Column(
        db.Integer,
        db.ForeignKey("mrp_run.id"),
        nullable=False
    )

    item_id = db.Column(
        db.Integer,
        db.ForeignKey("item.id"),
        nullable=False
    )

    gross_requirement = db.Column(
        db.Numeric(12, 2),
        nullable=False,
        default=0
    )

    scheduled_receipts = db.Column(
        db.Numeric(12, 2),
        nullable=False,
        default=0
    )

    available_inventory = db.Column(
        db.Numeric(12, 2),
        nullable=False,
        default=0
    )

    safety_stock = db.Column(
        db.Numeric(12, 2),
        nullable=False,
        default=0
    )

    net_requirement = db.Column(
        db.Numeric(12, 2),
        nullable=False,
        default=0
    )

    __table_args__ = (
        db.CheckConstraint(
            "gross_requirement >= 0",
            name="chk_gross_requirement"
        ),
        db.CheckConstraint(
            "scheduled_receipts >= 0",
            name="chk_scheduled_receipts"
        ),
        db.CheckConstraint(
            "available_inventory >= 0",
            name="chk_available_inventory"
        ),
        db.CheckConstraint(
            "safety_stock >= 0",
            name="chk_requirement_safety_stock"
        ),
        db.CheckConstraint(
            "net_requirement >= 0",
            name="chk_net_requirement"
        ),
    )

    item = db.relationship(
        "Item",
        backref="requirements"
    )
