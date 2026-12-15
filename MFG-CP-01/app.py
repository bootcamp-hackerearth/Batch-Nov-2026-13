
from flask import Flask, request, jsonify

app = Flask(__name__)

# Temporary in-memory item storage
items = []
next_id = 1


@app.route("/", methods=["GET"])
def home():
    return "MFG-CP-01 Flask Application Running"


# GET all items
@app.route("/items", methods=["GET"])
def get_items():
    return jsonify({
        "status": "success",
        "data": items
    }), 200


# GET one item
@app.route("/items/<int:item_id>", methods=["GET"])
def get_item(item_id):
    for item in items:
        if item["id"] == item_id:
            return jsonify({
                "status": "success",
                "data": item
            }), 200

    return jsonify({
        "error": "Item not found"
    }), 404


# POST new item
@app.route("/items", methods=["POST"])
def create_item():
    global next_id

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Request body must be valid JSON"
        }), 400

    item_name = data.get("item_name")

    if not isinstance(item_name, str) or not item_name.strip():
        return jsonify({
            "error": "item_name is required"
        }), 400

    item = {
        "id": next_id,
        "item_name": item_name.strip(),
        "item_code": data.get("item_code"),
        "item_type": data.get("item_type")
    }

    items.append(item)
    next_id += 1

    return jsonify({
        "message": "Item created successfully",
        "data": item
    }), 201


if __name__ == "__main__":
    app.run(debug=True)
