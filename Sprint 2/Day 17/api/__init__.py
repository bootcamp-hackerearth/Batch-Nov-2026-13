
from flask import Flask, jsonify
from api.routes.trainees import trainees_bp
from api.routes.batches import batches_bp


def create_app(config_object="config.DevelopmentConfig"):
    app = Flask(__name__)
    app.config.from_object(config_object)

    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok"}), 200

    app.register_blueprint(
        trainees_bp,
        url_prefix="/api/v1/trainees"
    )

    app.register_blueprint(
        batches_bp,
        url_prefix="/api/v1/batches"
    )

    return app
