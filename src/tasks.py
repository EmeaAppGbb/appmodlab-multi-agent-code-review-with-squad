from celery import Celery
from src.config import settings

# ISSUE: Celery not properly configured
celery_app = Celery(
    "paystream",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL
)


@celery_app.task
def process_payment_webhook(event_data: dict):
    # ISSUE: Task doesn't actually process the webhook
    # ISSUE: No retry mechanism
    # ISSUE: No error handling
    pass


@celery_app.task
def send_daily_report():
    # ISSUE: Not implemented
    pass
