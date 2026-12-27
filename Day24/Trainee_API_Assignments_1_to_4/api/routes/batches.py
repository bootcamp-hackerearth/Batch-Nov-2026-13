from flask import Blueprint
from app import db
from api.models import Batch
from api.routes.trainees import success
from api.exceptions import TraineeNotFoundError
batches_bp=Blueprint("batches",__name__)
@batches_bp.get("/<int:batch_id>/trainees")
def batch_trainees(batch_id):
    batch=db.session.get(Batch,batch_id)
    if batch is None: raise TraineeNotFoundError(f"Batch {batch_id} not found.")
    return success([t.to_dict() for t in batch.trainees],f"Trainees in batch {batch_id} retrieved.")
