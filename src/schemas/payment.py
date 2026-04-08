from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class PaymentCreate(BaseModel):
    merchant_id: int
    amount: float  # ISSUE: Should use Decimal for currency
    currency: str  # ISSUE: No validation for ISO currency codes
    customer_email: EmailStr
    description: Optional[str] = None


class PaymentResponse(BaseModel):
    id: int
    merchant_id: int
    amount: float
    currency: str
    status: str
    stripe_payment_intent_id: Optional[str]
    customer_email: str
    created_at: datetime
    
    class Config:
        from_attributes = True
