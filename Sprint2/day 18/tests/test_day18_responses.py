from datetime import datetime
from app import create_app
from api.responses import success, failure
from api.entities import Trainee


def test_success_response():
    app = create_app("testing")

    with app.app_context():
        response, status = success({"name": "Alice"}, "Created", 201)

        assert status == 201
        assert response.json["success"] is True
        assert response.json["data"]["name"] == "Alice"


def test_failure_response():
    app = create_app("testing")

    with app.app_context():
        response, status = failure("Invalid input", 400)

        assert status == 400
        assert response.json["success"] is False
        assert response.json["message"] == "Invalid input"


def test_trainee_dataclass():
    trainee = Trainee(id=1, name="Alice")
    result = trainee.to_dict()

    assert result["id"] == 1
    assert result["name"] == "Alice"
    assert result["status"] == "active"
    assert isinstance(result["created_at"], str)
    assert datetime.fromisoformat(result["created_at"])
