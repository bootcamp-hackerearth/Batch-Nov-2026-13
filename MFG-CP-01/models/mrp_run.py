
from sqlalchemy import (
    CheckConstraint,
    Column,
    DateTime,
    Integer,
    String,
    Table
)

from extensions import db


mrp_run = Table(
    "mrp_run",
    db.metadata,

    Column(
        "run_id",
        String(36),
        primary_key=True
    ),

    Column("mode", String(50)),

    Column("horizon_weeks", Integer),

    Column("started_at", DateTime(timezone=True)),

    Column("finished_at", DateTime(timezone=True)),

    Column("status", String(50)),

    CheckConstraint(
        "mode IN ('full', 'net_change')",
        name="ck_mrp_run_mode"
    ),

    CheckConstraint(
        "status IN ('running', 'complete', 'failed')",
        name="ck_mrp_run_status"
    )
)
