from sqlalchemy import select, func

from app import create_app
from extensions import db
from api.models import Author, Book

app = create_app()

with app.app_context():
    # Query 1: WHERE only
    # Original SQL:
    # SELECT * FROM authors WHERE country = 'India';
    statement1 = select(Author).where(Author.country == "India")
    result1 = db.session.execute(statement1).scalars().all()
    print("\nQUERY 1: Authors from India")
    for author in result1:
        print(author.to_dict())

    # Query 2: ORDER BY + LIMIT/OFFSET
    # Original SQL:
    # SELECT * FROM books ORDER BY published_year DESC LIMIT 5 OFFSET 0;
    statement2 = (
        select(Book)
        .order_by(Book.published_year.desc())
        .limit(5)
        .offset(0)
    )
    result2 = db.session.execute(statement2).scalars().all()
    print("\nQUERY 2: Latest five books")
    for book in result2:
        print(book.to_dict())

    # Query 3: JOIN
    # Original SQL:
    # SELECT authors.name, books.title
    # FROM authors JOIN books ON authors.id = books.author_id;
    statement3 = (
        select(Author.name, Book.title)
        .join(Book, Author.id == Book.author_id)
    )
    result3 = db.session.execute(statement3).all()
    print("\nQUERY 3: Authors and their books")
    for row in result3:
        print(row.name, "-", row.title)

    # Query 4: GROUP BY + aggregate
    # Original SQL:
    # SELECT authors.name, COUNT(books.id)
    # FROM authors LEFT JOIN books ON authors.id = books.author_id
    # GROUP BY authors.id, authors.name;
    statement4 = (
        select(Author.name, func.count(Book.id).label("book_count"))
        .outerjoin(Book, Author.id == Book.author_id)
        .group_by(Author.id, Author.name)
    )
    result4 = db.session.execute(statement4).all()
    print("\nQUERY 4: Book count per author")
    for row in result4:
        print(row.name, "-", row.book_count)

    # Query 5: WHERE rating
    # Original SQL:
    # SELECT * FROM books WHERE rating >= 9.00;
    statement5 = select(Book).where(Book.rating >= 9.00)
    result5 = db.session.execute(statement5).scalars().all()
    print("\nQUERY 5: Books with rating >= 9")
    for book in result5:
        print(book.to_dict())

    # db.session.get(): returns None when the primary key does not exist.
    print("\nGET EXISTING AUTHOR")
    author = db.session.get(Author, 1)
    print(author.to_dict() if author else None)

    print("\nGET NON-EXISTENT AUTHOR")
    missing_author = db.session.get(Author, 999999)
    print(missing_author)

    # Stretch: WHERE + JOIN + GROUP BY + ORDER BY
    # Original SQL:
    # SELECT authors.name, COUNT(books.id) AS book_count
    # FROM authors JOIN books ON authors.id = books.author_id
    # WHERE authors.country = 'India'
    # GROUP BY authors.id, authors.name
    # ORDER BY book_count DESC;
    statement6 = (
        select(Author.name, func.count(Book.id).label("book_count"))
        .join(Book, Author.id == Book.author_id)
        .where(Author.country == "India")
        .group_by(Author.id, Author.name)
        .order_by(func.count(Book.id).desc())
    )
    result6 = db.session.execute(statement6).all()
    print("\nSTRETCH: Indian authors ranked by book count")
    for row in result6:
        print(row.name, "-", row.book_count)
