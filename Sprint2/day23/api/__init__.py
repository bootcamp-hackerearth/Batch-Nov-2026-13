import os
from flask import Flask
from dotenv import load_dotenv

from api.extensions import db, migrate

load_dotenv()

def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SQLALCHEMY_ECHO"] = True

    db.init_app(app)
    migrate.init_app(app, db)

    from api.models.author import Author
    from api.models.book import Book

    return app