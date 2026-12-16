
from collections import deque
from datetime import date

from flask import Blueprint, jsonify, request
from sqlalchemy import delete, insert, select

from extensions import db
from models.item import Item
from models.bom_line import bom_line


bom_bp = Blueprint("bom", __name__)


@bom_bp.route(
    "/api/v1/bom/<string:parent_item>/lines",
    methods=["PUT"]
)
def replace_bom_lines(parent_item):

    # Receiving BOM request data

    data = request.get_json()

    if not isinstance(data, list):
        return jsonify({
            "error": "Invalid BOM lines"
        }), 400

    # Checking whether parent item exists

    parent = db.session.get(Item, parent_item)

    if parent is None:
        return jsonify({
            "error": "Parent item not found"
        }), 404

    # Fetching all existing item IDs

    item_ids = {
        item.item_id for item in Item.query.all()
    }

    new_lines = []

    # Validating BOM line details

    for line in data:

        if not isinstance(line, dict):
            return jsonify({
                "error": "Invalid BOM line"
            }), 400

        child_item = line.get("child_item")

        if child_item not in item_ids:
            return jsonify({
                "error": "Child item not found"
            }), 422

        try:
            qty_per = float(line.get("qty_per"))
            scrap_pct = float(line.get("scrap_pct", 0))

        except (TypeError, ValueError):
            return jsonify({
                "error": "Invalid quantity or scrap percentage"
            }), 422

        if qty_per <= 0:
            return jsonify({
                "error": "qty_per must be greater than zero"
            }), 422

        if not 0 <= scrap_pct <= 25:
            return jsonify({
                "error": "scrap_pct out of range"
            }), 422

        try:
            effective_from = date.fromisoformat(line.get("effective_from", ""))
            effective_to_raw = line.get("effective_to")
            effective_to = (
                date.fromisoformat(effective_to_raw)
                if effective_to_raw else None
            )
            if effective_to and effective_to < effective_from:
                raise ValueError
        except (TypeError, ValueError):
            return jsonify({
                "error": "effective_from/effective_to must be valid ISO dates"
            }), 422

        new_lines.append({
            "parent_item": parent_item,
            "child_item": child_item,
            "qty_per": qty_per,
            "scrap_pct": scrap_pct,
            "operation_seq": line.get("operation_seq"),
            "effective_from": effective_from,
            "effective_to": effective_to
        })

    # Building BOM dependency graph

    adjacency = {
        item_id: [] for item_id in item_ids
    }

    existing_lines = db.session.execute(
        select(
            bom_line.c.parent_item,
            bom_line.c.child_item
        )
    ).all()

    # Keeping BOM lines of other parent items

    for existing in existing_lines:

        if existing.parent_item != parent_item:
            adjacency[existing.parent_item].append(
                existing.child_item
            )

    # Adding replacement BOM lines

    for line in new_lines:
        adjacency[parent_item].append(
            line["child_item"]
        )

    # Calculating incoming dependency counts

    incoming = {
        item_id: 0 for item_id in item_ids
    }

    for children in adjacency.values():

        for child in children:
            incoming[child] += 1

    # Initializing low-level codes

    levels = {
        item_id: 0 for item_id in item_ids
    }

    # Finding top-level items

    queue = deque(
        item_id
        for item_id in item_ids
        if incoming[item_id] == 0
    )

    processed = 0

    # Calculating longest path using topological traversal

    while queue:

        current = queue.popleft()
        processed += 1

        for child in adjacency[current]:

            levels[child] = max(
                levels[child],
                levels[current] + 1
            )

            incoming[child] -= 1

            if incoming[child] == 0:
                queue.append(child)

    # Detecting cycles in BOM

    if processed != len(item_ids):
        return jsonify({
            "error": "cycle detected in BOM"
        }), 422

    # Replacing BOM lines and updating low-level codes

    try:

        db.session.execute(
            delete(bom_line).where(
                bom_line.c.parent_item == parent_item
            )
        )

        if new_lines:
            db.session.execute(
                insert(bom_line),
                new_lines
            )

        # Updating low-level codes for all items

        items = Item.query.all()

        for item in items:
            item.low_level_code = levels[item.item_id]

        db.session.commit()

    except Exception:

        db.session.rollback()
        raise

    return jsonify({
        "low_level_codes_recomputed": True
    }), 200
