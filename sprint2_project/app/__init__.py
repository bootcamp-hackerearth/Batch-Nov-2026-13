from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)

    app.config.from_object("app.config.Config")

    db.init_app(app)

    # Register Items API
    from app.routes.items import items_bp
    app.register_blueprint(items_bp)

    return app