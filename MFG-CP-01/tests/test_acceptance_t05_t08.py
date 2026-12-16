from datetime import date
from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import Mock

from app import app
from services import mrp_engine


def test_t05_bom_effectivity(monkeypatch):
    week = date(2026, 12, 21)
    active = {
        "parent_item": "PARENT", "child_item": "ACTIVE",
        "qty_per": Decimal("1"), "scrap_pct": Decimal("0"),
        "effective_from": date(2026, 1, 1), "effective_to": None
    }
    expired = {
        "parent_item": "PARENT", "child_item": "EXPIRED",
        "qty_per": Decimal("1"), "scrap_pct": Decimal("0"),
        "effective_from": date(2025, 1, 1),
        "effective_to": date(2026, 12, 14)
    }
    future = {
        "parent_item": "PARENT", "child_item": "FUTURE",
        "qty_per": Decimal("1"), "scrap_pct": Decimal("0"),
        "effective_from": date(2027, 1, 1), "effective_to": None
    }
    fake_result = Mock()
    fake_result.mappings.return_value.all.return_value = [active, expired, future]
    with app.app_context():
        monkeypatch.setattr(
            mrp_engine.db.session, "execute", lambda query: fake_result
        )
        result = mrp_engine.get_active_bom_lines("PARENT", week)
    assert [line["child_item"] for line in result] == ["ACTIVE"]


def test_t06_shortage_exception():
    item = SimpleNamespace(item_id="COMP-01")
    item_results = [
        {"net": Decimal("12"), "release_week": date(2026, 12, 21),
         "week_start": date(2026, 12, 28)},
        {"net": Decimal("5"), "release_week": date(2026, 12, 7),
         "week_start": date(2026, 12, 14)},
        {"net": Decimal("0"), "release_week": date(2026, 12, 21),
         "week_start": date(2026, 12, 28)}
    ]
    result = mrp_engine.create_run_exceptions(
        "run-123", item, item_results,
        {"COMP-01": ["PARENT-01"]}, date(2026, 12, 16)
    )
    assert len(result) == 2
    assert {row["type"] for row in result} == {"shortage", "past_due"}
    assert all(row["earliest_parent"] == "PARENT-01" for row in result)


def test_t07_cycle_rejected():
    assert mrp_engine.has_bom_cycle({
        "A": ["B"], "B": ["C"], "C": ["A"]
    }) is True
    assert mrp_engine.has_bom_cycle({
        "A": ["B"], "B": ["C"], "C": []
    }) is False


def test_t08_reproducibility():
    item = SimpleNamespace(
        item_id="REPEATABLE-ITEM", lot_size_rule="FOQ",
        foq_qty=Decimal("25"), safety_stock=Decimal("10"),
        lead_time_days=7, moq=None
    )
    weeks = [date(2026, 12, 21), date(2026, 12, 28)]
    gross = {weeks[0]: Decimal("40"), weeks[1]: Decimal("20")}
    scheduled = {weeks[0]: Decimal("5"), weeks[1]: Decimal("0")}
    first = mrp_engine.plan_l4l_or_foq(
        item, weeks, gross, scheduled, Decimal("10")
    )
    second = mrp_engine.plan_l4l_or_foq(
        item, weeks, gross, scheduled, Decimal("10")
    )
    assert first == second
