from datetime import date, datetime
from app import db
from app.models.mrp_run import MRPRun
from app.models.requirement import Requirement
from app.models.item import Item


def test_create_mrp_run(client):
    response = client.post(
        "/api/v1/mrp/runs",
        json={
            "mode": "full",
            "horizon_weeks": 12
        }
    )

    assert response.status_code == 201

    data = response.get_json()

    assert "run_id" in data
    assert data["mode"] == "full"
    assert data["horizon_weeks"] == 12
    assert data["status"] == "complete"


def test_create_mrp_run_conflict(client):
    existing_run = MRPRun(
        mode="full",
        horizon_weeks=12,
        started_at=datetime.utcnow(),
        status="running"
    )

    db.session.add(existing_run)
    db.session.commit()

    response = client.post(
        "/api/v1/mrp/runs",
        json={
            "mode": "full",
            "horizon_weeks": 12
        }
    )

    assert response.status_code == 409


def test_create_mrp_run_invalid_mode(client):
    response = client.post(
        "/api/v1/mrp/runs",
        json={
            "mode": "invalid",
            "horizon_weeks": 12
        }
    )

    assert response.status_code == 422


def test_create_mrp_run_invalid_horizon(client):
    response = client.post(
        "/api/v1/mrp/runs",
        json={
            "mode": "full",
            "horizon_weeks": 0
        }
    )

    assert response.status_code == 422


def test_get_planned_orders_unknown_run(client):
    response = client.get(
        "/api/v1/mrp/runs/unknown-run/planned-orders"
    )

    assert response.status_code == 404


def test_get_planned_orders(client):
    item = Item(
        item_id="ITEM001",
        description="Test Item"
    )

    run = MRPRun(
        mode="full",
        horizon_weeks=12,
        started_at=datetime.utcnow(),
        status="complete"
    )

    db.session.add_all([item, run])
    db.session.commit()

    requirement = Requirement(
        run_id=run.run_id,
        item_id=item.item_id,
        week_start=date(2026, 12, 14),
        gross=100,
        scheduled_receipts=10,
        projected_on_hand=20,
        net=70,
        planned_receipt=70,
        release_week=date(2026, 12, 7)
    )

    db.session.add(requirement)
    db.session.commit()

    response = client.get(
        f"/api/v1/mrp/runs/{run.run_id}/planned-orders"
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["run_id"] == run.run_id
    assert len(data["planned_orders"]) == 1
    assert data["planned_orders"][0]["item_id"] == "ITEM001"
    assert data["planned_orders"][0]["planned_receipt"] == 70.0


def test_get_planned_orders_filter_by_item(client):
    item1 = Item(
        item_id="ITEM001",
        description="Item One"
    )

    item2 = Item(
        item_id="ITEM002",
        description="Item Two"
    )

    run = MRPRun(
        mode="full",
        horizon_weeks=12,
        started_at=datetime.utcnow(),
        status="complete"
    )

    db.session.add_all([item1, item2, run])
    db.session.commit()

    requirements = [
        Requirement(
            run_id=run.run_id,
            item_id="ITEM001",
            week_start=date(2026, 12, 14),
            gross=100,
            scheduled_receipts=0,
            projected_on_hand=0,
            net=100,
            planned_receipt=100
        ),
        Requirement(
            run_id=run.run_id,
            item_id="ITEM002",
            week_start=date(2026, 12, 14),
            gross=50,
            scheduled_receipts=0,
            projected_on_hand=0,
            net=50,
            planned_receipt=50
        )
    ]

    db.session.add_all(requirements)
    db.session.commit()

    response = client.get(
        f"/api/v1/mrp/runs/{run.run_id}/planned-orders?item_id=ITEM001"
    )

    assert response.status_code == 200

    data = response.get_json()

    assert len(data["planned_orders"]) == 1
    assert data["planned_orders"][0]["item_id"] == "ITEM001"

def test_get_exceptions_unknown_run(client):
    response = client.get(
        "/api/v1/mrp/runs/unknown-run/exceptions"
    )

    assert response.status_code == 404


def test_get_run_diff_unknown_run(client):
    response = client.get(
        "/api/v1/mrp/runs/unknown-run/diff?against=another-unknown-run"
    )

    assert response.status_code == 404