
from app.models import Item, BOMLine


def test_item_table_name():
    assert Item.__tablename__ == "item"


def test_item_columns():
    expected_columns = {
        "item_id",
        "description",
        "make_or_buy",
        "lot_size_rule",
        "foq_qty",
        "poq_periods",
        "lead_time_days",
        "safety_stock",
        "moq",
        "unit_cost",
        "low_level_code",
    }

    actual_columns = set(Item.__table__.columns.keys())

    assert actual_columns == expected_columns


def test_item_primary_key():
    primary_keys = [
        column.name
        for column in Item.__table__.primary_key.columns
    ]

    assert primary_keys == ["item_id"]


def test_bom_table_name():
    assert BOMLine.__tablename__ == "bom_line"


def test_bom_columns():
    expected_columns = {
        "parent_item",
        "child_item",
        "qty_per",
        "scrap_pct",
        "operation_seq",
        "effective_from",
        "effective_to",
    }

    actual_columns = set(BOMLine.__table__.columns.keys())

    assert actual_columns == expected_columns


def test_bom_composite_primary_key():
    primary_keys = {
        column.name
        for column in BOMLine.__table__.primary_key.columns
    }

    assert primary_keys == {
        "parent_item",
        "child_item",
        "effective_from",
    }


def test_bom_foreign_keys():
    foreign_keys = {
        (fk.parent.name, fk.target_fullname)
        for fk in BOMLine.__table__.foreign_keys
    }

    assert foreign_keys == {
        ("parent_item", "item.item_id"),
        ("child_item", "item.item_id"),
    }


def test_item_has_lead_time_constraint():
    constraints = {
        constraint.name
        for constraint in Item.__table__.constraints
    }

    assert "chk_item_lead_time" in constraints


def test_item_has_lot_size_constraint():
    constraints = {
        constraint.name
        for constraint in Item.__table__.constraints
    }

    assert "chk_item_lot_size_rule" in constraints


def test_bom_has_quantity_constraint():
    constraints = {
        constraint.name
        for constraint in BOMLine.__table__.constraints
    }

    assert "chk_bom_qty" in constraints


def test_bom_has_scrap_constraint():
    constraints = {
        constraint.name
        for constraint in BOMLine.__table__.constraints
    }

    assert "chk_bom_scrap" in constraints
