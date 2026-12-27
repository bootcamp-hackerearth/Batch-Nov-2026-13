from app import db


class Inventory(db.Model):
    __tablename__ = "inventory"

    item_id = db.Column(
        db.String(50),
        db.ForeignKey("item.item_id"),
        primary_key=True
    )

    on_hand = db.Column(db.Numeric(12, 2), nullable=False)

    scheduled_receipts = db.Column(db.JSON, nullable=True)

    as_of = db.Column(db.DateTime, nullable=False)

    def __repr__(self):
        return f"<Inventory {self.item_id}>"