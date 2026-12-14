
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

    # Register BOM API
    from app.routes.bom import bom_bp
    app.register_blueprint(bom_bp)
    
    # Register MPS API
    from app.routes.mps import mps_bp
    app.register_blueprint(mps_bp)
 

    return app
