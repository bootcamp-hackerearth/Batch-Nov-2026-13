
from flask import Blueprint, request


trainees_bp = Blueprint("trainees", __name__)



@trainees_bp.before_request
def log_trainee_request():
    print(f"{request.method} {request.path}")



@trainees_bp.route("", methods=["GET"])
def list_trainees():
    status = request.args.get("status")

    return {
        "message": "List of trainees",
        "status": status
    }



@trainees_bp.route("/<int:trainee_id>", methods=["GET"])
def get_trainee(trainee_id):
    return {
        "message": "Trainee details",
        "trainee_id": trainee_id
    }



@trainees_bp.route("", methods=["POST"])
def create_trainee():
    return {"message": "Trainee created"}, 201


@trainees_bp.route("/<int:trainee_id>", methods=["PUT"])
def replace_trainee(trainee_id):
    return {
        "message": "Trainee replaced",
        "trainee_id": trainee_id
    }, 200



@trainees_bp.route("/<int:trainee_id>", methods=["DELETE"])
def delete_trainee(trainee_id):
    return "", 204
