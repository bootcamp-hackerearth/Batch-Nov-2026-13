
from sqlalchemy import (
    CheckConstraint,
    Column,
    Date,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Table
)

from extensions import db


bom_line = Table(
    "bom_line",
    db.metadata,

    Column(
        "parent_item",
        String(255),
        ForeignKey("item.item_id"),
        primary_key=True
    ),

    Column(
        "child_item",
        String(255),
        ForeignKey("item.item_id"),
        primary_key=True
    ),

    Column("qty_per", Numeric(12, 4)),

    Column("scrap_pct", Numeric(5, 2)),

    Column("operation_seq", Integer),

    Column("effective_from", Date, primary_key=True),

    Column("effective_to", Date, nullable=True),

    CheckConstraint(
        "qty_per > 0",
        name="ck_bom_line_qty_per"
    ),

    CheckConstraint(
        "scrap_pct BETWEEN 0 AND 25",
        name="ck_bom_line_scrap_pct"
    )
)
