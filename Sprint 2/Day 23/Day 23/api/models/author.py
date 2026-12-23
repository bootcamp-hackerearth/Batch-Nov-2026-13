from extensions import db


# Original Day 19 SQL (adjust this comment if your actual Day 19 DDL differs):
#
# CREATE TABLE authors (
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     name VARCHAR(100) NOT NULL,
#     country VARCHAR(60) NOT NULL
# );


class Author(db.Model):
    __tablename__ = "authors"

    # Replaces: id INT AUTO_INCREMENT PRIMARY KEY
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    # Replaces: name VARCHAR(100) NOT NULL
    name = db.Column(db.String(100), nullable=False)

    # Replaces: country VARCHAR(60) NOT NULL
    country = db.Column(db.String(60), nullable=False)

    books = db.relationship(
        "Book",
        back_populates="author",
        cascade="all, delete-orphan"
    )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "country": self.country
        }
