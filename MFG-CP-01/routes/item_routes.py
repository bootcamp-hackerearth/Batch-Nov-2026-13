
from flask import Blueprint, jsonify, request

from extensions import db
from models.item import Item

item_bp = Blueprint("items", __name__)


ALLOWED_LOT_SIZE_RULES = {
    "LFL",
    "FOQ",
    "POQ"
}

MIN_LEAD_TIME = 0
MAX_LEAD_TIME = 365


@item_bp.route(
    "/api/v1/items/<int:item_id>",
    methods=["PUT"]
)
def upsert_item(item_id):

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Request body must be valid JSON"
        }), 400

    required_fields = [
        "item_code",
        "item_name",
        "item_type",
        "lot_size_rule",
        "lead_time"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"{field} is required"
            }), 400

    # Validate lot size rule
    lot_size_rule = data["lot_size_rule"]

    if lot_size_rule not in ALLOWED_LOT_SIZE_RULES:
        return jsonify({
            "error": "Invalid lot_size_rule",
            "allowed_values": sorted(
                ALLOWED_LOT_SIZE_RULES
            )
        }), 422

    # Validate lead time
    lead_time = data["lead_time"]

    if (
        isinstance(lead_time, bool)
        or not isinstance(lead_time, int)
        or not MIN_LEAD_TIME <= lead_time <= MAX_LEAD_TIME
    ):
        return jsonify({
            "error": "lead_time out of range",
            "minimum": MIN_LEAD_TIME,
            "maximum": MAX_LEAD_TIME
        }), 422

    # Find existing item
    item = db.session.get(Item, item_id)

    is_new = item is None

    if is_new:
        item = Item(id=item_id)

    item.item_code = data["item_code"]
    item.item_name = data["item_name"]
    item.item_type = data["item_type"]
    item.lot_size_rule = lot_size_rule
    item.lead_time = lead_time

    try:
        db.session.add(item)
        db.session.commit()

        return jsonify({
            "message": (
                "Item created successfully"
                if is_new
                else "Item updated successfully"
            ),
            "data": {
                "id": item.id,
                "item_code": item.item_code,
                "item_name": item.item_name,
                "item_type": item.item_type,
                "lot_size_rule": item.lot_size_rule,
                "lead_time": item.lead_time
            }
        }), 201 if is_new else 200

    except Exception:
        db.session.rollback()

        return jsonify({
            "error": "Unable to save item"
        }), 500
