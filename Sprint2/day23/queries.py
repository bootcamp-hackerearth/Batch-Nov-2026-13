from sqlalchemy import select, func, event
from sqlalchemy.orm import joinedload

from api import create_app
from api.extensions import db
from api.models.author import Author
from api.models.book import Book

app = create_app()

with app.app_context():

    # Assignment 2: N+1 Problem

    query_count = {"count": 0}

    def count_queries(conn, cursor, statement, parameters, context, executemany):
        if statement.lstrip().upper().startswith("SELECT"):
            query_count["count"] += 1

    event.listen(db.engine, "before_cursor_execute", count_queries)

    authors = db.session.execute(select(Author)).scalars().all()

    for author in authors:
        print(author.author_name, len(author.books))

    print("Before joinedload:", query_count["count"])

    query_count["count"] = 0

    authors = db.session.execute(
        select(Author).options(joinedload(Author.books))
    ).unique().scalars().all()

    for author in authors:
        print(author.author_name, len(author.books))

    print("After joinedload:", query_count["count"])

    event.remove(db.engine, "before_cursor_execute", count_queries)

    # Assignment 4: Query 1 - WHERE
    stmt = select(Author).where(Author.country == "India")
    result = db.session.execute(stmt).scalars().all()

    print("\nIndian Authors:")
    for author in result:
        print(author.to_dict())

    # Query 2 - ORDER BY, LIMIT, OFFSET
    stmt = (
        select(Book)
        .order_by(Book.published_year.desc())
        .limit(5)
        .offset(0)
    )
    result = db.session.execute(stmt).scalars().all()

    print("\nLatest Five Books:")
    for book in result:
        print(book.to_dict())

    # Query 3 - JOIN
    stmt = select(Book.title, Author.author_name).join(
        Author, Book.author_id == Author.author_id
    )

    print("\nBooks and Authors:")
    for title, author_name in db.session.execute(stmt):
        print(title, author_name)

    # Query 4 - GROUP BY and COUNT
    stmt = (
        select(Book.author_id, func.count(Book.book_id))
        .group_by(Book.author_id)
    )

    print("\nBooks Count:")
    for author_id, count in db.session.execute(stmt):
        print(author_id, count)

    # Query 5 - WHERE, JOIN, GROUP BY, ORDER BY
    stmt = (
        select(Author.author_name, func.count(Book.book_id))
        .join(Book, Author.author_id == Book.author_id)
        .where(Book.published_year >= 2000)
        .group_by(Author.author_id, Author.author_name)
        .order_by(func.count(Book.book_id).desc())
    )

    print("\nAuthor Book Statistics:")
    for name, count in db.session.execute(stmt):
        print(name, count)

    print("\nAssignment 2 and 4 Completed!")