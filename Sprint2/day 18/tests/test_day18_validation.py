from app import create_app

def test_post_validation():
    app = create_app("testing")
    client = app.test_client()

    # Missing name
    response = client.post(
        "/api/v1/trainees",
        json={"status": "active"}
    )
    assert response.status_code == 400
    assert response.json["error"] == "Valid name is required"

    # Invalid status
    response = client.post(
        "/api/v1/trainees",
        json={"name": "Charlie", "status": "pending"}
    )
    assert response.status_code == 400

    # Valid data
    response = client.post(
        "/api/v1/trainees",
        json={"name": "Charlie", "status": "active"}
    )
    assert response.status_code == 201
    assert response.json["name"] == "Charlie"
