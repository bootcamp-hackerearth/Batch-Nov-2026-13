from flask import url_for
from app import create_app

def test_batches_blueprint():
    client = create_app("testing").test_client()
    response = client.get("/api/v1/batches")
    assert response.status_code == 200
    assert len(response.json) == 2

def test_url_for_prefix_change():
    app_v1 = create_app("testing")
    with app_v1.test_request_context():
        url_v1 = url_for("trainees.get_trainee", trainee_id=7)

    app_v2 = create_app({
        "TESTING": True,
        "SECRET_KEY": "test",
        "DATABASE_URL": "sqlite:///:memory:",
        "API_PREFIX": "/api/v2"
    })
    with app_v2.test_request_context():
        url_v2 = url_for("trainees.get_trainee", trainee_id=7)

    assert url_v1 == "/api/v1/trainees/7"
    assert url_v2 == "/api/v2/trainees/7"

def test_before_request_is_blueprint_scoped():
    app = create_app("testing")

    # The hook belongs to trainees only; batches does not trigger it.
    assert "trainees" in app.before_request_funcs
    assert "batches" not in app.before_request_funcs
