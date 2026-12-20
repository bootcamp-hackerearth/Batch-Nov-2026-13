from api.extensions import db


class Author(db.Model):
    __tablename__ = "authors"

    author_id = db.Column(db.Integer, primary_key=True)
    author_name = db.Column(db.String(100), nullable=False)
    country = db.Column(db.String(50), nullable=True)
    mentor_id = db.Column(
        db.Integer,
        db.ForeignKey("authors.author_id"),
        nullable=True
    )

    books = db.relationship("Book", back_populates="author")

    mentor = db.relationship(
        "Author",
        remote_side=[author_id],
        backref="mentees"
    )

    def to_dict(self):
        return {
            "author_id": self.author_id,
            "author_name": self.author_name,
            "country": self.country,
            "mentor_id": self.mentor_id
        }