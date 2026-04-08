from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime

from src.database import Base


class Transaction(Base):
    __tablename__ = "transactions"
    
    id = Column(Integer, primary_key=True, index=True)
    payment_id = Column(Integer, ForeignKey("payments.id"))  # ISSUE: No index
    type = Column(String(50))  # charge, refund, dispute
    amount = Column(Float)  # ISSUE: Float for currency
    status = Column(String(20))
    stripe_transaction_id = Column(String(255))
    metadata = Column(Text)  # ISSUE: Storing JSON as text, no validation
    created_at = Column(DateTime, default=datetime.utcnow)
    
    payment = relationship("Payment", back_populates="transactions")
