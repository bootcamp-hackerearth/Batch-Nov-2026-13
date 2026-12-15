
from sqlalchemy import (
    CheckConstraint,
    Column,
    Date,
    ForeignKey,
    Numeric,
    String,
    Table
)

from extensions import db


# Stores weekly production plan details for each item
mps_line = Table(
    "mps_line",
    db.metadata,

    Column(
        "item_id",
        String(255),
        ForeignKey("item.item_id")
    ),

    Column("week_start", Date),

    Column("quantity", Numeric(12, 2)),

    Column("source", String(50)),

    CheckConstraint(
        "DAYOFWEEK(week_start) = 2",
        name="ck_mps_line_monday"
    ),

    CheckConstraint(
        "source IN ('sales order', 'forecast')",
        name="ck_mps_line_source"
    )
)
