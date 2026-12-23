from flask import Blueprint, jsonify, request
from sqlalchemy import func, select

from extensions import db
from api.models.trainee import Trainee

trainees_bp = Blueprint("trainees", __name__)


def response_error(message, status_code):
    """Consistent JSON error response for this standalone example."""
    return jsonify({"error": message}), status_code


def validate_payload(data, *, require_email=True):
    if not isinstance(data, dict):
        return "Request body must be a JSON object"

    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        return "Name is required and must be a non-empty string"

    score = data.get("score")
    if type(score) is not int:
        return "Score must be an integer"
    if not 0 <= score <= 100:
        return "Score must be between 0 and 100"

    if require_email or "email" in data:
        email = data.get("email")
        if not isinstance(email, str) or not email.strip():
            return "Email is required and must be a non-empty string"

    return None


def status_for_score(score):
    return "passing" if score >= 60 else "failing"


def commit_or_rollback():
    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise


@trainees_bp.get("/trainees")
def list_trainees():
    status = request.args.get("status")
    if status not in (None, "passing", "failing"):
        return response_error("Invalid status filter", 400)

    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("per_page", default=10, type=int)

    # Reject malformed integer query parameters as well as out-of-range values.
    if page is None or per_page is None or page < 1 or not 1 <= per_page <= 100:
        return response_error("Invalid pagination parameters", 400)

    query = select(Trainee)
    count_query = select(func.count()).select_from(Trainee)

    if status == "passing":
        condition = Trainee.score >= 60
        query = query.where(condition)
        count_query = count_query.where(condition)
    elif status == "failing":
        condition = Trainee.score < 60
        query = query.where(condition)
        count_query = count_query.where(condition)

    total = db.session.execute(count_query).scalar_one()
    trainees = db.session.execute(
        query.order_by(Trainee.id)
        .limit(per_page)
        .offset((page - 1) * per_page)
    ).scalars().all()

    return jsonify({
        "data": [trainee.to_dict() for trainee in trainees],
        "pagination": {
            "page": page,
            "per_page": per_page,
            "total": total,
            "pages": (total + per_page - 1) // per_page,
        },
    }), 200


@trainees_bp.get("/trainees/<int:trainee_id>")
def get_trainee(trainee_id):
    trainee = db.session.get(Trainee, trainee_id)
    if trainee is None:
        return response_error("Trainee not found", 404)

    return jsonify({"data": trainee.to_dict()}), 200


@trainees_bp.post("/trainees")
def create_trainee():
    data = request.get_json(silent=True)
    error = validate_payload(data)
    if error:
        return response_error(error, 400)

    trainee = Trainee(
        name=data["name"].strip(),
        email=data["email"].strip(),
        score=data["score"],
        status=status_for_score(data["score"]),
    )
    db.session.add(trainee)
    commit_or_rollback()

    return jsonify({
        "message": "Trainee created successfully",
        "data": trainee.to_dict(),
    }), 201


@trainees_bp.put("/trainees/<int:trainee_id>")
def replace_trainee(trainee_id):
    trainee = db.session.get(Trainee, trainee_id)
    if trainee is None:
        return response_error("Trainee not found", 404)

    data = request.get_json(silent=True)
    error = validate_payload(data)
    if error:
        return response_error(error, 400)

    trainee.name = data["name"].strip()
    trainee.email = data["email"].strip()
    trainee.score = data["score"]
    trainee.status = status_for_score(data["score"])

    commit_or_rollback()
    return jsonify({
        "message": "Trainee updated successfully",
        "data": trainee.to_dict(),
    }), 200


@trainees_bp.delete("/trainees/<int:trainee_id>")
def delete_trainee(trainee_id):
    trainee = db.session.get(Trainee, trainee_id)
    if trainee is None:
        return response_error("Trainee not found", 404)

    db.session.delete(trainee)
    commit_or_rollback()
    return "", 204


"""
PERSISTENCE EVIDENCE – complete this after manually testing with MySQL.

Before restart:
POST /api/v1/trainees -> status: ______
Created trainee ID: ______

Stop Flask (Ctrl+C), then restart it.

After restart:
GET /api/v1/trainees/<id> -> status: ______
Record still present: YES / NO

Conclusion: MySQL-backed records survive an application restart.
Unlike Day 18's in-memory list, the records are stored persistently.

Do not claim the test passed until you have run it and filled in the
actual response/status evidence.
"""
