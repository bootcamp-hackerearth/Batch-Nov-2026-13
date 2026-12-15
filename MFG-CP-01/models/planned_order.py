
from extensions import db


class PlannedOrder(db.Model):
    __tablename__ = "planned_order"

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

    planned_quantity = db.Column(
        db.Numeric(12, 2),
        nullable=False
    )

    order_date = db.Column(
        db.Date,
        nullable=False
    )

    due_date = db.Column(
        db.Date,
        nullable=False
    )

    order_type = db.Column(
        db.String(30),
        nullable=False,
        default="PLANNED"
    )

    __table_args__ = (
        db.CheckConstraint(
            "planned_quantity > 0",
            name="chk_planned_order_quantity"
        ),
        db.CheckConstraint(
            "due_date >= order_date",
            name="chk_planned_order_dates"
        ),
    )

    item = db.relationship(
        "Item",
        backref="planned_orders"
    )
