from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response, JSONResponse
import time, asyncio

class SimpleRateLimiter(BaseHTTPMiddleware):
    def __init__(self, app, calls: int = 20, period: int = 60):
        super().__init__(app)
        self.calls = calls
        self.period = period
        self.storage = {}  # key: [timestamps]

    async def dispatch(self, request: Request, call_next):
        key = request.client.host if request.client else "anon"
        now = time.time()
        window = now - self.period
        timestamps = self.storage.get(key, [])
        timestamps = [t for t in timestamps if t > window]
        if len(timestamps) >= self.calls:
            return JSONResponse({"detail":"rate limit exceeded"}, status_code=429)
        timestamps.append(now)
        self.storage[key] = timestamps
        response = await call_next(request)
        return response
