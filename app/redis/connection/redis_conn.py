import aioredis

from app.core.config import settings

redis_client = None


async def get_redis() -> aioredis.Redis:
    global redis_client

    if not redis_client:
        redis_client = await aioredis.from_url(
            f"redis://{settings.REDIS_HOST}:{settings.REDIS_PORT}/{settings.REDIS_DB}",
            password=settings.REDIS_PASSWORD,
            decode_responses=True
        )

    return redis_client
