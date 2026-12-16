
from flask import Blueprint, jsonify, request

from extensions import db
from models.item import Item


item_bp = Blueprint("items", __name__)


@item_bp.route("/api/v1/items/<string:item_id>", methods=["PUT"])
def create_or_update_item(item_id):

    # Receiving JSON request data

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Invalid JSON request"
        }), 400

    # Validating item details

    lot_size_rule = data.get("lot_size_rule")

    if lot_size_rule not in ["L4L", "FOQ", "POQ"]:
        return jsonify({
            "error": "lot_size_rule invalid"
        }), 422

    lead_time = data.get(
        "lead_time",
        data.get("lead_time_days")
    )

    if (
        isinstance(lead_time, bool)
        or not isinstance(lead_time, int)
        or lead_time < 0
        or lead_time > 365
    ):
        return jsonify({
            "error": "lead_time out of range"
        }), 422

    # Checking whether item already exists

    item = db.session.get(Item, item_id)

    if item is None:
        item = Item(item_id=item_id)
        db.session.add(item)

    # Updating item details

    item.description = data.get("description")
    item.make_or_buy = data.get("make_or_buy")
    item.lot_size_rule = lot_size_rule
    item.foq_qty = data.get("foq_qty")
    item.poq_periods = data.get("poq_periods")
    item.lead_time_days = lead_time
    item.safety_stock = data.get("safety_stock")
    item.moq = data.get("moq")
    item.unit_cost = data.get("unit_cost")

    # Saving item details to database

    db.session.commit()

    # Returning item response

    return jsonify({
        "item": {
            "item_id": item.item_id,
            "description": item.description,
            "make_or_buy": item.make_or_buy,
            "lot_size_rule": item.lot_size_rule,
            "foq_qty": (
                float(item.foq_qty)
                if item.foq_qty is not None else None
            ),
            "poq_periods": item.poq_periods,
            "lead_time_days": item.lead_time_days,
            "safety_stock": (
                float(item.safety_stock)
                if item.safety_stock is not None else None
            ),
            "moq": (
                float(item.moq)
                if item.moq is not None else None
            ),
            "unit_cost": (
                float(item.unit_cost)
                if item.unit_cost is not None else None
            ),
            "low_level_code": item.low_level_code
        }
    }), 200
