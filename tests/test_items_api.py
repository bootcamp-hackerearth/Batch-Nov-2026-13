def test_create_item(client):
    response = client.put(
        "/api/v1/items/ITEM001",
        json={
            "description": "Raw Material",
            "make_or_buy": "buy",
            "lot_size_rule": "L4L",
            "lead_time_days": 10,
            "safety_stock": 50,
            "unit_cost": 25.50
        }
    )

    assert response.status_code == 200

    data = response.get_json()
    assert data["item"]["item_id"] == "ITEM001"
    assert data["item"]["description"] == "Raw Material"
    assert data["item"]["lot_size_rule"] == "L4L"


def test_update_existing_item(client):
    client.put(
        "/api/v1/items/ITEM002",
        json={
            "description": "Old Description",
            "lot_size_rule": "L4L",
            "lead_time_days": 10
        }
    )

    response = client.put(
        "/api/v1/items/ITEM002",
        json={
            "description": "Updated Description",
            "lot_size_rule": "FOQ",
            "lead_time_days": 20
        }
    )

    assert response.status_code == 200

    data = response.get_json()
    assert data["item"]["description"] == "Updated Description"
    assert data["item"]["lot_size_rule"] == "FOQ"
    assert data["item"]["lead_time_days"] == 20


def test_invalid_lot_size_rule(client):
    response = client.put(
        "/api/v1/items/ITEM003",
        json={
            "lot_size_rule": "INVALID",
            "lead_time_days": 10
        }
    )

    assert response.status_code == 422
    assert "error" in response.get_json()


def test_invalid_lead_time_days(client):
    response = client.put(
        "/api/v1/items/ITEM004",
        json={
            "lot_size_rule": "L4L",
            "lead_time_days": 500
        }
    )

    assert response.status_code == 422
    assert "error" in response.get_json()