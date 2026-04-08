from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

from src.database import Base


class Payment(Base):
    __tablename__ = "payments"
    
    # ISSUE: No index on frequently queried columns
    id = Column(Integer, primary_key=True, index=True)
    merchant_id = Column(Integer, ForeignKey("merchants.id"))  # ISSUE: No index
    amount = Column(Float)  # ISSUE: Float for currency - precision issues
    currency = Column(String(3))
    status = Column(String(20))
    stripe_payment_intent_id = Column(String(255))
    customer_email = Column(String(255))  # ISSUE: No email validation at DB level
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # ISSUE: Eager loading not configured - N+1 risk
    merchant = relationship("Merchant", back_populates="payments")
    transactions = relationship("Transaction", back_populates="payment")
