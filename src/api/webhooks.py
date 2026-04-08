from fastapi import APIRouter, Request, HTTPException, Header
from sqlalchemy.orm import Session
import stripe
import logging

from src.database import get_db
from src.config import settings
from src.services.payment_service import PaymentService

router = APIRouter()
logger = logging.getLogger(__name__)

stripe.api_key = settings.STRIPE_SECRET_KEY


@router.post("/webhooks/stripe")
async def stripe_webhook(
    request: Request,
    stripe_signature: str = Header(None)
):
    # ISSUE: Webhook signature verification is optional
    payload = await request.body()
    
    try:
        if stripe_signature and settings.WEBHOOK_SECRET:
            event = stripe.Webhook.construct_event(
                payload, stripe_signature, settings.WEBHOOK_SECRET
            )
        else:
            # ISSUE: Accepting webhooks without verification
            import json
            event = json.loads(payload)
            logger.warning("Processing webhook without signature verification")
    
    except Exception as e:
        # ISSUE: Generic exception handling
        logger.error(f"Webhook error: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    
    # ISSUE: Synchronous processing of webhooks - should be async
    # ISSUE: No database session management
    if event["type"] == "payment_intent.succeeded":
        payment_intent = event["data"]["object"]
        # ISSUE: SQL injection vulnerability
        from src.database import engine
        query = f"UPDATE payments SET status = 'succeeded' WHERE stripe_payment_intent_id = '{payment_intent['id']}'"
        with engine.connect() as conn:
            conn.execute(query)
            conn.commit()
    
    elif event["type"] == "payment_intent.payment_failed":
        payment_intent = event["data"]["object"]
        logger.info(f"Payment failed: {payment_intent['id']}")
        # ISSUE: No actual processing of failed payment
    
    # ISSUE: No handling for other webhook types
    return {"status": "ok"}
