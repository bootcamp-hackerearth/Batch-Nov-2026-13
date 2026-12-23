
from api import create_app

app = create_app()
client = app.test_client()


def test_list_trainees():
    response = client.get("/api/v1/trainees")
    assert response.status_code == 200


def test_get_trainee():
    response = client.get("/api/v1/trainees/7")
    assert response.status_code == 200


def test_create_trainee():
    response = client.post("/api/v1/trainees")
    assert response.status_code == 201


def test_replace_trainee():
    response = client.put("/api/v1/trainees/7")
    assert response.status_code == 200


def test_delete_trainee():
    response = client.delete("/api/v1/trainees/7")
    assert response.status_code == 204

def test_list_batches():
    response = client.get("/api/v1/batches")

    assert response.status_code == 200
    assert response.get_json() == {
        "message": "List of batches"
    }