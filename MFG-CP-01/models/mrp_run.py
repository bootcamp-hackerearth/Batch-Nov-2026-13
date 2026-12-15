
from datetime import datetime

from extensions import db


class MRPRun(db.Model):
    __tablename__ = "mrp_run"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    status = db.Column(
        db.String(30),
        nullable=False,
        default="PENDING"
    )

    started_at = db.Column(
        db.DateTime,
        nullable=True
    )

    completed_at = db.Column(
        db.DateTime,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    __table_args__ = (
        db.CheckConstraint(
            "status IN ('PENDING', 'RUNNING', 'COMPLETED', 'FAILED')",
            name="chk_mrp_run_status"
        ),
    )

    requirements = db.relationship(
        "Requirement",
        backref="mrp_run",
        cascade="all, delete-orphan"
    )
