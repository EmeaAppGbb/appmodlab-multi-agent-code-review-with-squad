import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)


class NotificationService:
    
    def send_payment_confirmation(self, email: str, payment_data: Dict[str, Any]):
        # ISSUE: Synchronous email sending - blocks request
        # ISSUE: No actual email provider integration
        # ISSUE: No retry mechanism
        logger.info(f"Sending payment confirmation to {email}")
        
        # Simulate sending email
        # In production, this would call SendGrid, SES, etc.
        return {"status": "sent"}
    
    def send_refund_notification(self, email: str, refund_data: Dict[str, Any]):
        # ISSUE: Same issues as payment confirmation
        logger.info(f"Sending refund notification to {email}")
        return {"status": "sent"}
    
    def send_fraud_alert(self, merchant_id: int, payment_data: Dict[str, Any]):
        # ISSUE: Critical alerts should have guaranteed delivery
        # ISSUE: No escalation mechanism
        logger.warning(f"Fraud alert for merchant {merchant_id}")
        return {"status": "sent"}
