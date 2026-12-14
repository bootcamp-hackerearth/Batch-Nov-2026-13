from flask import Blueprint

batches_bp = Blueprint("batches", __name__)

@batches_bp.route("", methods=["GET"])
def get_batches():
    return [
        {"id": 1, "name": "November 2026"},
        {"id": 2, "name": "December 2026"}
    ]
