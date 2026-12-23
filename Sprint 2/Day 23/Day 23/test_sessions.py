from app import create_app
from extensions import db
from api.models import Author, Book

app = create_app()

with app.app_context():
    db.create_all()

    # 1. Create an author.
    author = Author(name="Session Test Author", country="India")
    db.session.add(author)
    db.session.commit()
    author_id = author.id
    print("Created Author ID:", author_id)

    # 2. Update an attribute without calling add() again.
    saved_author = db.session.get(Author, author_id)
    saved_author.country = "United Kingdom"
    db.session.commit()

    # Expire the identity map so the next access reloads from the database.
    db.session.expire_all()
    updated_author = db.session.get(Author, author_id)
    print("Updated country:", updated_author.country)

    # 3. Commit an author and book in one transaction.
    new_author = Author(name="Transaction Author", country="India")
    db.session.add(new_author)
    db.session.flush()  # Assigns the generated author ID before commit.

    new_book = Book(
        title="Transaction Book",
        published_year=2026,
        isbn="9781234567890",
        author_id=new_author.id,
        rating=9.00
    )
    db.session.add(new_book)
    db.session.commit()

    transaction_author_id = new_author.id
    transaction_book_id = new_book.id

    print(
        "Committed author exists:",
        db.session.get(Author, transaction_author_id) is not None
    )
    print(
        "Committed book exists:",
        db.session.get(Book, transaction_book_id) is not None
    )

    # 4. Add another author and book, then roll back the entire transaction.
    rollback_author = Author(name="Rollback Author", country="India")
    db.session.add(rollback_author)
    db.session.flush()

    rollback_book = Book(
        title="Rollback Book",
        published_year=2026,
        isbn="9781234567891",
        author_id=rollback_author.id,
        rating=8.50
    )
    db.session.add(rollback_book)

    rollback_author_id = rollback_author.id
    rollback_book_id = rollback_book.id
    db.session.rollback()

    print("Author after rollback:", db.session.get(Author, rollback_author_id))
    print("Book after rollback:", db.session.get(Book, rollback_book_id))

    # 5. Delete the first test author.
    author_to_delete = db.session.get(Author, author_id)
    if author_to_delete is not None:
        db.session.delete(author_to_delete)
        db.session.commit()
        print("Author deleted successfully.")
