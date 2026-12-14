from flask import Blueprint, request, g

trainees_bp = Blueprint("trainees", __name__)

trainees = [
    {"id": 1, "name": "Alice", "status": "active"},
    {"id": 2, "name": "Bob", "status": "inactive"}
]

@trainees_bp.before_request
def before_trainee_request():
    g.trainees_hook = True

@trainees_bp.route("", methods=["GET"])
def get_trainees():
    status = request.args.get("status")

    try:
        page = int(request.args.get("page", 1))
        per_page = int(request.args.get("per_page", 10))
    except ValueError:
        return {"error": "page and per_page must be integers"}, 400

    if page < 1 or per_page < 1:
        return {"error": "page and per_page must be positive"}, 400

    filtered_trainees = trainees

    if status:
        if status not in ["active", "inactive"]:
            return {"error": "Invalid status"}, 400
        filtered_trainees = [
            t for t in trainees if t["status"] == status
        ]

    total = len(filtered_trainees)
    start = (page - 1) * per_page
    end = start + per_page
    paginated_trainees = filtered_trainees[start:end]

    return {
        "success": True,
        "data": paginated_trainees,
        "pagination": {
            "page": page,
            "per_page": per_page,
            "total": total,
            "total_pages": (total + per_page - 1) // per_page
        }
    }

@trainees_bp.route("/<int:trainee_id>", methods=["GET"])
def get_trainee(trainee_id):
    trainee = next((t for t in trainees if t["id"] == trainee_id), None)
    if trainee is None:
        return {"error": "Trainee not found"}, 404
    return trainee

@trainees_bp.route("", methods=["POST"])
def create_trainee():
    if not request.is_json:
        return {"error": "JSON required"}, 415

    data = request.get_json()
    if not isinstance(data, dict):
        return {"error": "JSON object required"}, 400

    name = data.get("name")
    status = data.get("status", "active")

    if not isinstance(name, str) or not name.strip():
        return {"error": "Valid name is required"}, 400

    if status not in ["active", "inactive"]:
        return {"error": "Invalid status"}, 400

    trainee = {
        "id": max([t["id"] for t in trainees], default=0) + 1,
        "name": name.strip(),
        "status": status
    }
    trainees.append(trainee)
    return trainee, 201

@trainees_bp.route("/<int:trainee_id>", methods=["PUT"])
def update_trainee(trainee_id):
    trainee = next((t for t in trainees if t["id"] == trainee_id), None)
    if trainee is None:
        return {"error": "Trainee not found"}, 404

    if not request.is_json:
        return {"error": "JSON required"}, 415

    data = request.get_json()
    if not isinstance(data, dict):
        return {"error": "JSON object required"}, 400

    name = data.get("name")
    status = data.get("status")

    if not isinstance(name, str) or not name.strip():
        return {"error": "Valid name is required"}, 400

    if status not in ["active", "inactive"]:
        return {"error": "Invalid status"}, 400

    trainee["name"] = name.strip()
    trainee["status"] = status
    return trainee, 200

@trainees_bp.route("/<int:trainee_id>", methods=["PATCH"])
def patch_trainee(trainee_id):
    trainee = next((t for t in trainees if t["id"] == trainee_id), None)
    if trainee is None:
        return {"error": "Trainee not found"}, 404

    if not request.is_json:
        return {"error": "JSON required"}, 415

    data = request.get_json()
    if not isinstance(data, dict) or not data:
        return {"error": "Provide fields to update"}, 400

    if not set(data).issubset({"name", "status"}):
        return {"error": "Only name and status can be updated"}, 400

    if "name" in data:
        if not isinstance(data["name"], str) or not data["name"].strip():
            return {"error": "Valid name is required"}, 400

    if "status" in data:
        if data["status"] not in ["active", "inactive"]:
            return {"error": "Invalid status"}, 400

    trainee.update(data)
    return trainee, 200

@trainees_bp.route("/<int:trainee_id>", methods=["DELETE"])
def delete_trainee(trainee_id):
    trainee = next((t for t in trainees if t["id"] == trainee_id), None)
    if trainee is None:
        return {"error": "Trainee not found"}, 404

    trainees.remove(trainee)
    return "", 204
