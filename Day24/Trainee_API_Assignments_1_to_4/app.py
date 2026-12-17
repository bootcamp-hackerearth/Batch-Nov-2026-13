from flask import Flask, jsonify
from dotenv import load_dotenv
load_dotenv()
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS, cross_origin
from api.errors import register_error_handlers

db = SQLAlchemy()

def create_app(config_object=None):
    app = Flask(__name__)
    app.config.from_mapping(
        SQLALCHEMY_DATABASE_URI="mysql+pymysql://root:YOUR_MYSQL_PASSWORD@localhost/trainee_api",
        SQLALCHEMY_TRACK_MODIFICATIONS=False, TESTING=False, PROPAGATE_EXCEPTIONS=False
    )
    if config_object:
        app.config.from_object(config_object)
    db.init_app(app)

    from api.models import Trainee, Batch
    from api.routes.trainees import trainees_bp
    from api.routes.batches import batches_bp
    app.register_blueprint(trainees_bp, url_prefix="/api/v1/trainees")
    app.register_blueprint(batches_bp, url_prefix="/api/v1/batches")

    CORS(app, resources={r"/api/v1/*": {
        "origins": ["http://localhost:5500", "http://127.0.0.1:5500", "http://localhost:3000"],
        "methods": ["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"]
    }})

    @app.get("/api/v1/debug/raise-500")
    def deliberate_error():
        raise RuntimeError("Deliberate test exception")

    @app.route("/api/v1/cors-limited", methods=["GET", "POST", "OPTIONS"])
    @cross_origin(origins=["http://localhost:5501"], methods=["GET", "POST"])
    def cors_limited():
        return jsonify({"status":"success","data":{"allowed":["GET","POST"]},"message":"CORS limited"}), 200

    register_error_handlers(app)
    return app
