"""FastAPI application."""

from fastapi import FastAPI, Query
from pydantic import BaseModel

from shared.cache import get_cache

app = FastAPI(title="Data API", version="0.1.0")


class DataResponse(BaseModel):
    key: str
    value: str
    cached: bool


@app.get("/health")
async def health():
    cache = get_cache()
    return {"status": "healthy", "redis": cache.ping()}


@app.get("/data/{key}", response_model=DataResponse)
async def get_data(key: str, use_cache: bool = Query(default=True)):
    cache = get_cache()
    cache_key = f"data:{key}"

    if use_cache:
        cached = cache.get(cache_key)
        if cached:
            return DataResponse(key=key, value=cached, cached=True)

    value = f"value_for_{key}"

    if use_cache:
        cache.set(cache_key, value, expire=300)

    return DataResponse(key=key, value=value, cached=False)


@app.post("/data/{key}")
async def set_data(key: str, value: str, expire: int = Query(default=None)):
    cache = get_cache()
    cache.set(f"data:{key}", value, expire=expire)
    return {"status": "ok", "key": key}


@app.delete("/data/{key}")
async def delete_data(key: str):
    cache = get_cache()
    cache.delete(f"data:{key}")
    return {"status": "ok", "key": key}