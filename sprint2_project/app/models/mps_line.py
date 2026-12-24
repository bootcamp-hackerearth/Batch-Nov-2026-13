from app import db


class MPSLine(db.Model):
    __tablename__ = "mps_line"

    mps_line_id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    item_id = db.Column(
        db.String(50),
        db.ForeignKey("item.item_id"),
        nullable=False
    )

    week_start = db.Column(db.Date, nullable=False)
    quantity = db.Column(db.Numeric(12, 2), nullable=False)
    source = db.Column(db.String(30), nullable=False)

    def __repr__(self):
        return f"<MPSLine {self.mps_line_id}>"