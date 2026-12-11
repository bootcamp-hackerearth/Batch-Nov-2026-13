
from flask import Flask

def create_app():
    app = Flask(__name__)

    from api.routes.trainees import trainees_bp

    app.register_blueprint(trainees_bp)

    return app
