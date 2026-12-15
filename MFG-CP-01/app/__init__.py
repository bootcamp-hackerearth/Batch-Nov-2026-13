
from flask import Flask
from flask_cors import CORS

from extensions import db
from config import DevelopmentConfig
from app.errors import register_error_handlers


def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)

    app.config.from_object(config_class)

    # Initialize database
    db.init_app(app)

    # Enable CORS for frontend running on port 5001
    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": "http://localhost:5001"
            }
        }
    )

    # Register blueprints
    from app.routes.student_routes import student_bp

    app.register_blueprint(student_bp)

    # Register JSON error handlers
    register_error_handlers(app)

    return app
