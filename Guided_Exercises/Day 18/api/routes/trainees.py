
from flask import Blueprint, request, jsonify
from dataclasses import dataclass, field
from datetime import datetime


trainees_bp = Blueprint("trainees", __name__)


# ==========================================
# ASSIGNMENT 2 - TASK 1: RESPONSE ENVELOPES
# ==========================================

def success(data=None, message=None, code=200):
    return jsonify({
        "status": "success",
        "data": data,
        "message": message
    }), code


def failure(message, code=400):
    return jsonify({
        "status": "error",
        "data": None,
        "message": message
    }), code


# ==========================================
# ASSIGNMENT 2 - TASK 2: DATACLASS MODEL
# ==========================================

@dataclass
class Trainee:
    id: int
    name: str
    score: int
    joined: datetime = field(default_factory=datetime.now)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "score": self.score,
            "joined": self.joined.isoformat()
        }

    @classmethod
    def from_dict(cls, data: dict):
        joined = data.get("joined")

        if isinstance(joined, str):
            joined = datetime.fromisoformat(joined)

        return cls(
            id=data["id"],
            name=data["name"],
            score=data["score"],
            joined=joined if joined else datetime.now()
        )


# In-memory trainee storage

TRAINEES = [
    Trainee(1, "Alice", 90),
    Trainee(2, "Bob", 55),
    Trainee(3, "Charlie", 75)
]

NEXT_ID = 4


# ==========================================
# ASSIGNMENT 1: VALIDATION
# ==========================================

def validate_trainee_payload(data: dict | None) -> str | None:

    if data is None:
        return "request body is required"

    if not isinstance(data, dict):
        return "request body must be a JSON object"

    if "name" not in data or "score" not in data:
        return "name and score are required fields"

    name = data["name"]

    if not isinstance(name, str) or not name.strip():
        return "name must be a non-empty string"

    if len(name) > 50:
        return "name must not exceed 50 characters"

    score = data["score"]

    if type(score) is not int:
        return "score must be an integer"

    if not 0 <= score <= 100:
        return f"score must be 0-100, got {score}"

    return None


# ==========================================
# ASSIGNMENT 3 - TASK 1 & 2: FIND HELPER
# ==========================================

def find_trainee(trainee_id) -> Trainee | None:

    for trainee in TRAINEES:
        if trainee.id == trainee_id:
            return trainee

    return None


# ==========================================
# ASSIGNMENT 3: GET ALL TRAINEES
# ASSIGNMENT 4: FILTERING AND PAGINATION
# ==========================================

@trainees_bp.route("/trainees", methods=["GET"])
def get_trainees():

    # Get all trainees
    filtered = TRAINEES.copy()

    # Filter passing trainees
    status = request.args.get("status")

    if status == "passing":
        filtered = [
            trainee for trainee in filtered
            if trainee.score >= 60
        ]

    # Stretch: Sorting
    sort_by = request.args.get("sort_by")

    if sort_by:
        if sort_by not in ["score", "name"]:
            return failure("Invalid sort_by value", 400)

        filtered.sort(
            key=lambda trainee: getattr(trainee, sort_by)
        )

    # Pagination
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 10, type=int)

    if page < 1 or per_page < 1:
        return failure("page and per_page must be positive integers", 400)

    # Total after filtering
    total = len(filtered)

    # Paginate after filtering and sorting
    start = (page - 1) * per_page
    end = start + per_page

    paginated = filtered[start:end]

    data = [trainee.to_dict() for trainee in paginated]

    # Use success envelope and add pagination metadata
    response, code = success(data)

    body = response.get_json()

    body["page"] = page
    body["per_page"] = per_page
    body["total"] = total

    return jsonify(body), code


# ==========================================
# ASSIGNMENT 3: GET ONE TRAINEE
# ==========================================

@trainees_bp.route("/trainees/<int:trainee_id>", methods=["GET"])
def get_trainee(trainee_id):

    trainee = find_trainee(trainee_id)

    if trainee is None:
        return failure("Trainee not found", 404)

    return success(trainee.to_dict())


# ==========================================
# ASSIGNMENT 3: CREATE TRAINEE
# ==========================================

@trainees_bp.route("/trainees", methods=["POST"])
def create_trainee():

    global NEXT_ID

    data = request.get_json(silent=True)

    error = validate_trainee_payload(data)

    if error:
        return failure(error, 400)

    # Stretch: Check duplicate names (case-insensitive)
    for trainee in TRAINEES:
        if trainee.name.lower() == data["name"].lower():

            # 409 Conflict: the request is valid,
            # but conflicts with an existing resource.
            return failure("Trainee name already exists", 409)

    trainee_data = {
        **data,
        "id": NEXT_ID
    }

    trainee = Trainee.from_dict(trainee_data)

    TRAINEES.append(trainee)

    NEXT_ID += 1

    return success(trainee.to_dict(), "Trainee created", 201)


# ==========================================
# ASSIGNMENT 3: PUT - REPLACE TRAINEE
# ==========================================

@trainees_bp.route("/trainees/<int:trainee_id>", methods=["PUT"])
def replace_trainee(trainee_id):

    trainee = find_trainee(trainee_id)

    if trainee is None:
        return failure("Trainee not found", 404)

    data = request.get_json(silent=True)

    # PUT requires the complete payload
    error = validate_trainee_payload(data)

    if error:
        return failure(error, 400)

    # Replace the trainee while preserving ID and joined date
    new_data = {
        **data,
        "id": trainee.id,
        "joined": trainee.joined.isoformat()
    }

    updated_trainee = Trainee.from_dict(new_data)

    index = TRAINEES.index(trainee)

    TRAINEES[index] = updated_trainee

    return success(
        updated_trainee.to_dict(),
        "Trainee replaced"
    )


# ==========================================
# ASSIGNMENT 3: PATCH - UPDATE TRAINEE
# ==========================================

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

    # Merge existing values with supplied fields
    updated_data = trainee.to_dict()

    updated_data.update(data)

    # Validate the complete merged payload
    error = validate_trainee_payload(updated_data)

    if error:
        return failure(error, 400)

    updated_trainee = Trainee.from_dict(updated_data)

    index = TRAINEES.index(trainee)

    TRAINEES[index] = updated_trainee

    return success(
        updated_trainee.to_dict(),
        "Trainee updated"
    )


# ==========================================
# ASSIGNMENT 3: DELETE TRAINEE
# ==========================================

@trainees_bp.route("/trainees/<int:trainee_id>", methods=["DELETE"])
def delete_trainee(trainee_id):

    trainee = find_trainee(trainee_id)

    if trainee is None:
        return failure("Trainee not found", 404)

    TRAINEES.remove(trainee)

    # HTTP 204 must have no response body
    return "", 204


# ==========================================
# ASSIGNMENT 2: REQUIRED EVIDENCE
# ==========================================

# Returning a raw Trainee through jsonify causes:
# TypeError: Object of type Trainee is not JSON serializable
#
# Fixed by using trainee.to_dict() before jsonify.

# Success envelope example:
# {
#   "status": "success",
#   "data": {"id": 1, "name": "Alice", "score": 90},
#   "message": null
# }

# Error envelope example:
# {
#   "status": "error",
#   "data": null,
#   "message": "Trainee not found"
# }


# ==========================================
# ASSIGNMENT 3: PUT VS PATCH EVIDENCE
# ==========================================

# PUT /trainees/1 with {"score": 85}
# Output: 400
# Message: name and score are required fields

# PATCH /trainees/1 with {"score": 85}
# Output: 200
# Name remains unchanged, score becomes 85.


# ==========================================
# ASSIGNMENT 4: FILTERING EVIDENCE
# ==========================================

# GET /trainees?status=passing&page=1&per_page=1
# Filtering happens before pagination.
# Total represents the number of passing trainees,
# not the total number of trainees in the store.


# ==========================================
# REFLECTIONS
# ==========================================

# Assignment 2:
# to_dict() keeps JSON serialization separate from storage.
# When SQLAlchemy replaces the dataclass, we can keep the
# same output structure by maintaining the same method.

# Assignment 3:
# find_trainee() avoids duplicated lookup logic.
# If database lookup changes next week, we only need to
# update this helper instead of changing every route.

# Assignment 4:
# Total must represent the filtered count.
# Otherwise, a client UI may show incorrect page counts
# and allow users to navigate to empty pages.
