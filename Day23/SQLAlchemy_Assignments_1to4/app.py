import os
from dotenv import load_dotenv
from flask import Flask
from extensions import db

load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "SQLALCHEMY_DATABASE_URI",
        "mysql+pymysql://root:YOUR_MYSQL_PASSWORD@localhost/library_practice",
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SQLALCHEMY_ECHO"] = os.getenv("SQLALCHEMY_ECHO", "False").lower() == "true"

    db.init_app(app)

    # Import models so SQLAlchemy knows about every table.
    from api.models import Author, Book, Review  # noqa: F401

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
