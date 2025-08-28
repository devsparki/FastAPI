from typing import Any, Optional
from ..config import settings

try:
    import redis
    redis_client = redis.Redis.from_url(settings.REDIS_URL, decode_responses=True)
except Exception:  # Redis not available during tests/dev
    redis = None
    redis_client = None

def get(key: str) -> Optional[str]:
    if redis_client:
        return redis_client.get(key)
    return None

def set(key: str, value: str, ex: int = 60) -> None:
    if redis_client:
        redis_client.set(key, value, ex=ex)
