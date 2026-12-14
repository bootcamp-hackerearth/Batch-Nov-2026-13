
import pytest

from app import db
from app.models import Item, BOMLine


@pytest.fixture
def bom_items(app):
    with app.app_context():
        db.session.add_all([
            Item(item_id="PARENT"),
            Item(item_id="CHILD"),
            Item(item_id="GRANDCHILD"),
        ])
        db.session.commit()

        yield

        db.session.rollback()


def test_replace_bom_lines_success(client, bom_items):
    response = client.put(
        "/api/v1/bom/PARENT/lines",
        json=[
            {
                "child_item": "CHILD",
                "qty_per": 2,
                "scrap_pct": 5,
                "operation_seq": 10,
                "effective_from": "2026-01-01"
            }
        ]
    )

    assert response.status_code == 200
    assert "low_level_codes_recomputed" in response.json


def test_replace_bom_lines_detects_cycle(client, bom_items):
    # First create PARENT -> CHILD.
    first_response = client.put(
        "/api/v1/bom/PARENT/lines",
        json=[
            {
                "child_item": "CHILD",
                "qty_per": 1,
                "scrap_pct": 0,
                "effective_from": "2026-01-01"
            }
        ]
    )

    assert first_response.status_code == 200

    # Now CHILD -> PARENT would create a cycle.
    response = client.put(
        "/api/v1/bom/CHILD/lines",
        json=[
            {
                "child_item": "PARENT",
                "qty_per": 1,
                "scrap_pct": 0,
                "effective_from": "2026-01-01"
            }
        ]
    )

    assert response.status_code == 422
    assert "Cycle detected" in response.json["error"]


def test_replace_bom_lines_invalid_scrap_percentage(client, bom_items):
    response = client.put(
        "/api/v1/bom/PARENT/lines",
        json=[
            {
                "child_item": "CHILD",
                "qty_per": 1,
                "scrap_pct": 30,
                "effective_from": "2026-01-01"
            }
        ]
    )

    assert response.status_code == 422
    assert "scrap_pct" in response.json["error"]


def test_replace_bom_lines_parent_not_found(client, bom_items):
    response = client.put(
        "/api/v1/bom/UNKNOWN/lines",
        json=[]
    )

    assert response.status_code == 404
