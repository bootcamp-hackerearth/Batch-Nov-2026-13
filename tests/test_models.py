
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
    
from app.models import MPSLine, Inventory


def test_mps_line_table_name():
    assert MPSLine.__tablename__ == "mps_line"


def test_mps_line_columns():
    columns = MPSLine.__table__.columns.keys()

    assert "mps_line_id" in columns
    assert "item_id" in columns
    assert "week_start" in columns
    assert "quantity" in columns
    assert "source" in columns


def test_mps_line_primary_key():
    primary_keys = [
        column.name
        for column in MPSLine.__table__.primary_key.columns
    ]

    assert primary_keys == ["mps_line_id"]


def test_mps_line_foreign_key():
    foreign_keys = list(
        MPSLine.__table__.c.item_id.foreign_keys
    )

    assert foreign_keys[0].target_fullname == "item.item_id"


def test_inventory_table_name():
    assert Inventory.__tablename__ == "inventory"


def test_inventory_columns():
    columns = Inventory.__table__.columns.keys()

    assert "item_id" in columns
    assert "on_hand" in columns
    assert "scheduled_receipts" in columns
    assert "as_of" in columns


def test_inventory_primary_key():
    primary_keys = [
        column.name
        for column in Inventory.__table__.primary_key.columns
    ]

    assert primary_keys == ["item_id"]


def test_inventory_foreign_key():
    foreign_keys = list(
        Inventory.__table__.c.item_id.foreign_keys
    )

    assert foreign_keys[0].target_fullname == "item.item_id"



from app.models.mrp_run import MRPRun
from app.models.requirement import Requirement


def test_mrp_run_table_name():
    assert MRPRun.__tablename__ == "mrp_run"


def test_mrp_run_columns():
    expected = {
        "run_id",
        "mode",
        "horizon_weeks",
        "started_at",
        "finished_at",
        "status",
    }
    assert expected.issubset(MRPRun.__table__.columns.keys())


def test_mrp_run_primary_key():
    pk = {column.name for column in MRPRun.__table__.primary_key.columns}
    assert pk == {"run_id"}


def test_requirement_table_name():
    assert Requirement.__tablename__ == "requirement"


def test_requirement_columns():
    expected = {
        "run_id",
        "item_id",
        "week_start",
        "gross",
        "scheduled_receipts",
        "projected_on_hand",
        "net",
        "planned_receipt",
        "release_week",
    }
    assert expected.issubset(Requirement.__table__.columns.keys())


def test_requirement_composite_primary_key():
    pk = {
        column.name
        for column in Requirement.__table__.primary_key.columns
    }
    assert pk == {"run_id", "item_id", "week_start"}


def test_requirement_foreign_keys():
    foreign_keys = {
        fk.target_fullname
        for fk in Requirement.__table__.foreign_keys
    }
    assert "mrp_run.run_id" in foreign_keys
    assert "item.item_id" in foreign_keys

from datetime import date
import uuid

from app.models import MRPException, MRPRun


def test_exception_model_tablename():
    assert MRPException.__tablename__ == "exception"


def test_exception_model_columns():
    columns = MRPException.__table__.columns

    assert "exception_id" in columns
    assert "run_id" in columns
    assert "item_id" in columns
    assert "week_start" in columns
    assert "type" in columns
    assert "quantity" in columns
    assert "earliest_parent" in columns
    assert "message" in columns