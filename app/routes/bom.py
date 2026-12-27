
from datetime import date
from decimal import Decimal, InvalidOperation

from flask import Blueprint, request, jsonify

from app import db
from app.models import Item, BOMLine


bom_bp = Blueprint("bom", __name__)


def detect_cycle(graph):
    """Return True if the parent-child graph contains a cycle."""
    visiting = set()
    visited = set()

    def visit(node):
        if node in visiting:
            return True

        if node in visited:
            return False

        visiting.add(node)

        for child in graph.get(node, []):
            if visit(child):
                return True

        visiting.remove(node)
        visited.add(node)
        return False

    return any(visit(node) for node in list(graph))


def recompute_low_level_codes(items, graph):
    """Calculate each item's maximum depth in the BOM graph."""
    memo = {}

    def depth(node):
        if node in memo:
            return memo[node]

        children = graph.get(node, [])
        if not children:
            memo[node] = 0
        else:
            memo[node] = 1 + max(depth(child) for child in children)

        return memo[node]

    for item in items:
        item.low_level_code = depth(item.item_id)

    return len(items)


@bom_bp.route(
    "/api/v1/bom/<string:parent_item>/lines",
    methods=["PUT"]
)
def replace_bom_lines(parent_item):

    data = request.get_json(silent=True)

    if not isinstance(data, list):
        return jsonify({"error": "Request body must be a JSON array"}), 400

    parent = db.session.get(Item, parent_item)

    if parent is None:
        return jsonify({"error": "Parent item not found"}), 404

    proposed_lines = []

    # Validate all proposed BOM lines before changing the database.
    for index, line in enumerate(data):

        if not isinstance(line, dict):
            return jsonify({"error": f"Invalid BOM line at index {index}"}), 400

        child_item = line.get("child_item")

        if not isinstance(child_item, str) or not child_item.strip():
            return jsonify({"error": "child_item is required"}), 400

        child_item = child_item.strip()

        if child_item == parent_item:
            return jsonify({"error": "Cycle detected in BOM"}), 422

        if db.session.get(Item, child_item) is None:
            return jsonify({"error": f"Child item {child_item} not found"}), 422

        try:
            qty_per = Decimal(str(line.get("qty_per")))
            scrap_pct = Decimal(str(line.get("scrap_pct", 0)))
        except (InvalidOperation, TypeError, ValueError):
            return jsonify({"error": "Invalid qty_per or scrap_pct"}), 422

        if not qty_per.is_finite() or qty_per <= 0:
            return jsonify({"error": "qty_per must be greater than 0"}), 422

        if not scrap_pct.is_finite() or not Decimal("0") <= scrap_pct <= Decimal("25"):
            return jsonify({"error": "scrap_pct out of range"}), 422

        try:
            effective_from = date.fromisoformat(line["effective_from"])
            effective_to = (
                date.fromisoformat(line["effective_to"])
                if line.get("effective_to")
                else None
            )
        except (KeyError, TypeError, ValueError):
            return jsonify({"error": "Dates must use YYYY-MM-DD format"}), 400

        if effective_to and effective_to < effective_from:
            return jsonify({"error": "effective_to cannot be before effective_from"}), 400

        proposed_lines.append({
            "parent_item": parent_item,
            "child_item": child_item,
            "qty_per": qty_per,
            "scrap_pct": scrap_pct,
            "operation_seq": line.get("operation_seq"),
            "effective_from": effective_from,
            "effective_to": effective_to,
        })

    # Build graph using existing lines, excluding the parent's old lines.
    graph = {}

    existing_lines = BOMLine.query.filter(
        BOMLine.parent_item != parent_item
    ).all()

    for existing in existing_lines:
        graph.setdefault(existing.parent_item, []).append(existing.child_item)

    for line in proposed_lines:
        graph.setdefault(parent_item, []).append(line["child_item"])

    # Check for cycles before replacing anything.
    if detect_cycle(graph):
        return jsonify({"error": "Cycle detected in BOM"}), 422

    try:
        BOMLine.query.filter_by(parent_item=parent_item).delete(
            synchronize_session=False
        )

        for line in proposed_lines:
            db.session.add(BOMLine(**line))

        items = Item.query.all()
        count = recompute_low_level_codes(items, graph)

        db.session.commit()

    except Exception:
        db.session.rollback()
        raise

    return jsonify({
        "low_level_codes_recomputed": count
    }), 200
