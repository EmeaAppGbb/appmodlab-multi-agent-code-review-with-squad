from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List

from src.database import get_db
from src.schemas.payment import PaymentCreate, PaymentResponse
from src.services.payment_service import PaymentService
from src.middleware.auth import get_current_user
from src.models.user import User

router = APIRouter()


# ISSUE: No rate limiting on payment creation
@router.post("/payments", response_model=PaymentResponse)
async def create_payment(
    payment: PaymentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = PaymentService(db)
    try:
        result = await service.create_payment(payment)
        return result
    except ValueError as e:
        # ISSUE: Inconsistent error response format
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        # ISSUE: Exposing internal errors
        raise HTTPException(status_code=500, detail=f"Internal error: {str(e)}")


@router.get("/payments/{payment_id}", response_model=PaymentResponse)
async def get_payment(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = PaymentService(db)
    payment = service.get_payment(payment_id)
    
    if not payment:
        # ISSUE: Different error format than create_payment
        return {"error": "Payment not found"}
    
    # ISSUE: No authorization check - any user can view any payment
    return payment


# ISSUE: No pagination - unbounded query
@router.get("/payments", response_model=List[PaymentResponse])
async def list_payments(
    merchant_id: int = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = PaymentService(db)
    # ISSUE: N+1 query problem when fetching all payments
    payments = service.list_payments(merchant_id)
    return payments


@router.post("/payments/{payment_id}/refund")
async def refund_payment(
    payment_id: int,
    amount: float = None,  # ISSUE: No validation on refund amount
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = PaymentService(db)
    
    # ISSUE: No idempotency key for refunds
    result = await service.refund_payment(payment_id, amount)
    
    # ISSUE: Returns different structure than other endpoints
    return result
