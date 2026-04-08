from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from src.models.payment import Payment


class FraudDetectionService:
    def __init__(self, db: Session):
        self.db = db
    
    def check_payment(self, merchant_id: int, amount: float, customer_email: str) -> dict:
        # ISSUE: Very basic fraud detection - production needs ML models
        
        risk_score = 0
        flags = []
        
        # Check for high amount
        if amount > 10000:
            risk_score += 30
            flags.append("high_amount")
        
        # Check recent payment velocity
        # ISSUE: N+1 query and inefficient date filtering
        recent_payments = self.db.query(Payment).filter(
            Payment.customer_email == customer_email,
            Payment.created_at > datetime.utcnow() - timedelta(hours=24)
        ).all()
        
        if len(recent_payments) > 5:
            risk_score += 40
            flags.append("high_velocity")
        
        # ISSUE: No check for suspicious patterns like:
        # - Multiple failed attempts
        # - Mismatched billing/shipping
        # - VPN/proxy usage
        # - Device fingerprinting
        
        return {
            "risk_score": risk_score,
            "flags": flags,
            "should_block": risk_score > 70
        }
