import uuid

from api import create_app
from api.extensions import db
from api.models.author import Author
from api.models.book import Book

app = create_app()

with app.app_context():

    # 1. CREATE
    author = Author(
        author_name="Test Author",
        country="India"
    )
    db.session.add(author)
    db.session.commit()

    print("Created Author ID:", author.author_id)

    # 2. UPDATE
    author.country = "USA"
    db.session.commit()

    print("Updated Country:", author.country)

    # 3. COMMIT - Author and Book together
    new_author = Author(
        author_name="Atomic Author",
        country="India"
    )
    db.session.add(new_author)
    db.session.flush()

    new_book = Book(
        title="Atomic Book",
        isbn="AT-" + uuid.uuid4().hex[:13],
        published_year=2026,
        author_id=new_author.author_id
    )
    db.session.add(new_book)
    db.session.commit()

    print("Atomic Author and Book committed")

    # 4. ROLLBACK
    rollback_author = Author(
        author_name="Rollback Author",
        country="India"
    )
    db.session.add(rollback_author)
    db.session.flush()

    rollback_id = rollback_author.author_id
    db.session.rollback()

    check_author = db.session.get(Author, rollback_id)
    print("Rollback Author Exists:", check_author is not None)

    # 5. DELETE
    delete_author = Author(
        author_name="Delete Author",
        country="India"
    )
    db.session.add(delete_author)
    db.session.commit()

    db.session.delete(delete_author)
    db.session.commit()

    print("Delete Test: Completed")

    print("Assignment 3 Completed!")