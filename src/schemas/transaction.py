from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class TransactionResponse(BaseModel):
    id: int
    payment_id: int
    type: str
    amount: float
    status: str
    stripe_transaction_id: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True
