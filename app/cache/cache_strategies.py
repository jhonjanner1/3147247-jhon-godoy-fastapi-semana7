from functools import lru_cache
import asyncio, json, time

class InMemoryCache:
    def __init__(self):
        self._cache = {}
    async def get(self, key):
        entry = self._cache.get(key)
        if not entry: return None
        value, expires = entry
        if expires and time.time() > expires:
            del self._cache[key]
            return None
        return value
    async def set(self, key, value, ttl=None):
        expires = time.time() + ttl if ttl else None
        self._cache[key] = (value, expires)
    async def clear(self):
        self._cache.clear()

# simple wrapper that tries redis pool if provided
class UnifiedCache:
    def __init__(self, redis_pool=None):
        self.redis = redis_pool
        self.mem = InMemoryCache()
    async def get(self, key):
        if self.redis:
            v = await self.redis.get(key)
            return json.loads(v) if v else None
        return await self.mem.get(key)
    async def set(self, key, value, ttl=None):
        if self.redis:
            import json
            if ttl:
                await self.redis.set(key, json.dumps(value), ex=ttl)
            else:
                await self.redis.set(key, json.dumps(value))
        else:
            await self.mem.set(key, value, ttl)
