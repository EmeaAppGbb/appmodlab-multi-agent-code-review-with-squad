from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging

from src.api import payments, webhooks, merchants, reports, fraud
from src.middleware.auth import AuthMiddleware
from src.middleware.audit import AuditMiddleware

# ISSUE: Logging configured with DEBUG level in production
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="PayStream API",
    version="1.0.0",
    description="Payment processing API for PayStream"
)

# ISSUE: CORS allows all origins - security risk
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(AuthMiddleware)
app.add_middleware(AuditMiddleware)

# Include routers
app.include_router(payments.router, prefix="/api", tags=["payments"])
app.include_router(webhooks.router, prefix="/api", tags=["webhooks"])
app.include_router(merchants.router, prefix="/api", tags=["merchants"])
app.include_router(reports.router, prefix="/api", tags=["reports"])
app.include_router(fraud.router, prefix="/api", tags=["fraud"])


@app.get("/")
async def root():
    return {"message": "PayStream API v1.0.0"}


@app.get("/health")
async def health_check():
    # ISSUE: Health check doesn't verify dependencies (DB, Redis, Stripe)
    return {"status": "ok"}


# ISSUE: Generic exception handler exposes internal errors
@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "error": str(exc),  # ISSUE: Exposing error details
            "type": type(exc).__name__
        }
    )
