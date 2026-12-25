from flask import Blueprint, request, jsonify
from sqlalchemy import or_

from app import db
from app.models import Item

items_bp = Blueprint("items", __name__)


# GET: Fetch and search items
@items_bp.route("/api/v1/items", methods=["GET"])
def get_items():

    search = request.args.get("search", "").strip()

    query = Item.query

    # Search by Item ID, Description, Make/Buy or Lot Size Rule
    if search:

        search_pattern = f"%{search}%"

        query = query.filter(
            or_(
                Item.item_id.ilike(search_pattern),
                Item.description.ilike(search_pattern),
                Item.make_or_buy.ilike(search_pattern),
                Item.lot_size_rule.ilike(search_pattern)
            )
        )

    items = query.order_by(Item.item_id.asc()).all()

    results = []

    for item in items:

        results.append({
            "item_id": item.item_id,
            "description": item.description,
            "make_or_buy": item.make_or_buy,
            "lot_size_rule": item.lot_size_rule,
            "lead_time_days": item.lead_time_days,
            "unit_cost": (
                float(item.unit_cost)
                if item.unit_cost is not None
                else None
            )
        })

    return jsonify({
        "total": len(results),
        "items": results
    }), 200


# PUT: Create or update an item
@items_bp.route("/api/v1/items/<string:item_id>", methods=["PUT"])
def update_item(item_id):

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Request body must contain JSON data"
        }), 400

    # Validate lot_size_rule
    valid_lot_size_rules = ["L4L", "FOQ", "POQ"]

    lot_size_rule = data.get("lot_size_rule")

    if lot_size_rule not in valid_lot_size_rules:
        return jsonify({
            "error": "lot_size_rule must be L4L, FOQ, or POQ"
        }), 422

    # Validate lead_time_days
    lead_time_days = data.get("lead_time_days")

    if (
        not isinstance(lead_time_days, int)
        or isinstance(lead_time_days, bool)
        or not 0 <= lead_time_days <= 365
    ):
        return jsonify({
            "error": "lead_time_days must be between 0 and 365"
        }), 422

    # Check whether the item already exists
    item = db.session.get(Item, item_id)

    if item is None:
        item = Item(item_id=item_id)

    # Update item fields
    allowed_fields = [
        "description",
        "make_or_buy",
        "lot_size_rule",
        "foq_qty",
        "poq_periods",
        "lead_time_days",
        "safety_stock",
        "moq",
        "unit_cost",
        "low_level_code"
    ]

    for field in allowed_fields:
        if field in data:
            setattr(item, field, data[field])

    db.session.add(item)
    db.session.commit()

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