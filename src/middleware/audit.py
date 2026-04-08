from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
import logging
import time

logger = logging.getLogger(__name__)


class AuditMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        
        # ISSUE: Logging sensitive data in audit logs
        logger.info(f"Request: {request.method} {request.url} - Body: {await request.body()}")
        
        response = await call_next(request)
        
        duration = time.time() - start_time
        
        # ISSUE: No structured logging - difficult to query
        logger.info(f"Response: {response.status_code} - Duration: {duration:.3f}s")
        
        # ISSUE: Audit logs not persisted to database or external system
        # ISSUE: No PII masking in logs
        
        return response
