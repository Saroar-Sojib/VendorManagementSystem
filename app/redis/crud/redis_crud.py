from app.redis.connection.redis_conn import get_redis


async def set_key(key: str, value: str, expire: int = 3600):
    redis = await get_redis()
    await redis.set(key, value, ex=expire)


async def get_key(key: str):
    redis = await get_redis()
    return await redis.get(key)


async def delete_key(key: str):
    redis = await get_redis()
    await redis.delete(key)
