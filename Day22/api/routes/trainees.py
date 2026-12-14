
from flask import Blueprint, request, jsonify
from dataclasses import dataclass, field
from datetime import datetime


trainees_bp = Blueprint("trainees", __name__)


# --------------------------------------------------
# 1. RESPONSE ENVELOPE HELPERS
# --------------------------------------------------

def success(data=None, message=None, code=200, **metadata):
    response = {
        "status": "success",
        "data": data,
        "message": message
    }

    response.update(metadata)

    return jsonify(response), code


def failure(message, code=400):
    return jsonify({
        "status": "error",
        "data": None,
        "message": message
    }), code


# Example success envelope:
# {
#     "status": "success",
#     "data": {"id": 1, "name": "Alice", "score": 92},
#     "message": "Trainee retrieved successfully"
# }
#
# Example error envelope:
# {
#     "status": "error",
#     "data": None,
#     "message": "Trainee not found"
# }


# --------------------------------------------------
# 2. TRAINEE DATACLASS
# --------------------------------------------------

@dataclass
class Trainee:
    id: int
    name: str
    score: int
    joined: datetime = field(default_factory=datetime.now)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "score": self.score,
            "joined": self.joined.isoformat()
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id=data["id"],
            name=data["name"],
            score=data["score"]
        )


# --------------------------------------------------
# 3. IN-MEMORY TRAINEE DATA
# --------------------------------------------------

TRAINEES = [
    Trainee(1, "Alice", 92),
    Trainee(2, "Bob", 55),
    Trainee(3, "Charlie", 85),
    Trainee(4, "David", 45),
    Trainee(5, "Emma", 75)
]


# --------------------------------------------------
# 4. VALIDATION FUNCTION
# --------------------------------------------------

def validate_trainee_payload(data: dict | None) -> str | None:

    if data is None:
        return "request body is required"

    if not isinstance(data, dict):
        return "request body must be a JSON object"

    if "name" not in data or "score" not in data:
        return "name and score are required fields"

    name = data["name"]
    score = data["score"]

    if not isinstance(name, str) or not name.strip():
        return "name must be a non-empty string"

    if len(name) > 50:
        return "name must not exceed 50 characters"

    if type(score) is not int:
        return "score must be an integer"

    if not 0 <= score <= 100:
        return f"score must be 0-100, got {score}"

    return None


# --------------------------------------------------
# 5. FIND TRAINEE HELPER
# --------------------------------------------------

def find_trainee(trainee_id: int) -> Trainee | None:

    for trainee in TRAINEES:
        if trainee.id == trainee_id:
            return trainee

    return None


# --------------------------------------------------
# 6. GET ALL TRAINEES - FILTERING AND PAGINATION
# --------------------------------------------------

@trainees_bp.route("/trainees", methods=["GET"])
def get_trainees():

    # Convert trainee objects into dictionaries
    trainees = [trainee.to_dict() for trainee in TRAINEES]

    # Filtering
    status = request.args.get("status")

    if status == "passing":
        trainees = [
            trainee for trainee in trainees
            if trainee["score"] >= 60
        ]

    # Sorting
    sort_by = request.args.get("sort_by")

    if sort_by is not None:
        if sort_by not in ("score", "name"):
            return failure("sort_by must be name or score", 400)

        trainees = sorted(
            trainees,
            key=lambda trainee: trainee[sort_by]
        )

    # Pagination
    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("per_page", default=10, type=int)

    if page < 1:
        return failure("page must be at least 1", 400)

    if per_page < 1:
        return failure("per_page must be at least 1", 400)

    # Total is calculated AFTER filtering and sorting
    total = len(trainees)

    start = (page - 1) * per_page
    end = start + per_page

    paginated_trainees = trainees[start:end]

    return success(
        paginated_trainees,
        message="Trainees retrieved successfully",
        page=page,
        per_page=per_page,
        total=total
    )


# --------------------------------------------------
# 7. GET ONE TRAINEE
# --------------------------------------------------

@trainees_bp.route("/trainees/<int:trainee_id>", methods=["GET"])
def get_one_trainee(trainee_id):

    trainee = find_trainee(trainee_id)

    if trainee is None:
        return failure("Trainee not found", 404)

    return success(
        trainee.to_dict(),
        message="Trainee retrieved successfully"
    )


# --------------------------------------------------
# 8. CREATE TRAINEE - POST
# --------------------------------------------------

@trainees_bp.route("/trainees", methods=["POST"])
def create_trainee():

    data = request.get_json(silent=True)

    error = validate_trainee_payload(data)

    if error:
        return failure(error, 400)

    # Stretch: Duplicate name check (case-insensitive)
    for trainee in TRAINEES:
        if trainee.name.casefold() == data["name"].strip().casefold():
            return failure("Trainee with this name already exists", 409)

    trainee_data = {
        "id": max((trainee.id for trainee in TRAINEES), default=0) + 1,
        "name": data["name"].strip(),
        "score": data["score"]
    }

    trainee = Trainee.from_dict(trainee_data)

    TRAINEES.append(trainee)

    return success(
        trainee.to_dict(),
        message="Trainee created successfully",
        code=201
    )


# --------------------------------------------------
# 9. REPLACE TRAINEE - PUT
# --------------------------------------------------

@trainees_bp.route("/trainees/<int:trainee_id>", methods=["PUT"])
def replace_trainee(trainee_id):

    trainee = find_trainee(trainee_id)

    if trainee is None:
        return failure("Trainee not found", 404)

    data = request.get_json(silent=True)

    error = validate_trainee_payload(data)

    if error:
        return failure(error, 400)

    trainee.name = data["name"].strip()
    trainee.score = data["score"]

    return success(
        trainee.to_dict(),
        message="Trainee replaced successfully"
    )


# --------------------------------------------------
# 10. UPDATE TRAINEE - PATCH
# --------------------------------------------------

@trainees_bp.route("/trainees/<int:trainee_id>", methods=["PATCH"])
def update_trainee(trainee_id):

    trainee = find_trainee(trainee_id)

    if trainee is None:
        return failure("Trainee not found", 404)

    data = request.get_json(silent=True)

    if data is None:
        return failure("request body is required", 400)

    if not isinstance(data, dict):
        return failure("request body must be a JSON object", 400)

    if not data:
        return failure("at least one field must be provided", 400)

    # Reject fields other than name and score
    allowed_fields = {"name", "score"}

    if not set(data).issubset(allowed_fields):
        return failure("only name and score can be updated", 400)

    # Merge existing values with supplied fields
    updated_data = {
        "name": trainee.name,
        "score": trainee.score
    }

    updated_data.update(data)

    error = validate_trainee_payload(updated_data)

    if error:
        return failure(error, 400)

    trainee.name = updated_data["name"].strip()
    trainee.score = updated_data["score"]

    return success(
        trainee.to_dict(),
        message="Trainee updated successfully"
    )


# --------------------------------------------------
# 11. DELETE TRAINEE
# --------------------------------------------------

@trainees_bp.route("/trainees/<int:trainee_id>", methods=["DELETE"])
def delete_trainee(trainee_id):

    trainee = find_trainee(trainee_id)

    if trainee is None:
        return failure("Trainee not found", 404)

    TRAINEES.remove(trainee)

    # HTTP 204 must have an empty response body.
    return "", 204


# --------------------------------------------------
# 12. ASSIGNMENT EVIDENCE COMMENTS
# --------------------------------------------------

# Serialization error demonstration:
# jsonify(TRAINEES[0])
# TypeError: Object of type Trainee is not JSON serializable
#
# Fixed using:
# success(TRAINEES[0].to_dict())


# PUT and PATCH with the same partial body:
#
# PUT /trainees/1
# Body: {"score": 85}
# Response: 400
# {
#     "status": "error",
#     "data": null,
#     "message": "name and score are required fields"
# }
#
# PATCH /trainees/1
# Body: {"score": 85}
# Response: 200
# {
#     "status": "success",
#     "data": {
#         "id": 1,
#         "name": "Alice",
#         "score": 85,
#         "joined": "original joining date"
#     },
#     "message": "Trainee updated successfully"
# }
#
# PUT replaces the complete resource, so name is required.
# PATCH updates only supplied fields, so name remains unchanged.


# Filtering and pagination:
#
# WRONG ORDER (demonstration only):
# 1. Paginate all trainees.
# 2. Filter the paginated records.
# This can make total and page results misleading because
# non-passing trainees may occupy the page before filtering.
#
# CORRECT ORDER:
# 1. Filter.
# 2. Sort.
# 3. Calculate filtered total.
# 4. Paginate.
#
# GET /trainees?status=passing&page=1&per_page=1
# With initial data:
# data contains Alice (score 92)
# page = 1
# per_page = 1
# total = 3


# Duplicate trainee name:
# POST {"name": "alice", "score": 80}
# Response: 409 Conflict
#
# 409 is appropriate because the request is valid in format,
# but conflicts with an existing resource's unique name.
# 400 is more appropriate for malformed or invalid input.

# PUT /trainees/1
# Request: {"score": 85}
# Status: 400
# Message: name and score are required fields

# PATCH /trainees/1
# Request: {"score": 85}
# Status: 200
# Name remains Alice, score becomes 85.
