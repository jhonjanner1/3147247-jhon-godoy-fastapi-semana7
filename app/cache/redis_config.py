import os
from typing import Optional

REDIS_URL = os.getenv("REDIS_URL", "")

async def get_redis_pool():
    if not REDIS_URL:
        return None
    import aioredis
    return await aioredis.from_url(REDIS_URL, decode_responses=True)