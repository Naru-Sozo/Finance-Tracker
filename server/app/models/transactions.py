from ..extensions import db


class Transactions(db.Model):
    __tablename__ = "transactions"

    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float, nullable=False)  # 2000
    currency = db.Column(db.String(3), nullable=False)  # e.g., USD, EUR, KES
    type = db.Column(
        db.String(50), nullable=False
    )  # e.g., "income", "expense", "transfer"
    transaction_date = db.Column(
        db.DateTime, nullable=False
    )  # e.g., "2023-06-15 14:30:00"
    transaction_category = db.Column(db.String(50), nullable=True)
