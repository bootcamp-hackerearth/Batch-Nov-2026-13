
from datetime import datetime, timezone

from flask import Blueprint, jsonify, request

from app import db
from app.models.mrp_run import MRPRun
from app.models.requirement import Requirement
from app.models.exception import MRPException
from app.services.mrp_engine import run_mrp_calculation


mrp_bp = Blueprint(
    "mrp",
    __name__,
    url_prefix="/api/v1/mrp"
)


# Generate a user-friendly MRP Run Reference.
def generate_run_number(run_date):
    date_part = run_date.strftime("%Y%m%d")
    prefix = f"MRP-{date_part}-"

    existing_numbers = db.session.query(
        MRPRun.run_number
    ).filter(
        MRPRun.run_number.like(f"{prefix}%")
    ).all()

    sequence_numbers = []

    for (number,) in existing_numbers:
        try:
            sequence_numbers.append(
                int(number.rsplit("-", 1)[1])
            )
        except (ValueError, IndexError):
            continue

    next_sequence = max(sequence_numbers, default=0) + 1

    return f"{prefix}{next_sequence:03d}"


# Create a new MRP run.
@mrp_bp.route("/runs", methods=["POST"])
def create_mrp_run():

    running_run = MRPRun.query.filter_by(
        status="running"
    ).first()

    if running_run:
        return jsonify({
            "error": "An MRP run is already running"
        }), 409

    data = request.get_json(silent=True) or {}

    mode = data.get("mode", "full")
    horizon_weeks = data.get("horizon_weeks", 12)

    if mode not in ("full", "net_change"):
        return jsonify({
            "error": "Invalid mode"
        }), 422

    if (
        isinstance(horizon_weeks, bool)
        or not isinstance(horizon_weeks, int)
        or horizon_weeks <= 0
    ):
        return jsonify({
            "error": "horizon_weeks must be a positive integer"
        }), 422

    started_at = datetime.now(timezone.utc)

    run = MRPRun(
        mode=mode,
        horizon_weeks=horizon_weeks,
        started_at=started_at,
        run_number=generate_run_number(started_at),
        status="running",
    )

    db.session.add(run)
    db.session.commit()

    try:
        run_mrp_calculation(run.run_id)
        db.session.refresh(run)

    except Exception:
        db.session.rollback()

        failed_run = db.session.get(
            MRPRun,
            run.run_id
        )

        if failed_run is not None:
            failed_run.status = "failed"
            failed_run.finished_at = datetime.now(timezone.utc)
            db.session.commit()

        return jsonify({
            "error": "MRP calculation failed",
            "run_id": run.run_id,
            "run_number": (
                failed_run.run_number
                if failed_run is not None
                else run.run_number
            ),
            "status": "failed",
        }), 500

    return jsonify({
        "run_id": run.run_id,
        "run_number": run.run_number,
        "mode": run.mode,
        "horizon_weeks": run.horizon_weeks,
        "status": run.status,
    }), 201


# Get planned orders for an MRP run.
@mrp_bp.route(
    "/runs/<string:run_id>/planned-orders",
    methods=["GET"]
)
def get_planned_orders(run_id):

    run = db.session.get(MRPRun, run_id)

    if run is None:
        return jsonify({
            "error": "MRP run not found"
        }), 404

    query = Requirement.query.filter_by(
        run_id=run_id
    )

    item_id = request.args.get("item_id")

    if item_id:
        query = query.filter_by(item_id=item_id)

    requirements = query.order_by(
        Requirement.week_start,
        Requirement.item_id
    ).all()

    return jsonify({
        "run_id": run_id,
        "run_number": run.run_number,
        "planned_orders": [
            {
                "item_id": r.item_id,
                "week_start": r.week_start.isoformat(),
                "gross": float(r.gross),
                "scheduled_receipts": float(r.scheduled_receipts),
                "projected_on_hand": float(r.projected_on_hand),
                "net": float(r.net),
                "planned_receipt": float(r.planned_receipt),
                "release_week": (
                    r.release_week.isoformat()
                    if r.release_week else None
                ),
            }
            for r in requirements
        ],
    }), 200


# Get exceptions for an MRP run.
@mrp_bp.route(
    "/runs/<string:run_id>/exceptions",
    methods=["GET"]
)
def get_run_exceptions(run_id):

    run = db.session.get(MRPRun, run_id)

    if run is None:
        return jsonify({
            "error": "MRP run not found"
        }), 404

    exceptions = MRPException.query.filter_by(
        run_id=run_id
    ).order_by(
        MRPException.week_start
    ).all()

    return jsonify({
        "run_id": run_id,
        "run_number": run.run_number,
        "exceptions": [
            {
                "exception_id": str(e.exception_id),
                "item_id": e.item_id,
                "week_start": (
                    e.week_start.isoformat()
                    if e.week_start else None
                ),
                "type": e.exception_type,
                "quantity": float(e.quantity),
                "earliest_parent": e.earliest_parent,
                "message": e.message,
            }
            for e in exceptions
        ],
    }), 200


# Compare two MRP runs.
@mrp_bp.route(
    "/runs/<string:run_id>/diff",
    methods=["GET"]
)
def get_run_diff(run_id):

    current_run = db.session.get(MRPRun, run_id)

    if current_run is None:
        return jsonify({
            "error": "MRP run not found"
        }), 404

    against_run_id = request.args.get("against")

    if not against_run_id:
        return jsonify({
            "error": "against query parameter is required"
        }), 400

    against_run = db.session.get(
        MRPRun,
        against_run_id
    )

    if against_run is None:
        return jsonify({
            "error": "Comparison MRP run not found"
        }), 404

    current_requirements = Requirement.query.filter_by(
        run_id=run_id
    ).all()

    previous_requirements = Requirement.query.filter_by(
        run_id=against_run_id
    ).all()

    current_data = {
        (r.item_id, r.week_start): r
        for r in current_requirements
    }

    previous_data = {
        (r.item_id, r.week_start): r
        for r in previous_requirements
    }

    added = []
    removed = []
    changed = []

    for key, current in current_data.items():

        previous = previous_data.get(key)

        current_values = {
            "gross": float(current.gross),
            "net": float(current.net),
            "planned_receipt": float(current.planned_receipt),
            "release_week": (
                current.release_week.isoformat()
                if current.release_week else None
            ),
        }

        if previous is None:
            added.append({
                "item_id": current.item_id,
                "week_start": current.week_start.isoformat(),
                **current_values,
            })
            continue

        previous_values = {
            "gross": float(previous.gross),
            "net": float(previous.net),
            "planned_receipt": float(previous.planned_receipt),
            "release_week": (
                previous.release_week.isoformat()
                if previous.release_week else None
            ),
        }

        if current_values != previous_values:
            changed.append({
                "item_id": current.item_id,
                "week_start": current.week_start.isoformat(),
                "previous": previous_values,
                "current": current_values,
            })

    for key, previous in previous_data.items():

        if key not in current_data:
            removed.append({
                "item_id": previous.item_id,
                "week_start": previous.week_start.isoformat(),
                "gross": float(previous.gross),
                "net": float(previous.net),
                "planned_receipt": float(previous.planned_receipt),
                "release_week": (
                    previous.release_week.isoformat()
                    if previous.release_week else None
                ),
            })

    return jsonify({
        "run_id": run_id,
        "against": against_run_id,
        "added": added,
        "removed": removed,
        "changed": changed,
    }), 200
