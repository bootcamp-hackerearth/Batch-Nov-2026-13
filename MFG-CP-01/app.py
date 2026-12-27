
from flask import Flask, render_template

from config import Config
from extensions import db, migrate

# Importing all models for migration detection
from models import (
    Item,
    bom_line,
    mps_line,
    inventory,
    mrp_run,
    requirement,
    exception
)

from routes.mrp_routes import mrp_bp
from routes.item_routes import item_bp
from routes.bom_routes import bom_bp
from routes.mps_routes import mps_bp


def create_app():

    app = Flask(__name__)

    # Loading application configuration
    app.config.from_object(Config)

    # Initializing database
    db.init_app(app)

    # Initializing Flask-Migrate
    migrate.init_app(app, db)

    # Registering API Blueprints
    app.register_blueprint(mrp_bp)
    app.register_blueprint(item_bp)
    app.register_blueprint(bom_bp)
    app.register_blueprint(mps_bp)

    # Home page
    @app.route("/")
    def home():
        return render_template("index.html")
    #MRP page
    @app.route("/mrp")
    def mrp_page():
        return render_template("mrp.html")

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
