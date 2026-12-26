
import uuid

from sqlalchemy import CheckConstraint
from app import db


class MRPRun(db.Model):
    __tablename__ = "mrp_run"

    __table_args__ = (
        CheckConstraint(
            "mode IN ('full', 'net_change')",
            name="chk_mrp_run_mode"
        ),
        CheckConstraint(
            "status IN ('running', 'complete', 'failed')",
            name="chk_mrp_run_status"
        ),
        CheckConstraint(
            "horizon_weeks > 0",
            name="chk_mrp_run_horizon"
        ),
    )

    run_id = db.Column(
        db.String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )
    run_number = db.Column(
    db.String(20),
    unique=True,
    nullable=True
)

    mode = db.Column(
        db.String(20),
        nullable=False
    )

    horizon_weeks = db.Column(
        db.Integer,
        nullable=False
    )

    started_at = db.Column(
        db.DateTime,
        nullable=False
    )

    finished_at = db.Column(
        db.DateTime,
        nullable=True
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default="running"
    )

    # Relationship to planned requirements.
    requirements = db.relationship(
        "Requirement",
        backref="mrp_run",
        lazy=True,
        cascade="all, delete-orphan"
    )

    # Relationship to run exceptions.
    exceptions = db.relationship(
        "MRPException",
        backref="mrp_run",
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<MRPRun {self.run_id}>"
