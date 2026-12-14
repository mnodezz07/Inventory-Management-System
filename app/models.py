
from app import db
from datetime import datetime
from sqlalchemy import CheckConstraint


class Inventory(db.Model):
    __tablename__ = "inventory"

    __table_args__ = (
        CheckConstraint(
            "price >= 0",
            name="check_price_positive"
        ),
        CheckConstraint(
            "quantity >= 0",
            name="check_quantity_positive"
        ),
    )

    # Primary key
    id = db.Column(db.Integer, primary_key=True)

    # Product identification
    name = db.Column(db.String(100), nullable=False)
    barcode = db.Column(db.String(50), unique=True, nullable=True)
    category = db.Column(db.String(100), nullable=True)

    # Product details
    description = db.Column(db.String(255), nullable=True)

    # Stock and pricing
    price = db.Column(db.Float, nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=0)

    # Timestamps
    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False
    )

    def __repr__(self):
        return f"<Inventory {self.name}>"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "barcode": self.barcode,
            "category": self.category,
            "description": self.description,
            "price": self.price,
            "quantity": self.quantity,
            "created_at": self.created_at.isoformat()
                if self.created_at else None,
            "updated_at": self.updated_at.isoformat()
                if self.updated_at else None
        }
