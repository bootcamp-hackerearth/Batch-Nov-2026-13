
from flask import Flask


def create_app():
    app = Flask(__name__)

    # Register frontend page routes
    from app.routes import pages_bp
    app.register_blueprint(pages_bp)

    return app
