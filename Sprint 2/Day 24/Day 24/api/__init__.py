from flask import Flask
from config import DevelopmentConfig
from extensions import db


def create_app(config_object=DevelopmentConfig):
    app = Flask(__name__)
    app.config.from_object(config_object)

    db.init_app(app)

    # Import models before create_all so SQLAlchemy knows every table.
    from api.models import Batch, Trainee  # noqa: F401
    from api.routes.trainees import trainees_bp
    from api.routes.batches import batches_bp

    app.register_blueprint(trainees_bp, url_prefix="/api/v1")
    app.register_blueprint(batches_bp, url_prefix="/api/v1")

    with app.app_context():
        db.create_all()

    return app
