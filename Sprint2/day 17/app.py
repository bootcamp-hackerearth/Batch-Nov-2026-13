from flask import Flask
import os

def create_app(config_object=None):
    from config import DevelopmentConfig, TestConfig, ProductionConfig

    app = Flask(__name__)

    configs = {
        "development": DevelopmentConfig,
        "testing": TestConfig,
        "production": ProductionConfig
    }

    if config_object is None:
        config_object = DevelopmentConfig

    if isinstance(config_object, str):
        config_object = configs[config_object.lower()]

    if isinstance(config_object, dict):
        app.config.from_mapping(config_object)
    else:
        app.config.from_object(config_object)

    if config_object == ProductionConfig:
        app.config["DATABASE_URL"] = os.environ["DATABASE_URL"]

    from api.routes.trainees import trainees_bp
    from api.routes.batches import batches_bp

    prefix = app.config.get("API_PREFIX", "/api/v1")
    app.register_blueprint(trainees_bp, url_prefix=f"{prefix}/trainees")
    app.register_blueprint(batches_bp, url_prefix=f"{prefix}/batches")

    @app.route("/", methods=["GET"])
    def home():
        return {"message": "Welcome to Day 17 Flask API"}

    return app
