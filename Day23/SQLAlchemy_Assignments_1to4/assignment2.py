"""Assignment 2: Relationships and the N+1 query problem."""
from sqlalchemy import event, select
from sqlalchemy.orm import joinedload

from app import create_app
from extensions import db
from api.models import Author, Book, Review

app = create_app()

with app.app_context():
    # Add a small sample graph only if the sample author is not present.
    sample_email = "assignment2.sample@example.com"
    sample_author = db.session.execute(
        select(Author).where(Author.email == sample_email)
    ).scalar_one_or_none()

    if sample_author is None:
        sample_author = Author(
            name="Assignment 2 Sample Author",
            country="India",
            email=sample_email,
        )
        sample_author.books = [
            Book(title="SQLAlchemy Relationships"),
            Book(title="Learning Flask"),
        ]
        sample_author.books[0].reviews = [
            Review(content="Helpful book."),
            Review(content="Clear examples."),
        ]
        db.session.add(sample_author)
        db.session.commit()

    query_counter = {"selects": 0}

    def count_selects(conn, cursor, statement, parameters, context, executemany):
        if statement.lstrip().lower().startswith("select"):
            query_counter["selects"] += 1

    event.listen(db.engine, "before_cursor_execute", count_selects)
    try:
        query_counter["selects"] = 0
        authors = db.session.execute(select(Author).order_by(Author.id)).scalars().all()
        for author in authors:
            print(author.name, "has", len(author.books), "book(s)")
        lazy_count = query_counter["selects"]
        print("\nLazy loading SELECT count (N+1 pattern):", lazy_count)

        query_counter["selects"] = 0
        authors = db.session.execute(
            select(Author).options(joinedload(Author.books)).order_by(Author.id)
        ).unique().scalars().all()
        for author in authors:
            print(author.name, "has", len(author.books), "book(s)")
        eager_count = query_counter["selects"]
        print("\njoinedload SELECT count:", eager_count)

        query_counter["selects"] = 0
        authors = db.session.execute(
            select(Author)
            .options(joinedload(Author.books).joinedload(Book.reviews))
            .order_by(Author.id)
        ).unique().scalars().all()
        for author in authors:
            for book in author.books:
                print(author.name, "->", book.title, "->", len(book.reviews), "review(s)")
        print("\nChained joinedload SELECT count:", query_counter["selects"])
    finally:
        event.remove(db.engine, "before_cursor_execute", count_selects)
