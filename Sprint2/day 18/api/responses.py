from flask import jsonify

def success(data=None, message="Success", status_code=200):
    return jsonify({
        "success": True,
        "message": message,
        "data": data
    }), status_code


def failure(message="Something went wrong", status_code=400):
    return jsonify({
        "success": False,
        "message": message,
        "data": None
    }), status_code
