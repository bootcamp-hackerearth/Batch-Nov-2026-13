
from flask import Flask, jsonify
from flask_cors import CORS

from app.config import config_dict
from app.routes.students import students_bp


def create_app(config_name="default"):
    app = Flask(__name__)

    app.config.from_object(
        config_dict.get(config_name, config_dict["default"])
    )

    # Allow requests from the specified frontend origin
    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": ["http://localhost:5001"]
            }
        }
    )

    # Register the Students Blueprint
    app.register_blueprint(
        students_bp,
        url_prefix="/api/students"
    )

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({"error": "Resource not found"}), 404

    @app.errorhandler(405)
    def method_not_allowed(error):
        return jsonify({"error": "Method not allowed"}), 405

    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({"error": "Internal server error"}), 500

    return app
