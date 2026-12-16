
from datetime import date
from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import Mock

from app import app
from services import mrp_engine

from services.mrp_engine import (
    plan_l4l_or_foq,
    calculate_lot_size,
    calculate_gross_requirements
)


# T-01: BOM Explosion with Scrap
def test_t01_bom_explosion_with_scrap(monkeypatch):

    week = date(2026, 12, 14)

    item = SimpleNamespace(item_id="CHILD-ITEM")

    bom_line_data = {
        "parent_item": "PARENT-ITEM",
        "child_item": "CHILD-ITEM",
        "qty_per": Decimal("2"),
        "scrap_pct": Decimal("5"),
        "effective_from": date(2026, 1, 1),
        "effective_to": None
    }

    fake_result = Mock()
    fake_result.mappings.return_value.all.return_value = [
        bom_line_data
    ]

    with app.app_context():

        monkeypatch.setattr(
            mrp_engine.db.session,
            "execute",
            lambda query: fake_result
        )

        monkeypatch.setattr(
            mrp_engine,
            "get_active_bom_lines",
            lambda parent_item, week_start: [bom_line_data]
        )

        mps_data = {
            ("CHILD-ITEM", week): Decimal("0")
        }

        parent_releases = {
            ("PARENT-ITEM", week): Decimal("100")
        }

        result = calculate_gross_requirements(
            item,
            [week],
            mps_data,
            parent_releases
        )

    assert result[week] == Decimal("210")
    # Parent item production quantity = 100
    # Child components required per parent = 2
    # Scrap percentage = 5%
    # Expected child component requirement = 210

# T-02: Lot-for-Lot Planning
def test_t02_lot_for_lot():

    item = SimpleNamespace(
        item_id="TEST-L4L",
        lot_size_rule="L4L",
        foq_qty=None
    )

    result = calculate_lot_size(
        Decimal("37"),
        item
    )

    assert result == Decimal("37")


# T-03: Fixed Order Quantity Planning
def test_t03_fixed_order_quantity():

    item = SimpleNamespace(
        item_id="TEST-FOQ",
        lot_size_rule="FOQ",
        foq_qty=Decimal("50")
    )

    result = calculate_lot_size(
        Decimal("37"),
        item
    )

    assert result == Decimal("50")


# T-04: Safety Stock Calculation
def test_t04_safety_stock():

    item = SimpleNamespace(
        item_id="TEST-ITEM",
        lot_size_rule="L4L",
        foq_qty=None,
        safety_stock=Decimal("15"),
        lead_time_days=0
    )

    week = date(2026, 12, 14)

    gross_data = {
        week: Decimal("30")
    }

    scheduled_data = {
        week: Decimal("0")
    }

    opening_balance = Decimal("10")

    results = plan_l4l_or_foq(
        item,
        [week],
        gross_data,
        scheduled_data,
        opening_balance
    )
#     Net requirement calculation:[30+15-10-0=35]

    assert results[0]["net"] == Decimal("35")
    assert results[0]["planned_receipt"] == Decimal("35")
    assert results[0]["projected_on_hand"] == Decimal("15")


