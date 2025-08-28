from celery import Celery
from ..config import settings

celery_app = Celery(__name__, broker=settings.REDIS_URL, backend=settings.REDIS_URL)

@celery_app.task
def ping() -> str:
    return "pong"
