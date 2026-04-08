from sqlalchemy.orm import Session
import stripe
from typing import Optional, List

from src.config import settings
from src.models.payment import Payment
from src.models.transaction import Transaction
from src.schemas.payment import PaymentCreate

stripe.api_key = settings.STRIPE_SECRET_KEY


class PaymentService:
    def __init__(self, db: Session):
        self.db = db
    
    async def create_payment(self, payment_data: PaymentCreate) -> Payment:
        # ISSUE: No fraud detection before creating payment
        # ISSUE: No validation of merchant_id existence
        
        # Create Stripe PaymentIntent
        try:
            intent = stripe.PaymentIntent.create(
                amount=int(payment_data.amount * 100),  # ISSUE: Float multiplication precision
                currency=payment_data.currency,
                receipt_email=payment_data.customer_email,
                metadata={"merchant_id": payment_data.merchant_id}
            )
        except stripe.error.StripeError as e:
            # ISSUE: Exposing Stripe error details
            raise ValueError(f"Stripe error: {str(e)}")
        
        # Create payment record
        payment = Payment(
            merchant_id=payment_data.merchant_id,
            amount=payment_data.amount,
            currency=payment_data.currency,
            status="pending",
            stripe_payment_intent_id=intent.id,
            customer_email=payment_data.customer_email
        )
        
        self.db.add(payment)
        self.db.commit()
        # ISSUE: No refresh after commit
        
        return payment
    
    def get_payment(self, payment_id: int) -> Optional[Payment]:
        # ISSUE: No error handling for database errors
        return self.db.query(Payment).filter(Payment.id == payment_id).first()
    
    def list_payments(self, merchant_id: Optional[int] = None) -> List[Payment]:
        query = self.db.query(Payment)
        
        if merchant_id:
            query = query.filter(Payment.merchant_id == merchant_id)
        
        # ISSUE: No limit - unbounded query
        # ISSUE: N+1 problem when accessing related merchant data
        return query.all()
    
    async def refund_payment(self, payment_id: int, amount: Optional[float] = None):
        payment = self.get_payment(payment_id)
        
        if not payment:
            raise ValueError("Payment not found")
        
        if payment.status != "succeeded":
            # ISSUE: No check for already refunded payments
            raise ValueError("Cannot refund payment that hasn't succeeded")
        
        # ISSUE: No validation that refund amount <= original amount
        refund_amount = amount if amount else payment.amount
        
        try:
            refund = stripe.Refund.create(
                payment_intent=payment.stripe_payment_intent_id,
                amount=int(refund_amount * 100)
            )
        except stripe.error.StripeError as e:
            raise ValueError(f"Refund failed: {str(e)}")
        
        # Create transaction record
        transaction = Transaction(
            payment_id=payment.id,
            type="refund",
            amount=refund_amount,
            status="succeeded",
            stripe_transaction_id=refund.id
        )
        
        self.db.add(transaction)
        # ISSUE: Not updating payment status
        self.db.commit()
        
        return {"status": "refunded", "amount": refund_amount}
