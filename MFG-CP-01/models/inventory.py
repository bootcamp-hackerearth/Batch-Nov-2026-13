
from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    JSON,
    Numeric,
    String,
    Table
)

from extensions import db


# Defines inventory information for each item
inventory = Table(
    "inventory",
    db.metadata,

    Column(
        "item_id",
        String(255),
        ForeignKey("item.item_id"),
        primary_key=True
    ),

    Column("on_hand", Numeric(12, 2)),

    Column("scheduled_receipts", JSON),

    Column("as_of", DateTime(timezone=True))
)
