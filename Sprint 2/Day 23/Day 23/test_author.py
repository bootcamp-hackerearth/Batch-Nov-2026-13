from app import create_app
from extensions import db
from api.models import Author

app = create_app()

with app.app_context():
    # Creates missing tables; it does not alter existing table definitions.
    db.create_all()

    author = Author(name="Test Author", country="India")
    db.session.add(author)
    db.session.commit()

    print("Author created successfully!")
    print("Author ID:", author.id)
    print("Author details:", author.to_dict())

    saved_author = db.session.get(Author, author.id)
    print("Fetched author:", saved_author.name)

    db.session.delete(saved_author)
    db.session.commit()
    print("Test author deleted.")
