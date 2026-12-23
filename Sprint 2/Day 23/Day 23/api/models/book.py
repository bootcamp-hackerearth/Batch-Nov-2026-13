from extensions import db


# Original Day 19 books DDL should be pasted here and checked against your schema.
# The author_id ForeignKey below is required for the Assignment 2 relationship.


class Book(db.Model):
    __tablename__ = "books"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(200), nullable=False)
    published_year = db.Column(db.SmallInteger, nullable=True)
    isbn = db.Column(db.String(17), nullable=True)

    author_id = db.Column(
        db.Integer,
        db.ForeignKey("authors.id"),
        nullable=False
    )

    rating = db.Column(db.Numeric(4, 2), nullable=True)

    author = db.relationship("Author", back_populates="books")

    reviews = db.relationship(
        "Review",
        back_populates="book",
        cascade="all, delete-orphan"
    )

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "published_year": self.published_year,
            "isbn": self.isbn,
            "author_id": self.author_id,
            "rating": float(self.rating) if self.rating is not None else None
        }
