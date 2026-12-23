from flask import Flask

from extensions import db
from config import DevelopmentConfig


def create_app():
    app = Flask(__name__)
    app.config.from_object(DevelopmentConfig)

    if not app.config.get("SQLALCHEMY_DATABASE_URI"):
        raise RuntimeError("DATABASE_URL is missing. Copy .env.example to .env and configure it.")

    db.init_app(app)

    # Import models so SQLAlchemy registers them.
    from api.models import Author, Book, Review  # noqa: F401

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
