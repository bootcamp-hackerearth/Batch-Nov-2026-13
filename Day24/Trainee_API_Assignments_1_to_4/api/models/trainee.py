from datetime import datetime
from app import db
class Trainee(db.Model):
    __tablename__ = "trainees"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False, unique=True)
    score = db.Column(db.Integer, nullable=False)
    joined = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    batch_id = db.Column(db.Integer, db.ForeignKey("batches.id"), nullable=True)
    batch = db.relationship("Batch", back_populates="trainees")
    @property
    def status(self):
        return "passing" if self.score >= 50 else "failing"
    def to_dict(self):
        return {"id":self.id,"name":self.name,"score":self.score,
                "joined":self.joined.isoformat() if self.joined else None,
                "status":self.status,"batch_id":self.batch_id}
