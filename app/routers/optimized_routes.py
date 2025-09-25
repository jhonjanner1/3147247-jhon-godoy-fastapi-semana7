from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from typing import List, Optional
from sqlalchemy.orm import Session
from app.db import get_db, init_db
from app.models.models import Product
import asyncio, json

router = APIRouter(prefix="/api")

class ProductIn(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    sku: Optional[str] = None

class ProductOut(BaseModel):
    id: int
    name: str
    description: Optional[str]
    price: float
    sku: Optional[str]

# naive caching wrapper via dependency injection
async def get_cache():
    from app.cache.cache_strategies import UnifiedCache
    from app.cache.redis_config import get_redis_pool, REDIS_URL
    redis_pool = None
    if REDIS_URL:
        try:
            redis_pool = await get_redis_pool()
        except Exception:
            redis_pool = None
    return UnifiedCache(redis_pool)

@router.get("/products", response_model=List[ProductOut])
async def list_products(q: Optional[str] = Query(None), limit: int = 50, db: Session = Depends(get_db), cache = Depends(get_cache)):
    cache_key = f"products:q={q}:limit={limit}"
    cached = await cache.get(cache_key)
    if cached:
        return cached
    query = db.query(Product).limit(limit)
    if q:
        query = query.filter(Product.name.ilike(f"%{q}%"))
    results = query.all()
    out = [ProductOut.from_orm(r) for r in results]
    await cache.set(cache_key, [o.dict() for o in out], ttl=30)
    return out

@router.get("/products/{product_id}", response_model=ProductOut)
async def get_product(product_id: int, db: Session = Depends(get_db), cache = Depends(get_cache)):
    cache_key = f"product:{product_id}"
    cached = await cache.get(cache_key)
    if cached:
        return ProductOut(**cached)
    prod = db.query(Product).filter(Product.id == product_id).first()
    if not prod:
        raise HTTPException(status_code=404, detail="Product not found")
    out = ProductOut.from_orm(prod)
    await cache.set(cache_key, out.dict(), ttl=60)
    return out

@router.post("/products", response_model=ProductOut, status_code=201)
async def create_product(payload: ProductIn, db: Session = Depends(get_db)):
    p = Product(name=payload.name, description=payload.description, price=payload.price, sku=payload.sku)
    db.add(p); db.commit(); db.refresh(p)
    return ProductOut.from_orm(p)
