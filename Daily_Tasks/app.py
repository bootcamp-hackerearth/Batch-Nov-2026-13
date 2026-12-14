
from flask import Flask, jsonify, request

app = Flask(__name__)

items = []


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to the Flask API"
    }), 200


@app.route("/api/items", methods=["GET"])
def get_items():
    return jsonify({
        "items": items
    }), 200


@app.route("/api/items", methods=["POST"])
def create_item():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "error": "Request body must contain valid JSON"
        }), 400

    if "name" not in data or not data["name"].strip():
        return jsonify({
            "error": "Item name is required"
        }), 400

    item = {
        "id": len(items) + 1,
        "name": data["name"].strip()
    }

    items.append(item)

    return jsonify({
        "message": "Item created successfully",
        "item": item
    }), 201


if __name__ == "__main__":
    app.run(debug=True)
    