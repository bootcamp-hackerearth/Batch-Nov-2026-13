
from sqlalchemy import (
    CheckConstraint,
    Column,
    Date,
    ForeignKey,
    Numeric,
    String,
    Text,
    Table
)

from extensions import db


exception = Table(
    "exception",
    db.metadata,

    Column(
        "exception_id",
        String(36),
        primary_key=True
    ),

    Column(
        "run_id",
        String(36),
        ForeignKey("mrp_run.run_id")
    ),

    Column("item_id", String(255)),

    Column("week_start", Date),

    Column("type", String(50)),

    Column("quantity", Numeric(12, 2)),

    Column("earliest_parent", String(255)),

    Column("message", Text),

    CheckConstraint(
        "type IN ('shortage', 'past_due')",
        name="ck_exception_type"
    )
)
