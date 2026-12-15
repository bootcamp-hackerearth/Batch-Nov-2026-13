
from flask import Flask
from flask_cors import CORS

from extensions import db
from config import DevelopmentConfig
from app.errors import register_error_handlers


def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)

    app.config.from_object(config_class)

    db.init_app(app)

    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": "http://localhost:5001"
            }
        }
    )

    # Student API
    from app.routes.student_routes import student_bp
    app.register_blueprint(student_bp)

    # Item API
    from routes.item_routes import item_bp
    app.register_blueprint(item_bp)

    # BOM API
    from routes.bom_routes import bom_bp
    app.register_blueprint(bom_bp)

    # MPS API
    from routes.mps_routes import mps_bp
    app.register_blueprint(mps_bp)

    register_error_handlers(app)

    return app
