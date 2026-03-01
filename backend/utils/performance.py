"""
Performance Optimization Utilities
Caching, rate limiting, and performance monitoring
"""
from functools import wraps
from typing import Callable, Any, Dict, Optional
import time
from datetime import datetime, timedelta
from collections import defaultdict
import hashlib

from utils.logger import get_logger

logger = get_logger(__name__)


class SimpleCache:
    """
    Simple in-memory cache with TTL
    
    Example:
        >>> cache = SimpleCache(ttl=300)
        >>> cache.set('key', 'value')
        >>> cache.get('key')
        'value'
    """
    
    def __init__(self, ttl: int = 300):
        """
        Initialize cache
        
        Args:
            ttl: Time to live in seconds (default: 300)
        """
        self.cache: Dict[str, tuple] = {}
        self.ttl = ttl
    
    def _is_expired(self, timestamp: float) -> bool:
        """Check if cache entry is expired"""
        return time.time() - timestamp > self.ttl
    
    def get(self, key: str) -> Optional[Any]:
        """
        Get value from cache
        
        Args:
            key: Cache key
            
        Returns:
            Cached value or None if expired/not found
        """
        if key in self.cache:
            value, timestamp = self.cache[key]
            if not self._is_expired(timestamp):
                logger.debug(f"Cache hit: {key}")
                return value
            else:
                logger.debug(f"Cache expired: {key}")
                del self.cache[key]
        
        logger.debug(f"Cache miss: {key}")
        return None
    
    def set(self, key: str, value: Any) -> None:
        """
        Set value in cache
        
        Args:
            key: Cache key
            value: Value to cache
        """
        self.cache[key] = (value, time.time())
        logger.debug(f"Cache set: {key}")
    
    def clear(self) -> None:
        """Clear all cache entries"""
        self.cache.clear()
        logger.info("Cache cleared")
    
    def size(self) -> int:
        """Get cache size"""
        return len(self.cache)


class RateLimiter:
    """
    Simple rate limiter
    
    Example:
        >>> limiter = RateLimiter(max_requests=60, window=60)
        >>> if limiter.allow('client_ip'):
        ...     # Process request
    """
    
    def __init__(self, max_requests: int = 60, window: int = 60):
        """
        Initialize rate limiter
        
        Args:
            max_requests: Maximum requests allowed
            window: Time window in seconds
        """
        self.max_requests = max_requests
        self.window = window
        self.requests: Dict[str, list] = defaultdict(list)
    
    def allow(self, identifier: str) -> bool:
        """
        Check if request is allowed
        
        Args:
            identifier: Client identifier (e.g., IP address)
            
        Returns:
            True if request is allowed
        """
        now = time.time()
        cutoff = now - self.window
        
        # Remove old entries
        self.requests[identifier] = [
            req_time for req_time in self.requests[identifier]
            if req_time > cutoff
        ]
        
        # Check limit
        if len(self.requests[identifier]) < self.max_requests:
            self.requests[identifier].append(now)
            return True
        
        logger.warning(f"Rate limit exceeded for: {identifier}")
        return False
    
    def reset(self, identifier: str) -> None:
        """Reset rate limit for identifier"""
        if identifier in self.requests:
            del self.requests[identifier]


def cached(ttl: int = 300):
    """
    Decorator for caching function results
    
    Args:
        ttl: Cache TTL in seconds
        
    Example:
        >>> @cached(ttl=60)
        ... def expensive_operation(x):
        ...     return x * 2
    """
    cache = SimpleCache(ttl=ttl)
    
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            # Generate cache key
            key_parts = [func.__name__]
            key_parts.extend(str(arg) for arg in args)
            key_parts.extend(f"{k}={v}" for k, v in sorted(kwargs.items()))
            cache_key = hashlib.md5('|'.join(key_parts).encode()).hexdigest()
            
            # Check cache
            result = cache.get(cache_key)
            if result is not None:
                return result
            
            # Execute function
            result = func(*args, **kwargs)
            cache.set(cache_key, result)
            
            return result
        
        return wrapper
    
    return decorator


def timed(func: Callable) -> Callable:
    """
    Decorator to measure function execution time
    
    Example:
        >>> @timed
        ... def slow_function():
        ...     time.sleep(1)
    """
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        
        logger.info(f"{func.__name__} executed in {elapsed:.3f}s")
        
        return result
    
    return wrapper


# Global instances
scan_cache = SimpleCache(ttl=300)  # 5 minutes
rate_limiter = RateLimiter(max_requests=60, window=60)  # 60 req/min
