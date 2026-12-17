from app import create_app
from extensions import db
from api.models import Author, Book, Review  # noqa: F401

app = create_app()

with app.app_context():
    db.create_all()
    print("Tables are ready: authors, books, reviews")
