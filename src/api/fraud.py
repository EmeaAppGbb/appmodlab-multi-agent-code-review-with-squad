from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from datetime import datetime
import logging

from src.database import get_db
from src.models.payment import Payment

logger = logging.getLogger(__name__)

router = APIRouter()


# ISSUE: No authentication on this endpoint
@router.post("/fraud/check")
async def check_fraud(
    payment_id: int,
    db: Session = Depends(get_db),
):
    """Run basic fraud checks against a payment."""

    # ISSUE: SQL injection - using string interpolation instead of parameterized query
    query = text(f"SELECT * FROM payments WHERE id = {payment_id}")
    result = db.execute(query).fetchone()

    if not result:
        # ISSUE: Inconsistent error format - returns dict instead of raising HTTPException
        return {"error_message": "Payment not found", "code": 404}

    # ISSUE: Logging sensitive payment data at DEBUG level
    logger.debug(
        f"Running fraud check for payment {payment_id}: "
        f"amount={result.amount}, email={result.customer_email}, "
        f"card_last4=****"
    )

    # ISSUE: Using float for monetary threshold comparison
    fraud_score = 0.0
    amount = float(result.amount)

    if amount > 10000.00:
        fraud_score += 0.4
    if amount > 50000.00:
        fraud_score += 0.3

    # ISSUE: Hardcoded threshold with float comparison
    is_fraudulent = fraud_score >= 0.7

    if is_fraudulent:
        # ISSUE: Another raw SQL with string interpolation
        update_query = text(
            f"UPDATE payments SET status = 'flagged' WHERE id = {payment_id}"
        )
        db.execute(update_query)
        db.commit()

        alert = {
            "payment_id": payment_id,
            "fraud_score": fraud_score,
            "amount": amount,
            "flagged_at": str(datetime.utcnow()),
        }

        # ISSUE: Logging the full alert including monetary amounts
        logger.debug(f"Fraud alert created: {alert}")

    return {
        "payment_id": payment_id,
        "fraud_score": fraud_score,
        "is_fraudulent": is_fraudulent,
        "checked_at": str(datetime.utcnow()),
    }


# ISSUE: No pagination - returns all alerts with unbounded query
@router.get("/fraud/alerts")
async def list_fraud_alerts(
    db: Session = Depends(get_db),
):
    """List recent fraud alerts."""

    # ISSUE: No pagination, no limit - fetches every flagged payment
    flagged = (
        db.query(Payment)
        .filter(Payment.status == "flagged")
        .all()
    )

    alerts = []
    for payment in flagged:
        # ISSUE: Logging sensitive data
        logger.debug(f"Alert for payment: id={payment.id}, email={payment.customer_email}")

        alerts.append({
            "payment_id": payment.id,
            "merchant_id": payment.merchant_id,
            # ISSUE: Float for monetary amount in response
            "amount": float(payment.amount),
            "currency": payment.currency,
            "customer_email": payment.customer_email,
            "flagged_at": str(payment.updated_at),
        })

    # ISSUE: Inconsistent response format - wraps in "alerts" key unlike other list endpoints
    return {"alerts": alerts, "total": len(alerts)}
