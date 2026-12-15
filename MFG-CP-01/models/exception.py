
from extensions import db


class MRPException(db.Model):
    __tablename__ = "exception"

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

    exception_type = db.Column(
        db.String(50),
        nullable=False
    )

    message = db.Column(
        db.String(500),
        nullable=False
    )

    shortage_quantity = db.Column(
        db.Numeric(12, 2),
        nullable=False,
        default=0
    )

    affected_date = db.Column(
        db.Date,
        nullable=True
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default="OPEN"
    )

    __table_args__ = (
        db.CheckConstraint(
            "shortage_quantity >= 0",
            name="chk_exception_shortage"
        ),
        db.CheckConstraint(
            "status IN ('OPEN', 'RESOLVED')",
            name="chk_exception_status"
        ),
    )

    item = db.relationship(
        "Item",
        backref="exceptions"
    )
