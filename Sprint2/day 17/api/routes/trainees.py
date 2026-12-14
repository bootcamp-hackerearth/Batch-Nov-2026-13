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
    if status:
        return [t for t in trainees if t["status"] == status]
    return trainees

@trainees_bp.route("/<int:trainee_id>", methods=["GET"])
def get_trainee(trainee_id):
    trainee = next((t for t in trainees if t["id"] == trainee_id), None)
    if trainee is None:
        return {"error": "Trainee not found"}, 404
    return trainee

@trainees_bp.route("", methods=["POST"])
def create_trainee():
    data = request.get_json()
    trainee = {
        "id": max([t["id"] for t in trainees], default=0) + 1,
        "name": data["name"],
        "status": data.get("status", "active")
    }
    trainees.append(trainee)
    return trainee, 201

@trainees_bp.route("/<int:trainee_id>", methods=["PUT"])
def update_trainee(trainee_id):
    trainee = next((t for t in trainees if t["id"] == trainee_id), None)
    if trainee is None:
        return {"error": "Trainee not found"}, 404
    data = request.get_json()
    trainee["name"] = data["name"]
    trainee["status"] = data["status"]
    return trainee, 200

@trainees_bp.route("/<int:trainee_id>", methods=["DELETE"])
def delete_trainee(trainee_id):
    trainee = next((t for t in trainees if t["id"] == trainee_id), None)
    if trainee is None:
        return {"error": "Trainee not found"}, 404
    trainees.remove(trainee)
    return "", 204
