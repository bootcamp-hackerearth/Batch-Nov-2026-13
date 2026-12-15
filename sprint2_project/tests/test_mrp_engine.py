
from decimal import Decimal
from types import SimpleNamespace

from app.services.mrp_engine import (
    calculate_lot_size,
    calculate_poq_receipts,
    calculate_gross_from_parent,
)


def test_l4l_calculation():
    item = SimpleNamespace(
        item_id="ITEM001",
        lot_size_rule="L4L",
        foq_qty=None
    )

    result = calculate_lot_size(37, item)

    assert result == Decimal("37")


def test_foq_calculation():
    item = SimpleNamespace(
        item_id="ITEM002",
        lot_size_rule="FOQ",
        foq_qty=50
    )

    result = calculate_lot_size(37, item)

    assert result == Decimal("50")


def test_safety_stock_net_requirement():
    gross = Decimal("30")
    on_hand = Decimal("10")
    safety_stock = Decimal("15")

    net = max(
        Decimal("0"),
        gross + safety_stock - on_hand
    )

    assert net == Decimal("35")


def test_bom_scrap_calculation():
    bom_line = SimpleNamespace(
        qty_per=2,
        scrap_pct=5
    )

    result = calculate_gross_from_parent(100, bom_line)

    assert result == Decimal("210")


def test_poq_calculation():
    result = calculate_poq_receipts(
        [10, 20, 15, 5],
        2
    )

    assert result == [
        Decimal("30"),
        Decimal("0"),
        Decimal("20"),
        Decimal("0"),
    ]
