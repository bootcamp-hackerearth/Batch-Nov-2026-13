
import csv
import io
from datetime import date
from decimal import Decimal, InvalidOperation

from flask import Blueprint, request, jsonify

from app import db
from app.models import Item, MPSLine


mps_bp = Blueprint("mps", __name__)

REQUIRED_COLUMNS = {
    "item_id",
    "week_start",
    "quantity",
    "source"
}


@mps_bp.route("/api/v1/mps/import", methods=["POST"])
def import_mps():

    uploaded_file = request.files.get("file")

    if uploaded_file is None:
        return jsonify({"error": "CSV file is required"}), 400

    try:
        content = uploaded_file.read().decode("utf-8-sig")
        reader = csv.DictReader(io.StringIO(content))

        headers = set(reader.fieldnames or [])

        if not REQUIRED_COLUMNS.issubset(headers):
            return jsonify({
                "error": "Bad CSV header",
                "required_columns": sorted(REQUIRED_COLUMNS)
            }), 400

        rows_loaded = 0
        rows_rejected = 0

        for row in reader:
            try:
                item_id = row["item_id"].strip()
                week_start = date.fromisoformat(row["week_start"].strip())
                quantity = Decimal(row["quantity"].strip())
                source = row["source"].strip()

                if not item_id or not source:
                    raise ValueError("Missing required value")

                if not quantity.is_finite() or quantity < 0:
                    raise ValueError("Invalid quantity")

                if db.session.get(Item, item_id) is None:
                    raise ValueError("Unknown item")

                mps_line = MPSLine(
                    item_id=item_id,
                    week_start=week_start,
                    quantity=quantity,
                    source=source
                )

                db.session.add(mps_line)
                db.session.flush()

                rows_loaded += 1

            except (ValueError, TypeError, InvalidOperation, KeyError):
                rows_rejected += 1

        db.session.commit()

        return jsonify({
            "rows_loaded": rows_loaded,
            "rows_rejected": rows_rejected
        }), 200

    except UnicodeDecodeError:
        db.session.rollback()
        return jsonify({"error": "CSV file must use UTF-8 encoding"}), 400

    except Exception:
        db.session.rollback()
        raise
