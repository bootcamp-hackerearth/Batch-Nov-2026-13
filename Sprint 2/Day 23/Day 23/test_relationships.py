from sqlalchemy import event, select
from sqlalchemy.orm import joinedload

from app import create_app
from extensions import db
from api.models import Author, Book

app = create_app()

with app.app_context():
    db.create_all()

    query_count = {"total": 0}

    def count_queries(conn, cursor, statement, parameters, context, executemany):
        if statement.lstrip().upper().startswith("SELECT"):
            query_count["total"] += 1

    event.listen(db.engine, "before_cursor_execute", count_queries)

    try:
        # Before joinedload: one query for authors plus one lazy-load query
        # for each author's books. Expire cached relationship data first.
        db.session.expire_all()
        query_count["total"] = 0

        authors = Author.query.all()
        for author in authors:
            print(author.name, "Book count:", len(author.books))

        print("Queries before joinedload:", query_count["total"])

        # After joinedload: authors and books are fetched together.
        db.session.expire_all()
        query_count["total"] = 0

        authors = db.session.execute(
            select(Author).options(joinedload(Author.books))
        ).unique().scalars().all()

        for author in authors:
            print(author.name, "Book count:", len(author.books))

        print("Queries after joinedload:", query_count["total"])

        # Stretch: eager-load books and each book's reviews.
        db.session.expire_all()
        query_count["total"] = 0

        authors = db.session.execute(
            select(Author).options(
                joinedload(Author.books).joinedload(Book.reviews)
            )
        ).unique().scalars().all()

        for author in authors:
            for book in author.books:
                print(author.name, book.title, "Reviews:", len(book.reviews))

        print("Queries with two-level joinedload:", query_count["total"])

    finally:
        event.remove(db.engine, "before_cursor_execute", count_queries)
