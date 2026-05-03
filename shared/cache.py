"""Redis cache and settings."""

import os
import json
from typing import Any, Optional

import redis
from pydantic import BaseModel


class Settings(BaseModel):
    """Application settings."""
    redis_host: str = os.getenv("REDIS_HOST", "redis")
    redis_port: int = int(os.getenv("REDIS_PORT", "6379"))
    redis_db: int = int(os.getenv("REDIS_DB", "0"))
    cache_ttl: int = int(os.getenv("CACHE_TTL", "300"))


class Cache:
    """Simple Redis cache wrapper."""

    def __init__(self, host: str = "localhost", port: int = 6379, db: int = 0):
        self._client: Optional[redis.Redis] = None
        self.host = host
        self.port = port
        self.db = db

    @property
    def client(self) -> redis.Redis:
        if self._client is None:
            self._client = redis.Redis(
                host=self.host, port=self.port, db=self.db,
                decode_responses=True
            )
        return self._client

    def get(self, key: str) -> Optional[Any]:
        try:
            val = self.client.get(key)
            return json.loads(val) if val else None
        except (redis.ConnectionError, json.JSONDecodeError):
            return None

    def set(self, key: str, value: Any, expire: Optional[int] = None) -> bool:
        try:
            serialized = json.dumps(value)
            if expire:
                return self.client.setex(key, expire, serialized)
            return self.client.set(key, serialized)
        except (redis.ConnectionError, TypeError):
            return False

    def delete(self, key: str) -> bool:
        try:
            return bool(self.client.delete(key))
        except redis.ConnectionError:
            return False

    def ping(self) -> bool:
        try:
            return self.client.ping()
        except redis.ConnectionError:
            return False


# Default cache instance
_cache: Optional[Cache] = None


def get_cache() -> Cache:
    """Get cached Redis client."""
    global _cache
    if _cache is None:
        settings = Settings()
        _cache = Cache(settings.redis_host, settings.redis_port, settings.redis_db)
    return _cache