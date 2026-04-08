from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class MerchantResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    stripe_account_id: Optional[str]
    is_active: bool
    created_at: datetime
    
    # ISSUE: Exposing api_key in response
    api_key: Optional[str] = None
    
    class Config:
        from_attributes = True
