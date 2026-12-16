
from datetime import date, datetime
from decimal import Decimal
from types import SimpleNamespace

from app import db

from app.models import (
    Item,
    BOMLine,
    MPSLine,
    Inventory,
    MRPRun,
    Requirement,
    MRPException,
)

from app.services.mrp_engine import (
    calculate_lot_size,
    calculate_poq_receipts,
    calculate_gross_from_parent,
    run_mrp_calculation,
)


# ============================================================
# EXISTING HELPER TESTS
# ============================================================

def test_l4l_calculation():
    item = SimpleNamespace(
        item_id="ITEM001",
        lot_size_rule="L4L",
        foq_qty=None,
    )

    result = calculate_lot_size(37, item)

    assert result == Decimal("37")


def test_foq_calculation():
    item = SimpleNamespace(
        item_id="ITEM002",
        lot_size_rule="FOQ",
        foq_qty=50,
    )

    result = calculate_lot_size(37, item)

    assert result == Decimal("50")


def test_safety_stock_net_requirement():
    gross = Decimal("30")
    on_hand = Decimal("10")
    safety_stock = Decimal("15")

    net = max(
        Decimal("0"),
        gross + safety_stock - on_hand,
    )

    assert net == Decimal("35")


def test_bom_scrap_calculation():
    bom_line = SimpleNamespace(
        qty_per=2,
        scrap_pct=5,
    )

    result = calculate_gross_from_parent(100, bom_line)

    assert result == Decimal("210")


def test_poq_calculation():
    result = calculate_poq_receipts(
        [10, 20, 15, 5],
        2,
    )

    assert result == [
        Decimal("30"),
        Decimal("0"),
        Decimal("20"),
        Decimal("0"),
    ]


# ============================================================
# T-01: BOM EXPLOSION WITH SCRAP
# ============================================================

def test_t01_bom_explosion_with_scrap(app):
    week = date(2026, 12, 14)

    parent = Item(
        item_id="FG001",
        description="Finished Product",
        make_or_buy="make",
        lot_size_rule="L4L",
        lead_time_days=0,
        safety_stock=0,
    )

    component = Item(
        item_id="RM001",
        description="Raw Material",
        make_or_buy="buy",
        lot_size_rule="L4L",
        lead_time_days=0,
        safety_stock=0,
    )

    db.session.add_all([parent, component])
    db.session.flush()

    bom = BOMLine(
        parent_item="FG001",
        child_item="RM001",
        qty_per=2,
        scrap_pct=5,
        operation_seq=1,
        effective_from=week,
        effective_to=None,
    )

    mps = MPSLine(
        item_id="FG001",
        week_start=week,
        quantity=100,
        source="forecast",
    )

    run = MRPRun(
        mode="full",
        horizon_weeks=2,
        started_at=datetime(2026, 12, 14),
        status="running",
    )

    db.session.add_all([bom, mps, run])
    db.session.commit()

    result = run_mrp_calculation(
        run.run_id,
        planning_start=week,
    )

    assert result["status"] == "complete"

    requirement = db.session.get(
        Requirement,
        (run.run_id, "RM001", week),
    )

    assert requirement is not None
    assert requirement.gross == Decimal("210.00")
    assert requirement.planned_receipt == Decimal("210.00")


# ============================================================
# T-02: LOT-FOR-LOT (L4L)
# ============================================================

def test_t02_l4l_actual_mrp_calculation(app):
    week = date(2026, 12, 14)

    item = Item(
        item_id="L4L001",
        description="L4L Test Item",
        make_or_buy="buy",
        lot_size_rule="L4L",
        lead_time_days=0,
        safety_stock=0,
    )

    db.session.add(item)

    mps = MPSLine(
        item_id="L4L001",
        week_start=week,
        quantity=37,
        source="forecast",
    )

    run = MRPRun(
        mode="full",
        horizon_weeks=2,
        started_at=datetime(2026, 12, 14),
        status="running",
    )

    db.session.add_all([mps, run])
    db.session.commit()

    run_mrp_calculation(
        run.run_id,
        planning_start=week,
    )

    requirement = db.session.get(
        Requirement,
        (run.run_id, "L4L001", week),
    )

    assert requirement is not None
    assert requirement.net == Decimal("37.00")
    assert requirement.planned_receipt == Decimal("37.00")


# ============================================================
# T-03: FIXED ORDER QUANTITY (FOQ)
# ============================================================

def test_t03_foq_actual_mrp_calculation(app):
    week = date(2026, 12, 14)

    item = Item(
        item_id="FOQ001",
        description="FOQ Test Item",
        make_or_buy="buy",
        lot_size_rule="FOQ",
        foq_qty=50,
        lead_time_days=0,
        safety_stock=0,
    )

    db.session.add(item)

    mps = MPSLine(
        item_id="FOQ001",
        week_start=week,
        quantity=37,
        source="forecast",
    )

    run = MRPRun(
        mode="full",
        horizon_weeks=2,
        started_at=datetime(2026, 12, 14),
        status="running",
    )

    db.session.add_all([mps, run])
    db.session.commit()

    run_mrp_calculation(
        run.run_id,
        planning_start=week,
    )

    requirement = db.session.get(
        Requirement,
        (run.run_id, "FOQ001", week),
    )

    assert requirement is not None
    assert requirement.net == Decimal("37.00")
    assert requirement.planned_receipt == Decimal("50.00")


# ============================================================
# T-04: SAFETY STOCK
# ============================================================

def test_t04_safety_stock_actual_mrp_calculation(app):
    week = date(2026, 12, 14)

    item = Item(
        item_id="SAFE001",
        description="Safety Stock Test Item",
        make_or_buy="buy",
        lot_size_rule="L4L",
        lead_time_days=0,
        safety_stock=15,
    )

    db.session.add(item)

    inventory = Inventory(
        item_id="SAFE001",
        on_hand=10,
        scheduled_receipts={},
        as_of=datetime(2026, 12, 14),
    )

    mps = MPSLine(
        item_id="SAFE001",
        week_start=week,
        quantity=30,
        source="forecast",
    )

    run = MRPRun(
        mode="full",
        horizon_weeks=2,
        started_at=datetime(2026, 12, 14),
        status="running",
    )

    db.session.add_all([inventory, mps, run])
    db.session.commit()

    run_mrp_calculation(
        run.run_id,
        planning_start=week,
    )

    requirement = db.session.get(
        Requirement,
        (run.run_id, "SAFE001", week),
    )

    assert requirement is not None
    assert requirement.gross == Decimal("30.00")
    assert requirement.net == Decimal("35.00")
    assert requirement.planned_receipt == Decimal("35.00")
    assert requirement.projected_on_hand == Decimal("15.00")


# ============================================================
# T-05: BOM EFFECTIVITY
# ============================================================

def test_t05_bom_effectivity(app):
    week = date(2026, 12, 14)

    parent = Item(
        item_id="FG005",
        description="Effectivity Parent",
        make_or_buy="make",
        lot_size_rule="L4L",
        lead_time_days=0,
        safety_stock=0,
    )

    old_component = Item(
        item_id="RM005A",
        description="Old Component",
        make_or_buy="buy",
        lot_size_rule="L4L",
        lead_time_days=0,
        safety_stock=0,
    )

    new_component = Item(
        item_id="RM005B",
        description="New Component",
        make_or_buy="buy",
        lot_size_rule="L4L",
        lead_time_days=0,
        safety_stock=0,
    )

    db.session.add_all([
        parent,
        old_component,
        new_component,
    ])
    db.session.flush()

    old_bom = BOMLine(
        parent_item="FG005",
        child_item="RM005A",
        qty_per=2,
        scrap_pct=0,
        operation_seq=1,
        effective_from=date(2026, 12, 7),
        effective_to=week,
    )

    new_bom = BOMLine(
        parent_item="FG005",
        child_item="RM005B",
        qty_per=5,
        scrap_pct=0,
        operation_seq=1,
        effective_from=date(2026, 12, 21),
        effective_to=None,
    )

    mps = MPSLine(
        item_id="FG005",
        week_start=week,
        quantity=10,
        source="forecast",
    )

    run = MRPRun(
        mode="full",
        horizon_weeks=2,
        started_at=datetime(2026, 12, 14),
        status="running",
    )

    db.session.add_all([
        old_bom,
        new_bom,
        mps,
        run,
    ])
    db.session.commit()

    run_mrp_calculation(
        run.run_id,
        planning_start=week,
    )

    old_requirement = db.session.get(
        Requirement,
        (run.run_id, "RM005A", week),
    )

    new_requirement = db.session.get(
        Requirement,
        (run.run_id, "RM005B", week),
    )

    assert old_requirement is not None
    assert old_requirement.gross == Decimal("20.00")

    assert new_requirement is not None
    assert new_requirement.gross == Decimal("0.00")


# ============================================================
# T-06: SHORTAGE EXCEPTION
# ============================================================

def test_t06_shortage_exception(app):
    week = date(2026, 12, 14)

    parent = Item(
        item_id="FG006",
        description="Shortage Parent",
        make_or_buy="make",
        lot_size_rule="L4L",
        lead_time_days=7,
        safety_stock=0,
    )

    component = Item(
        item_id="RM006",
        description="Shortage Component",
        make_or_buy="buy",
        lot_size_rule="L4L",
        lead_time_days=0,
        safety_stock=0,
    )

    db.session.add_all([parent, component])
    db.session.flush()

    bom = BOMLine(
        parent_item="FG006",
        child_item="RM006",
        qty_per=12,
        scrap_pct=0,
        operation_seq=1,
        effective_from=date(2026, 12, 7),
        effective_to=None,
    )

    mps = MPSLine(
        item_id="FG006",
        week_start=week,
        quantity=10,
        source="forecast",
    )

    run = MRPRun(
        mode="full",
        horizon_weeks=2,
        started_at=datetime(2026, 12, 14),
        status="running",
    )

    db.session.add_all([bom, mps, run])
    db.session.commit()

    run_mrp_calculation(
        run.run_id,
        planning_start=week,
    )

    exception = MRPException.query.filter_by(
        run_id=run.run_id,
        item_id="RM006",
        exception_type="shortage",
    ).first()

    assert exception is not None
    assert exception.quantity == Decimal("120.00")
    assert exception.earliest_parent == "FG006"
    assert exception.week_start == date(2026, 12, 7)


# ============================================================
# T-07: BOM CYCLE REJECTION
# ============================================================

def test_t07_bom_cycle_rejected(client, app):
    week = date(2026, 12, 14)

    item_a = Item(
        item_id="CYCLE_A",
        description="Cycle Item A",
        make_or_buy="make",
        lot_size_rule="L4L",
        lead_time_days=0,
        safety_stock=0,
    )

    item_b = Item(
        item_id="CYCLE_B",
        description="Cycle Item B",
        make_or_buy="make",
        lot_size_rule="L4L",
        lead_time_days=0,
        safety_stock=0,
    )

    db.session.add_all([item_a, item_b])
    db.session.flush()

    existing_bom = BOMLine(
        parent_item="CYCLE_A",
        child_item="CYCLE_B",
        qty_per=1,
        scrap_pct=0,
        operation_seq=1,
        effective_from=week,
        effective_to=None,
    )

    db.session.add(existing_bom)
    db.session.commit()

    response = client.put(
        "/api/v1/bom/CYCLE_B/lines",
        json=[
            {
                "child_item": "CYCLE_A",
                "qty_per": 1,
                "scrap_pct": 0,
                "operation_seq": 1,
                "effective_from": "2026-12-14",
                "effective_to": None,
            }
        ],
    )

    assert response.status_code == 422
    assert response.get_json()["error"] == "Cycle detected in BOM"

    # Verify the original BOM was not changed.
    existing = BOMLine.query.filter_by(
        parent_item="CYCLE_A",
        child_item="CYCLE_B",
    ).first()

    assert existing is not None

    rejected = BOMLine.query.filter_by(
        parent_item="CYCLE_B",
        child_item="CYCLE_A",
    ).first()

    assert rejected is None


# ============================================================
# T-08: REPRODUCIBILITY
# ============================================================

def test_t08_reproducibility(app):
    week = date(2026, 12, 14)

    item = Item(
        item_id="REP001",
        description="Reproducibility Test Item",
        make_or_buy="buy",
        lot_size_rule="L4L",
        lead_time_days=0,
        safety_stock=5,
    )

    inventory = Inventory(
        item_id="REP001",
        on_hand=10,
        scheduled_receipts={},
        as_of=datetime(2026, 12, 14),
    )

    mps = MPSLine(
        item_id="REP001",
        week_start=week,
        quantity=100,
        source="forecast",
    )

    run1 = MRPRun(
        mode="full",
        horizon_weeks=3,
        started_at=datetime(2026, 12, 14),
        status="running",
    )

    run2 = MRPRun(
        mode="full",
        horizon_weeks=3,
        started_at=datetime(2026, 12, 14),
        status="running",
    )

    db.session.add_all([
        item,
        inventory,
        mps,
        run1,
        run2,
    ])
    db.session.commit()

    # Run the same calculation twice.
    result1 = run_mrp_calculation(
        run1.run_id,
        planning_start=week,
    )

    result2 = run_mrp_calculation(
        run2.run_id,
        planning_start=week,
    )

    assert result1["status"] == "complete"
    assert result2["status"] == "complete"

    def get_requirement_values(run_id):
        rows = Requirement.query.filter_by(
            run_id=run_id
        ).order_by(
            Requirement.item_id,
            Requirement.week_start,
        ).all()

        return [
            (
                row.item_id,
                row.week_start,
                row.gross,
                row.scheduled_receipts,
                row.projected_on_hand,
                row.net,
                row.planned_receipt,
                row.release_week,
            )
            for row in rows
        ]

    first_run_values = get_requirement_values(run1.run_id)
    second_run_values = get_requirement_values(run2.run_id)

    assert first_run_values == second_run_values
