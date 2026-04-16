from fastapi import APIRouter, Depends, Header, HTTPException, Query
from sqlalchemy.orm import Session
from datetime import datetime
from decimal import Decimal
from typing import Optional
import logging

from src.database import get_db
from src.middleware.auth import get_current_user
from src.models.payment import Payment
from src.models.user import User

logger = logging.getLogger(__name__)

router = APIRouter()

_processed_idempotency_keys: dict[str, dict] = {}


@router.post("/fraud/check")
async def check_fraud(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    idempotency_key: Optional[str] = Header(None, alias="Idempotency-Key"),
):
    """Run basic fraud checks against a payment."""

    if idempotency_key and idempotency_key in _processed_idempotency_keys:
        return _processed_idempotency_keys[idempotency_key]

    payment = db.query(Payment).filter(Payment.id == payment_id).first()

    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")

    logger.debug("Running fraud check for payment_id=%d", payment_id)

    fraud_score = Decimal("0.0")
    amount = Decimal(str(payment.amount))

    if amount > Decimal("10000.00"):
        fraud_score += Decimal("0.4")
    if amount > Decimal("50000.00"):
        fraud_score += Decimal("0.3")

    is_fraudulent = fraud_score >= Decimal("0.7")

    if is_fraudulent:
        payment.status = "flagged"
        db.commit()

        logger.info("Fraud alert created for payment_id=%d, score=%s", payment_id, fraud_score)

    response = {
        "payment_id": payment_id,
        "fraud_score": float(fraud_score),
        "is_fraudulent": is_fraudulent,
        "checked_at": str(datetime.utcnow()),
    }

    if idempotency_key:
        _processed_idempotency_keys[idempotency_key] = response

    return response


@router.get("/fraud/alerts")
async def list_fraud_alerts(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    page: int = Query(1, ge=1, description="Page number"),
    per_page: int = Query(50, ge=1, le=100, description="Items per page"),
):
    """List recent fraud alerts with pagination."""

    query = db.query(Payment).filter(Payment.status == "flagged")
    total = query.count()

    flagged = (
        query
        .order_by(Payment.updated_at.desc())
        .offset((page - 1) * per_page)
        .limit(per_page)
        .all()
    )

    alerts = []
    for payment in flagged:
        logger.debug("Processing alert for payment_id=%d", payment.id)

        alerts.append({
            "payment_id": payment.id,
            "merchant_id": payment.merchant_id,
            "amount": str(Decimal(str(payment.amount))),
            "currency": payment.currency,
            "flagged_at": str(payment.updated_at),
        })

    return {"alerts": alerts, "total": total, "page": page, "per_page": per_page}
