
import os

from flask import Flask, jsonify, request
from sqlalchemy import URL
from extensions import db
from models.item import Item


def create_app():
    app = Flask(__name__)

    database_url = URL.create(
        drivername="mysql+pymysql",
        username="root",
        password=os.environ.get("DB_PASSWORD"),
        host="localhost",
        port=3306,
        database="mfg_cp_01"
    )

    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    @app.route("/api/v1/items/<string:item_id>", methods=["PUT"])
    def create_or_update_item(item_id):
        data = request.get_json()

        if not data:
            return jsonify({"error": "Invalid JSON request"}), 400

        lot_size_rule = data.get("lot_size_rule")

        if lot_size_rule not in ["L4L", "FOQ", "POQ"]:
            return jsonify({
                "error": "lot_size_rule invalid"
            }), 422

        lead_time = data.get("lead_time", data.get("lead_time_days"))

        if (
            isinstance(lead_time, bool)
            or not isinstance(lead_time, int)
            or lead_time < 0
            or lead_time > 365
        ):
            return jsonify({
                "error": "lead_time out of range"
            }), 422

        item = db.session.get(Item, item_id)

        if item is None:
            item = Item(item_id=item_id)
            db.session.add(item)

        item.description = data.get("description")
        item.make_or_buy = data.get("make_or_buy")
        item.lot_size_rule = lot_size_rule
        item.foq_qty = data.get("foq_qty")
        item.poq_periods = data.get("poq_periods")
        item.lead_time_days = lead_time
        item.safety_stock = data.get("safety_stock")
        item.moq = data.get("moq")
        item.unit_cost = data.get("unit_cost")

        db.session.commit()

        return jsonify({
            "item": {
                "item_id": item.item_id,
                "description": item.description,
                "make_or_buy": item.make_or_buy,
                "lot_size_rule": item.lot_size_rule,
                "foq_qty": float(item.foq_qty) if item.foq_qty is not None else None,
                "poq_periods": item.poq_periods,
                "lead_time_days": item.lead_time_days,
                "safety_stock": float(item.safety_stock) if item.safety_stock is not None else None,
                "moq": float(item.moq) if item.moq is not None else None,
                "unit_cost": float(item.unit_cost) if item.unit_cost is not None else None,
                "low_level_code": item.low_level_code
            }
        }), 200


    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
