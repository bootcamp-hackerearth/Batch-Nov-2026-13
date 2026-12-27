
from sqlalchemy import CheckConstraint
from app import db


class MRPException(db.Model):
    __tablename__ = "exception"

    __table_args__ = (
        CheckConstraint(
            "type IN ('shortage', 'past_due')",
            name="chk_exception_type"
        ),
    )

    exception_id = db.Column(
        db.String(36),
        primary_key=True
    )

    run_id = db.Column(
        db.String(36),
        db.ForeignKey("mrp_run.run_id"),
        nullable=False
    )

    item_id = db.Column(db.String(50), nullable=False)
    week_start = db.Column(db.Date, nullable=False)

    exception_type = db.Column(
        "type",
        db.String(20),
        nullable=False
    )

    quantity = db.Column(db.Numeric(12, 2), nullable=False)
    earliest_parent = db.Column(db.Text)
    message = db.Column(db.Text)

    def __repr__(self):
        return f"<MRPException {self.exception_id}>"
