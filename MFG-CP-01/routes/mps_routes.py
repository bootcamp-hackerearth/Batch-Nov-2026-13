
import csv
import io
from datetime import datetime

from flask import Blueprint, jsonify, request

from extensions import db
from models.mps_line import MPSLine
from models.item import Item

mps_bp = Blueprint("mps", __name__)


EXPECTED_HEADERS = [
    "item_id",
    "schedule_date",
    "planned_quantity"
]


@mps_bp.route(
    "/api/v1/mps/import",
    methods=["POST"]
)
def import_mps():

    uploaded_file = request.files.get("file")

    if uploaded_file is None:
        return jsonify({
            "error": "CSV file is required"
        }), 400

    try:
        content = uploaded_file.read().decode("utf-8-sig")

        reader = csv.DictReader(
            io.StringIO(content)
        )

        # Validate CSV header
        if reader.fieldnames != EXPECTED_HEADERS:
            return jsonify({
                "error": "Bad CSV header",
                "expected_headers": EXPECTED_HEADERS
            }), 400

        records = []

        for row_number, row in enumerate(reader, start=2):

            try:
                item_id = int(row["item_id"])
                planned_quantity = int(
                    row["planned_quantity"]
                )

                schedule_date = datetime.strptime(
                    row["schedule_date"],
                    "%Y-%m-%d"
                ).date()

            except (ValueError, TypeError):
                return jsonify({
                    "error": "Invalid CSV data",
                    "row": row_number
                }), 400

            if planned_quantity <= 0:
                return jsonify({
                    "error": "planned_quantity must be positive",
                    "row": row_number
                }), 400

            item = db.session.get(Item, item_id)

            if item is None:
                return jsonify({
                    "error": "Unknown item",
                    "item_id": item_id
                }), 400

            records.append(
                MPSLine(
                    item_id=item_id,
                    schedule_date=schedule_date,
                    planned_quantity=planned_quantity,
                    status="PLANNED"
                )
            )

        db.session.add_all(records)
        db.session.commit()

        return jsonify({
            "message": "MPS CSV imported successfully",
            "imported_records": len(records)
        }), 201

    except UnicodeDecodeError:
        return jsonify({
            "error": "CSV must use UTF-8 encoding"
        }), 400

    except Exception:
        db.session.rollback()

        return jsonify({
            "error": "Unable to import MPS CSV"
        }), 500
