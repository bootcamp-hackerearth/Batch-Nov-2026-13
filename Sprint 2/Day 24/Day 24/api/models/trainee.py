from extensions import db


class Trainee(db.Model):
    __tablename__ = "trainees"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    score = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(20), nullable=False)
    batch_id = db.Column(db.Integer, db.ForeignKey("batches.id"), nullable=True)

    batch = db.relationship("Batch", back_populates="trainees")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "score": self.score,
            "status": self.status,
            "batch_id": self.batch_id,
        }
