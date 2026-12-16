
from datetime import datetime, timezone
from uuid import uuid4

from flask import Blueprint, jsonify, request
from sqlalchemy import insert, select

from extensions import db
from models.mrp_run import mrp_run
from models.requirement import requirement
from models.exception import exception
from services.mrp_engine import run_mrp


mrp_bp = Blueprint("mrp", __name__)


@mrp_bp.route("/api/v1/mrp/runs", methods=["POST"])
def start_mrp_run():

    data = request.get_json(silent=True) or {}

    mode = data.get("mode")
    horizon_weeks = data.get("horizon_weeks", 26)

    if mode not in ["full", "net_change"]:
        return jsonify({"error": "Invalid mode"}), 422

    if (
        isinstance(horizon_weeks, bool)
        or not isinstance(horizon_weeks, int)
        or horizon_weeks <= 0
    ):
        return jsonify({"error": "Invalid horizon_weeks"}), 422

    running_run = db.session.execute(
        select(mrp_run.c.run_id).where(
            mrp_run.c.status == "running"
        )
    ).first()

    if running_run:
        return jsonify({
            "error": "An MRP run is already running"
        }), 409

    run_id = str(uuid4())

    try:
        db.session.execute(
            insert(mrp_run).values(
                run_id=run_id,
                mode=mode,
                horizon_weeks=horizon_weeks,
                started_at=datetime.now(timezone.utc),
                finished_at=None,
                status="running"
            )
        )

        db.session.commit()

    except Exception:
        db.session.rollback()
        return jsonify({"error": "Unable to create MRP run"}), 500

    try:
        result = run_mrp(run_id)
        return jsonify(result), 200

    except Exception:
        return jsonify({
            "error": "MRP run failed",
            "run_id": run_id,
            "status": "failed"
        }), 500


@mrp_bp.route(
    "/api/v1/mrp/runs/<string:run_id>/planned-orders",
    methods=["GET"]
)
def get_planned_orders(run_id):

    run = db.session.execute(
        select(mrp_run.c.run_id).where(
            mrp_run.c.run_id == run_id
        )
    ).first()

    if run is None:
        return jsonify({"error": "MRP run not found"}), 404

    query = select(
        requirement.c.item_id,
        requirement.c.release_week,
        requirement.c.planned_receipt
    ).where(
        requirement.c.run_id == run_id,
        requirement.c.planned_receipt > 0,
        requirement.c.release_week.isnot(None)
    )

    item_id = request.args.get("item_id")

    if item_id:
        query = query.where(
            requirement.c.item_id == item_id
        )

    results = db.session.execute(
        query
    ).mappings().all()

    planned_orders = []

    for row in results:
        planned_orders.append({
            "item_id": row["item_id"],
            "release_week": row["release_week"].isoformat(),
            "quantity": float(row["planned_receipt"])
        })

    return jsonify(planned_orders), 200


@mrp_bp.route(
    "/api/v1/mrp/runs/<string:run_id>/exceptions",
    methods=["GET"]
)
def get_mrp_exceptions(run_id):

    run = db.session.execute(
        select(mrp_run.c.run_id).where(
            mrp_run.c.run_id == run_id
        )
    ).first()

    if run is None:
        return jsonify({"error": "MRP run not found"}), 404

    results = db.session.execute(
        select(
            exception.c.exception_id,
            exception.c.item_id,
            exception.c.week_start,
            exception.c.type,
            exception.c.quantity,
            exception.c.earliest_parent,
            exception.c.message
        ).where(
            exception.c.run_id == run_id
        ).order_by(
            exception.c.week_start
        )
    ).mappings().all()

    exceptions_list = []

    for row in results:
        exceptions_list.append({
            "exception_id": row["exception_id"],
            "item_id": row["item_id"],
            "week_start": (
                row["week_start"].isoformat()
                if row["week_start"] else None
            ),
            "type": row["type"],
            "quantity": (
                float(row["quantity"])
                if row["quantity"] is not None else None
            ),
            "earliest_parent": row["earliest_parent"],
            "message": row["message"]
        })

    return jsonify(exceptions_list), 200


@mrp_bp.route(
    "/api/v1/mrp/runs/<string:run_id>/diff",
    methods=["GET"]
)
def get_mrp_diff(run_id):

    against_run_id = request.args.get("against")

    if not against_run_id:
        return jsonify({
            "error": "against run_id is required"
        }), 422

    run_ids = [run_id, against_run_id]

    existing_runs = db.session.execute(
        select(mrp_run.c.run_id).where(
            mrp_run.c.run_id.in_(run_ids)
        )
    ).scalars().all()

    if len(set(existing_runs)) != 2:
        return jsonify({
            "error": "One or both MRP runs not found"
        }), 404

    first_results = db.session.execute(
        select(
            requirement.c.item_id,
            requirement.c.week_start,
            requirement.c.gross,
            requirement.c.scheduled_receipts,
            requirement.c.projected_on_hand,
            requirement.c.net,
            requirement.c.planned_receipt,
            requirement.c.release_week
        ).where(
            requirement.c.run_id == run_id
        )
    ).mappings().all()

    second_results = db.session.execute(
        select(
            requirement.c.item_id,
            requirement.c.week_start,
            requirement.c.gross,
            requirement.c.scheduled_receipts,
            requirement.c.projected_on_hand,
            requirement.c.net,
            requirement.c.planned_receipt,
            requirement.c.release_week
        ).where(
            requirement.c.run_id == against_run_id
        )
    ).mappings().all()

    def format_requirement(row):

        return {
            "item_id": row["item_id"],
            "week_start": row["week_start"].isoformat(),
            "gross": float(row["gross"] or 0),
            "scheduled_receipts": float(
                row["scheduled_receipts"] or 0
            ),
            "projected_on_hand": float(
                row["projected_on_hand"] or 0
            ),
            "net": float(row["net"] or 0),
            "planned_receipt": float(
                row["planned_receipt"] or 0
            ),
            "release_week": (
                row["release_week"].isoformat()
                if row["release_week"] else None
            )
        }

    first_data = {
        (row["item_id"], row["week_start"]): row
        for row in first_results
    }

    second_data = {
        (row["item_id"], row["week_start"]): row
        for row in second_results
    }

    added = []
    removed = []
    changed = []

    for key, row in second_data.items():

        if key not in first_data:
            added.append(format_requirement(row))

    for key, row in first_data.items():

        if key not in second_data:
            removed.append(format_requirement(row))

    for key in first_data.keys() & second_data.keys():

        old_row = format_requirement(first_data[key])
        new_row = format_requirement(second_data[key])

        if old_row != new_row:

            changed.append({
                "item_id": key[0],
                "week_start": key[1].isoformat(),
                "before": old_row,
                "after": new_row
            })

    return jsonify({
        "added": added,
        "removed": removed,
        "changed": changed
    }), 200
