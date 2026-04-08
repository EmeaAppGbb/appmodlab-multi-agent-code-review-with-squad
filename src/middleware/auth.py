from fastapi import Request, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from starlette.middleware.base import BaseHTTPMiddleware
from jose import jwt, JWTError
from datetime import datetime, timedelta
from sqlalchemy.orm import Session

from src.config import settings
from src.database import get_db
from src.models.user import User

security = HTTPBearer()


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # ISSUE: No rate limiting on auth attempts
        
        # Skip auth for public endpoints
        if request.url.path in ["/", "/health", "/docs", "/openapi.json"]:
            return await call_next(request)
        
        # ISSUE: Authentication middleware but doesn't actually validate tokens here
        response = await call_next(request)
        return response


def create_access_token(user_id: int) -> str:
    # ISSUE: Token expiration too long (30 days)
    expire = datetime.utcnow() + timedelta(days=30)
    
    payload = {
        "user_id": user_id,
        "exp": expire
    }
    
    # ISSUE: Using HS256 instead of RS256 for production
    token = jwt.encode(payload, settings.JWT_SECRET, algorithm="HS256")
    return token


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    token = credentials.credentials
    
    try:
        # ISSUE: No token blacklist check for logged out users
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=["HS256"])
        user_id = payload.get("user_id")
        
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        
    except JWTError as e:
        # ISSUE: Exposing JWT error details
        raise HTTPException(status_code=401, detail=f"Token error: {str(e)}")
    
    user = db.query(User).filter(User.id == user_id).first()
    
    if user is None:
        raise HTTPException(status_code=401, detail="User not found")
    
    # ISSUE: No check if user is active/enabled
    return user


def require_admin(current_user: User = Depends(get_current_user)) -> User:
    if not current_user.is_admin:
        # ISSUE: Generic error message - should be 403 Forbidden
        raise HTTPException(status_code=401, detail="Admin access required")
    return current_user
