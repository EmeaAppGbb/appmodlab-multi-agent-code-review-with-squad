from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.database import get_db
from src.schemas.merchant import MerchantResponse
from src.models.merchant import Merchant
from src.middleware.auth import get_current_user
from src.models.user import User

router = APIRouter()


@router.get("/merchants/{merchant_id}", response_model=MerchantResponse)
async def get_merchant(
    merchant_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # ISSUE: SQL injection vulnerability via string interpolation
    query = f"SELECT * FROM merchants WHERE id = {merchant_id}"
    result = db.execute(query).fetchone()
    
    if not result:
        raise HTTPException(status_code=404, detail="Merchant not found")
    
    # ISSUE: Exposing sensitive data (api_key) in response
    return result


@router.get("/merchants/{merchant_id}/stats")
async def get_merchant_stats(
    merchant_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # ISSUE: No authorization - any user can view any merchant's stats
    merchant = db.query(Merchant).filter(Merchant.id == merchant_id).first()
    
    if not merchant:
        raise HTTPException(status_code=404, detail="Merchant not found")
    
    # ISSUE: N+1 query - iterating over payments without eager loading
    total_revenue = 0
    payment_count = 0
    for payment in merchant.payments:
        if payment.status == "succeeded":
            total_revenue += payment.amount
            payment_count += 1
    
    return {
        "merchant_id": merchant_id,
        "total_revenue": total_revenue,
        "payment_count": payment_count
    }
