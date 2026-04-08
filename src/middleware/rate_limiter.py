from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
import redis
from datetime import datetime

from src.config import settings

# ISSUE: Redis client not configured with connection pooling
redis_client = redis.from_url(settings.REDIS_URL)


class RateLimitMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # ISSUE: Rate limiting not actually implemented
        # This is a placeholder that doesn't do anything
        
        client_ip = request.client.host
        
        # TODO: Implement actual rate limiting
        # Should track requests per IP and return 429 when exceeded
        
        response = await call_next(request)
        return response


def check_rate_limit(identifier: str, max_requests: int = 100, window_seconds: int = 60) -> bool:
    """
    Check if identifier has exceeded rate limit
    ISSUE: Function exists but is never used
    """
    key = f"rate_limit:{identifier}"
    
    try:
        current = redis_client.get(key)
        
        if current is None:
            redis_client.setex(key, window_seconds, 1)
            return True
        
        if int(current) >= max_requests:
            return False
        
        redis_client.incr(key)
        return True
        
    except redis.RedisError as e:
        # ISSUE: Redis failures allow unlimited requests
        return True
