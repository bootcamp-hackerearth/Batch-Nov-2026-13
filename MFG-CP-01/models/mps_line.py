
from extensions import db


class MPSLine(db.Model):
    __tablename__ = "mps_line"

    id = db.Column(db.Integer, primary_key=True)

    item_id = db.Column(
        db.Integer,
        db.ForeignKey("item.id"),
        nullable=False
    )

    schedule_date = db.Column(
        db.Date,
        nullable=False
    )

    planned_quantity = db.Column(
        db.Integer,
        nullable=False
    )

    status = db.Column(
        db.String(30),
        nullable=False,
        default="PLANNED"
    )

    __table_args__ = (
        db.CheckConstraint(
            "planned_quantity > 0",
            name="chk_mps_quantity"
        ),
    )

    item = db.relationship("Item", backref="mps_lines")
