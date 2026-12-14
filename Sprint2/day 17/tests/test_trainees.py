from app import create_app
from api.routes.trainees import trainees

def test_trainee_blueprint_routes():
    client = create_app("testing").test_client()

    assert client.get("/api/v1/trainees").status_code == 200
    assert client.get("/api/v1/trainees/1").status_code == 200
    assert client.get("/api/v1/trainees?status=active").status_code == 200

    response = client.post(
        "/api/v1/trainees",
        json={"name": "Charlie"}
    )
    assert response.status_code == 201

    response = client.put(
        "/api/v1/trainees/1",
        json={"name": "Alice Updated", "status": "active"}
    )
    assert response.status_code == 200

    assert client.delete("/api/v1/trainees/1").status_code == 204

def test_automatic_405():
    client = create_app("testing").test_client()
    assert client.delete("/api/v1/trainees").status_code == 405
