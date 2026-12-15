
from extensions import db


class Inventory(db.Model):
    __tablename__ = "inventory"

    id = db.Column(db.Integer, primary_key=True)

    item_id = db.Column(
        db.Integer,
        db.ForeignKey("item.id"),
        nullable=False
    )

    warehouse = db.Column(
        db.String(100),
        nullable=False
    )

    on_hand_qty = db.Column(
        db.Integer,
        nullable=False,
        default=0
    )

    allocated_qty = db.Column(
        db.Integer,
        nullable=False,
        default=0
    )

    safety_stock = db.Column(
        db.Integer,
        nullable=False,
        default=0
    )

    __table_args__ = (
        db.UniqueConstraint(
            "item_id",
            "warehouse",
            name="uq_inventory_item_warehouse"
        ),
        db.CheckConstraint(
            "on_hand_qty >= 0",
            name="chk_inventory_on_hand"
        ),
        db.CheckConstraint(
            "allocated_qty >= 0",
            name="chk_inventory_allocated"
        ),
        db.CheckConstraint(
            "safety_stock >= 0",
            name="chk_inventory_safety_stock"
        ),
    )

    item = db.relationship("Item", backref="inventory_records")
