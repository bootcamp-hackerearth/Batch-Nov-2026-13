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


mps_line = Table(
    "mps_line",
    db.metadata,

    Column(
        "item_id",
        String(255),
        ForeignKey("item.item_id"),
        primary_key=True
    ),

    Column("week_start", Date, primary_key=True),

    Column("quantity", Numeric(12, 2), nullable=False),

    Column("source", String(50), nullable=False, server_default="forecast"),

    CheckConstraint(
        "DAYOFWEEK(week_start) = 2",
        name="ck_mps_line_monday"
    ),

    CheckConstraint(
        "source IN ('sales order', 'forecast')",
        name="ck_mps_line_source"
    )
)