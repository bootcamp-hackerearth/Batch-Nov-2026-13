
from flask import Blueprint, jsonify, request

from extensions import db
from models.bom_line import BOMLine

bom_bp = Blueprint("bom", __name__)


def creates_cycle(parent_item, component_item, new_lines):
    """
    Check whether adding the proposed BOM
    component creates a cycle.
    """

    graph = {}

    # Read existing BOM relationships
    existing_lines = BOMLine.query.all()

    for line in existing_lines:
        if line.parent_item_id == parent_item:
            continue

        graph.setdefault(
            line.parent_item_id, []
        ).append(line.component_item_id)

    # Add proposed replacement relationships
    for line in new_lines:
        graph.setdefault(
            parent_item, []
        ).append(line["component_item_id"])

    # Check whether parent is reachable
    # from any proposed component
    def has_path(current, target, visited):
        if current == target:
            return True

        if current in visited:
            return False

        visited.add(current)

        for child in graph.get(current, []):
            if has_path(child, target, visited):
                return True

        return False

    return has_path(
        component_item,
        parent_item,
        set()
    )


@bom_bp.route(
    "/api/v1/bom/<int:parent_item>/lines",
    methods=["PUT"]
)
def replace_bom_lines(parent_item):

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid JSON request"
        }), 400

    lines = data.get("lines")

    if not isinstance(lines, list):
        return jsonify({
            "error": "lines must be a list"
        }), 400

    # Validate all proposed lines
    for line in lines:

        if not isinstance(line, dict):
            return jsonify({
                "error": "Each BOM line must be an object"
            }), 400

        component_id = line.get("component_item_id")
        quantity = line.get("quantity_per")
        scrap = line.get("scrap_pct")

        if (
            isinstance(component_id, bool)
            or not isinstance(component_id, int)
            or component_id <= 0
        ):
            return jsonify({
                "error": "Invalid component_item_id"
            }), 400

        if (
            isinstance(quantity, bool)
            or not isinstance(quantity, (int, float))
            or quantity <= 0
        ):
            return jsonify({
                "error": "quantity_per must be positive"
            }), 400

        if (
            isinstance(scrap, bool)
            or not isinstance(scrap, (int, float))
            or not 0 <= scrap <= 100
        ):
            return jsonify({
                "error": "scrap_pct out of range"
            }), 422

        if component_id == parent_item:
            return jsonify({
                "error": "Cycle detected in BOM"
            }), 422

    # Detect cycles before deleting existing lines
    for line in lines:
        if creates_cycle(
            parent_item,
            line["component_item_id"],
            lines
        ):
            return jsonify({
                "error": "Cycle detected in BOM"
            }), 422

    try:
        # Replace existing BOM lines
        BOMLine.query.filter_by(
            parent_item_id=parent_item
        ).delete()

        for line in lines:
            bom_line = BOMLine(
                parent_item_id=parent_item,
                component_item_id=line["component_item_id"],
                quantity_per=line["quantity_per"],
                scrap_pct=line["scrap_pct"]
            )

            db.session.add(bom_line)

        db.session.commit()

        return jsonify({
            "message": "BOM lines replaced successfully",
            "parent_item": parent_item,
            "line_count": len(lines)
        }), 200

    except Exception:
        db.session.rollback()

        return jsonify({
            "error": "Unable to replace BOM lines"
        }), 500
