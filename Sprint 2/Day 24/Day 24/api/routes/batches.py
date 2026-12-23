from flask import Blueprint, jsonify

from extensions import db
from api.models.batch import Batch

batches_bp = Blueprint("batches", __name__)


@batches_bp.get("/batches/<int:batch_id>/trainees")
def get_batch_trainees(batch_id):
    batch = db.session.get(Batch, batch_id)
    if batch is None:
        return jsonify({"error": "Batch not found"}), 404

    return jsonify({
        "batch_id": batch.id,
        "batch_name": batch.name,
        "trainees": [trainee.to_dict() for trainee in batch.trainees],
    }), 200
