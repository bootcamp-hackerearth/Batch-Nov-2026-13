"""Assignment 3: Session add, update, delete, commit and rollback."""
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app import create_app
from extensions import db
from api.models import Author, Book

app = create_app()

with app.app_context():
    # 1. Create with add() and commit(); inspect generated primary key.
    created = Author(
        name="Assignment 3 Created Author",
        country="India",
        email="assignment3.created@example.com",
    )
    db.session.add(created)
    db.session.commit()
    created_id = created.id
    print("1. Created author ID:", created_id)

    # 2. Modify a persistent object directly; no add() call is needed.
    fetched = db.session.get(Author, created_id)
    fetched.country = "Updated Country"
    db.session.commit()
    confirmed = db.session.get(Author, created_id)
    print("2. Updated country persisted:", confirmed.country)

    # 3a. Add Author and Book in one transaction and commit once.
    committed_author = Author(
        name="Assignment 3 Atomic Commit Author",
        country="India",
        email="assignment3.commit@example.com",
    )
    committed_book = Book(title="Book committed with author", author=committed_author)
    db.session.add_all([committed_author, committed_book])
    db.session.flush()  # Assigns IDs before the final commit.
    committed_author_id = committed_author.id
    committed_book_id = committed_book.id
    db.session.commit()
    print("3a. Committed pair exists:",
          db.session.get(Author, committed_author_id) is not None,
          db.session.get(Book, committed_book_id) is not None)

    # 3b. Repeat the same pattern but rollback instead of commit.
    rolled_author = Author(
        name="Assignment 3 Rolled Back Author",
        country="India",
        email="assignment3.rollback@example.com",
    )
    rolled_book = Book(title="Book rolled back with author", author=rolled_author)
    db.session.add_all([rolled_author, rolled_book])
    db.session.flush()
    rolled_author_id = rolled_author.id
    rolled_book_id = rolled_book.id
    db.session.rollback()
    print("3b. After rollback, author exists:",
          db.session.get(Author, rolled_author_id) is not None)
    print("3b. After rollback, book exists:",
          db.session.get(Book, rolled_book_id) is not None)

    # Stretch: cause a real UNIQUE email violation and recover with rollback.
    try:
        duplicate = Author(
            name="Duplicate Email Attempt",
            country="India",
            email="assignment3.created@example.com",  # already used in step 1
        )
        db.session.add(duplicate)
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        print("Stretch: duplicate email rejected:", type(exc).__name__)

    corrected = Author(
        name="Assignment 3 Corrected Author",
        country="India",
        email="assignment3.corrected@example.com",
    )
    db.session.add(corrected)
    db.session.commit()
    print("Stretch: session works after rollback; corrected ID:", corrected.id)

    # 4. Delete a row and commit the deletion.
    db.session.delete(confirmed)
    db.session.commit()
    print("4. Deleted author returns None:", db.session.get(Author, created_id) is None)
