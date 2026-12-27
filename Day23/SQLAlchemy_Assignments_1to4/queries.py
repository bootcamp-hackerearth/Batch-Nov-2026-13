"""Assignment 4: SQLAlchemy select() query translations."""
from sqlalchemy import func, select

from app import create_app
from extensions import db
from api.models import Author, Book

app = create_app()

with app.app_context():
    # 1. WHERE only
    # Original SQL:
    # SELECT * FROM authors WHERE country = 'India';
    stmt1 = select(Author).where(Author.country == "India")
    for author in db.session.execute(stmt1).scalars().all():
        print("WHERE:", author.id, author.name, author.country)

    # 2. ORDER BY + LIMIT/OFFSET
    # Original SQL:
    # SELECT * FROM books ORDER BY title ASC LIMIT 5 OFFSET 0;
    stmt2 = select(Book).order_by(Book.title.asc()).limit(5).offset(0)
    for book in db.session.execute(stmt2).scalars().all():
        print("ORDER/LIMIT:", book.id, book.title)

    # 3. JOIN; multi-column result, so use normal row iteration.
    # Original SQL:
    # SELECT books.title, authors.name
    # FROM books INNER JOIN authors ON books.author_id = authors.id;
    stmt3 = select(Book.title, Author.name).join(Author, Book.author_id == Author.id)
    for title, author_name in db.session.execute(stmt3):
        print("JOIN:", title, "|", author_name)

    # 4. GROUP BY + aggregate
    # Original SQL:
    # SELECT authors.name, COUNT(books.id)
    # FROM authors LEFT JOIN books ON authors.id = books.author_id
    # GROUP BY authors.id, authors.name;
    stmt4 = (
        select(Author.name, func.count(Book.id).label("book_count"))
        .outerjoin(Book, Author.id == Book.author_id)
        .group_by(Author.id, Author.name)
    )
    for author_name, book_count in db.session.execute(stmt4):
        print("GROUP BY:", author_name, book_count)

    # 5. WHERE + JOIN + GROUP BY + HAVING
    # Original SQL:
    # SELECT authors.name, COUNT(books.id)
    # FROM authors INNER JOIN books ON authors.id = books.author_id
    # WHERE authors.country = 'India'
    # GROUP BY authors.id, authors.name
    # HAVING COUNT(books.id) >= 1;
    stmt5 = (
        select(Author.name, func.count(Book.id).label("book_count"))
        .join(Book, Author.id == Book.author_id)
        .where(Author.country == "India")
        .group_by(Author.id, Author.name)
        .having(func.count(Book.id) >= 1)
    )
    for author_name, book_count in db.session.execute(stmt5):
        print("WHERE/JOIN/GROUP/HAVING:", author_name, book_count)

    # Required db.session.get(): a missing primary key returns None.
    missing = db.session.get(Author, -999999)
    print("Missing author is None:", missing is None)

    # Stretch: WHERE + JOIN + GROUP BY + ORDER BY in one select() chain.
    # Original SQL:
    # SELECT authors.name, COUNT(books.id) AS book_count
    # FROM authors INNER JOIN books ON authors.id = books.author_id
    # WHERE authors.country = 'India'
    # GROUP BY authors.id, authors.name
    # ORDER BY book_count DESC, authors.name ASC;
    stretch = (
        select(Author.name, func.count(Book.id).label("book_count"))
        .join(Book, Author.id == Book.author_id)
        .where(Author.country == "India")
        .group_by(Author.id, Author.name)
        .order_by(func.count(Book.id).desc(), Author.name.asc())
    )
    for author_name, book_count in db.session.execute(stretch):
        print("STRETCH:", author_name, book_count)


# REFLECTION:
# JOIN + GROUP BY was the hardest translation because it combines table
# relationships and aggregation. SQLAlchemy expresses each clause as a method
# in a select() chain, and the join condition and grouping columns must be
# correct. Raw SQL can still be clearer for database-specific features or
# especially complex reporting queries.
