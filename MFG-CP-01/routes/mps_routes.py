
from datetime import datetime

from flask import Blueprint, jsonify, request

from extensions import db
from models.mrp_run import MRPRun
from models.planned_order import PlannedOrder

mrp_bp = Blueprint("mrp", __name__)


# POST: Start a new MRP run
@mrp_bp.route(
    "/api/v1/mrp/runs",
    methods=["POST"]
)
def start_mrp_run():

    running_run = MRPRun.query.filter_by(
        status="RUNNING"
    ).first()

    if running_run:
        return jsonify({
            "error": "An MRP run is already running",
            "running_run_id": running_run.id
        }), 409

    try:
        new_run = MRPRun(
            status="RUNNING",
            started_at=datetime.utcnow()
        )

        db.session.add(new_run)
        db.session.commit()

        return jsonify({
            "message": "MRP run started successfully",
            "run_id": new_run.id,
            "status": new_run.status
        }), 201

    except Exception:
        db.session.rollback()

        return jsonify({
            "error": "Unable to start MRP run"
        }), 500


# GET: Retrieve planned orders
@mrp_bp.route(
    "/api/v1/mrp/runs/<int:run_id>/planned-orders",
    methods=["GET"]
)
def get_planned_orders(run_id):

    # Check whether run exists
    run = db.session.get(MRPRun, run_id)

    if run is None:
        return jsonify({
            "error": "MRP run not found"
        }), 404

    query = PlannedOrder.query.filter_by(
        run_id=run_id
    )

    # Optional item_id filter
    item_id = request.args.get("item_id")

    if item_id is not None:
        try:
            item_id = int(item_id)

            if item_id <= 0:
                raise ValueError

        except ValueError:
            return jsonify({
                "error": "Invalid item_id"
            }), 400

        query = query.filter_by(
            item_id=item_id
        )

    orders = query.order_by(
        PlannedOrder.id
    ).all()

    result = []

    for order in orders:
        result.append({
            "id": order.id,
            "run_id": order.run_id,
            "item_id": order.item_id,
            "planned_quantity": float(
                order.planned_quantity
            ),
            "order_date": order.order_date.isoformat(),
            "due_date": order.due_date.isoformat(),
            "order_type": order.order_type
        })

    return jsonify({
        "run_id": run_id,
        "total_orders": len(result),
        "planned_orders": result
    }), 200
