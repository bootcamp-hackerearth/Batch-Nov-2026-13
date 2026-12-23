from extensions import db


class Review(db.Model):
    __tablename__ = "reviews"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    book_id = db.Column(
        db.Integer,
        db.ForeignKey("books.id"),
        nullable=False
    )
    review_text = db.Column(db.String(500), nullable=False)
    rating = db.Column(db.Numeric(4, 2), nullable=False)

    book = db.relationship("Book", back_populates="reviews")
