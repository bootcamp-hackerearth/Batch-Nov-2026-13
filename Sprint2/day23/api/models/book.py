from api.extensions import db


class Book(db.Model):
    __tablename__ = "books"

    book_id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    isbn = db.Column(db.String(20), nullable=False, unique=True)
    published_year = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(20), nullable=True, default="unrated")
    author_id = db.Column(db.Integer, db.ForeignKey("authors.author_id"), nullable=True)
    publisher = db.Column(db.String(100), nullable=True)
    price = db.Column(db.Numeric(10, 2), nullable=True, default=100.00)

    author = db.relationship("Author", back_populates="books")

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "isbn": self.isbn,
            "published_year": self.published_year,
            "status": self.status,
            "author_id": self.author_id,
            "publisher": self.publisher,
            "price": float(self.price) if self.price is not None else None
        }