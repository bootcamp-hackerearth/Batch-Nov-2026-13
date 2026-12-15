
from datetime import datetime

from flask import Blueprint, jsonify

from extensions import db
from models.mrp_run import MRPRun

mrp_bp = Blueprint("mrp", __name__)


@mrp_bp.route(
    "/api/v1/mrp/runs",
    methods=["POST"]
)
def start_mrp_run():

    # Check whether an MRP run is already running
    running_run = MRPRun.query.filter_by(
        status="RUNNING"
    ).first()

    if running_run:
        return jsonify({
            "error": "An MRP run is already running",
            "running_run_id": running_run.id
        }), 409

    try:
        # Create a new MRP run
        new_run = MRPRun(
            status="RUNNING",
            started_at=datetime.utcnow()
        )

        db.session.add(new_run)
        db.session.commit()

        return jsonify({
            "message": "MRP run started successfully",
            "run_id": new_run.id,
            "status": new_run.status,
            "started_at": new_run.started_at.isoformat()
        }), 201

    except Exception:
        db.session.rollback()

        return jsonify({
            "error": "Unable to start MRP run"
        }), 500
