"""Order model — for scent capsule purchases and subscription orders."""

import uuid
from datetime import datetime

from sqlalchemy import Column, String, DateTime, Integer, Float, JSON, ForeignKey, Text
from sqlalchemy.orm import relationship

from app.database import Base


class Order(Base):
    __tablename__ = "orders"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    
    # Order details
    status = Column(String, nullable=False, default="pending")  # pending, confirmed, shipped, delivered, cancelled
    items = Column(JSON, nullable=False)  # [{"sku": "...", "name": "...", "qty": 1, "price": 29.99}]
    total_amount = Column(Float, nullable=False)
    currency = Column(String, default="USD")
    
    # Shipping
    shipping_address = Column(JSON, nullable=True)
    
    # Payment
    stripe_payment_intent_id = Column(String, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="orders")