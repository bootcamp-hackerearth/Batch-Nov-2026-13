
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()


def create_app(test_config=None):
    app = Flask(__name__)

    app.config.from_object("app.config.Config")

    # Apply test configuration BEFORE initializing extensions
    if test_config:
        app.config.update(test_config)

    # Initialize database and migrations
    db.init_app(app)
    migrate.init_app(app, db)

    # Import all models so SQLAlchemy knows about every table
    from app import models

    # Register Frontend Pages
    from app.routes.pages import pages_bp
    app.register_blueprint(pages_bp)

    # Register Items API
    from app.routes.items import items_bp
    app.register_blueprint(items_bp)

    # Register BOM API
    from app.routes.bom import bom_bp
    app.register_blueprint(bom_bp)

    # Register MPS API
    from app.routes.mps import mps_bp
    app.register_blueprint(mps_bp)

    # Register MRP API
    from app.routes.mrp import mrp_bp
    app.register_blueprint(mrp_bp)

    return app
