from app import create_app

def test_full_crud():
    app = create_app("testing")
    client = app.test_client()

    # GET
    response = client.get("/api/v1/trainees")
    assert response.status_code == 200

    # POST
    response = client.post(
        "/api/v1/trainees",
        json={"name": "Charlie", "status": "active"}
    )
    assert response.status_code == 201
    trainee_id = response.json["id"]

    # PUT
    response = client.put(
        f"/api/v1/trainees/{trainee_id}",
        json={"name": "David", "status": "inactive"}
    )
    assert response.status_code == 200
    assert response.json["name"] == "David"

    # PATCH
    response = client.patch(
        f"/api/v1/trainees/{trainee_id}",
        json={"name": "David Updated"}
    )
    assert response.status_code == 200
    assert response.json["name"] == "David Updated"
    assert response.json["status"] == "inactive"

    # DELETE
    response = client.delete(f"/api/v1/trainees/{trainee_id}")
    assert response.status_code == 204

    # Verify deletion
    response = client.get(f"/api/v1/trainees/{trainee_id}")
    assert response.status_code == 404
