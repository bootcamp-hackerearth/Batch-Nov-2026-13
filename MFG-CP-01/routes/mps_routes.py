
import csv
import io

from datetime import date

from flask import Blueprint, jsonify, request
from sqlalchemy import insert

from extensions import db
from models.item import Item
from models.mps_line import mps_line


mps_bp = Blueprint("mps", __name__)


@mps_bp.route("/api/v1/mps/import", methods=["POST"])
def import_mps():

    file = request.files.get("file")

    if file is None:
        return jsonify({
            "error": "CSV file is required"
        }), 400

    try:

        content = file.stream.read().decode("utf-8-sig")
        reader = csv.DictReader(io.StringIO(content))

        required_columns = [
            "item_id",
            "week_start",
            "quantity"
        ]

        if reader.fieldnames != required_columns:
            return jsonify({
                "error": "bad header"
            }), 400

        rows_loaded = 0
        rows_rejected = 0
        new_rows = []

        for row in reader:

            try:

                item_id = row["item_id"].strip()

                week_start = date.fromisoformat(
                    row["week_start"].strip()
                )

                quantity = float(row["quantity"])

                if not item_id or quantity < 0:
                    raise ValueError

                if week_start.weekday() != 0:
                    raise ValueError

                if db.session.get(Item, item_id) is None:
                    raise ValueError

                new_rows.append({
                    "item_id": item_id,
                    "week_start": week_start,
                    "quantity": quantity,
                    "source": "forecast"
                })

                rows_loaded += 1

            except (ValueError, TypeError, KeyError):
                rows_rejected += 1

        if new_rows:

            db.session.execute(
                insert(mps_line),
                new_rows
            )

            db.session.commit()

        return jsonify({
            "rows_loaded": rows_loaded,
            "rows_rejected": rows_rejected
        }), 200

    except Exception:

        db.session.rollback()

        return jsonify({
            "error": "Invalid CSV file"
        }), 400
