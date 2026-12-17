"""Assignment 1: Setup and first model."""
from app import create_app
from extensions import db
from api.models import Author

app = create_app()

with app.app_context():
    # Create a sample author only when this email is not already present.
    email = "assignment1.sample@example.com"
    author = db.session.execute(
        db.select(Author).where(Author.email == email)
    ).scalar_one_or_none()

    if author is None:
        author = Author(
            name="Assignment 1 Sample Author",
            country="India",
            email=email,
        )
        db.session.add(author)
        db.session.commit()
        print("Author created with generated ID:", author.id)
    else:
        print("Sample author already exists with ID:", author.id)

    print("Author rows:", [row.to_dict() for row in db.session.execute(
        db.select(Author).order_by(Author.id)
    ).scalars().all()])
