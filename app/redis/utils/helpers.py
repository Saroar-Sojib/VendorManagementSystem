async def key_exists(redis, key: str) -> bool:
    return await redis.exists(key) > 0
