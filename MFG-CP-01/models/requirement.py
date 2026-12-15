
from sqlalchemy import (
    Column,
    Date,
    ForeignKey,
    Numeric,
    String,
    Table
)

from extensions import db


requirement = Table(
    "requirement",
    db.metadata,

    Column(
        "run_id",
        String(36),
        ForeignKey("mrp_run.run_id"),
        primary_key=True
    ),

    Column(
        "item_id",
        String(255),
        ForeignKey("item.item_id"),
        primary_key=True
    ),

    Column(
        "week_start",
        Date,
        primary_key=True
    ),

    Column("gross", Numeric(12, 2)),

    Column("scheduled_receipts", Numeric(12, 2)),

    Column("projected_on_hand", Numeric(12, 2)),

    Column("net", Numeric(12, 2)),

    Column("planned_receipt", Numeric(12, 2)),

    Column("release_week", Date)
)

