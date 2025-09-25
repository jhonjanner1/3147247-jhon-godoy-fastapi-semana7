from fastapi import FastAPI
from app.routers.optimized_routes import router as optimized_router
from app.db import init_db
from app.middleware.rate_limiter import SimpleRateLimiter
from app.middleware.logging import RequestLoggingMiddleware
import logging, os

logging.basicConfig(level=logging.INFO)
app = FastAPI(title="Tienda Tech Innovación - API Optimizada")

# initialize DB on startup
@app.on_event("startup")
async def startup():
    init_db()

# middlewares
app.add_middleware(RequestLoggingMiddleware)
app.add_middleware(SimpleRateLimiter, calls=int(os.getenv("RATE_LIMIT_CALLS", 20)), period=int(os.getenv("RATE_LIMIT_PERIOD", 60)))

app.include_router(optimized_router)

@app.get("/health")
async def health():
    return {"status":"ok"}