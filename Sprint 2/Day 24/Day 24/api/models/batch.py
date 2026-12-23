from extensions import db


class Batch(db.Model):
    __tablename__ = "batches"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)

    trainees = db.relationship(
        "Trainee",
        back_populates="batch",
        lazy="select",
    )
