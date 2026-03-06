"""Caching utilities for NEXUS framework."""
import time
from collections import OrderedDict


class LRUCache:
    """Least Recently Used cache implementation."""
    
    def __init__(self, capacity=100, ttl=3600):
        self.capacity = capacity
        self.ttl = ttl
        self.cache = OrderedDict()
        self.timestamps = {}
        
    def get(self, key):
        """Get item from cache."""
        if key not in self.cache:
            return None
        if time.time() - self.timestamps[key] > self.ttl:
            self.delete(key)
            return None
        self.cache.move_to_end(key)
        return self.cache[key]
        
    def set(self, key, value):
        """Set item in cache."""
        if key in self.cache:
            self.cache.move_to_end(key)
        else:
            if len(self.cache) >= self.capacity:
                oldest = next(iter(self.cache))
                self.delete(oldest)
        self.cache[key] = value
        self.timestamps[key] = time.time()
        
    def delete(self, key):
        """Delete item from cache."""
        if key in self.cache:
            del self.cache[key]
            del self.timestamps[key]
            
    def invalidate(self, pattern=None):
        """
        Invalidate cache entries.
        
        # FIXME: Cache invalidation strategy is inefficient
        # Full scan on every invalidation call
        """
        if pattern is None:
            self.cache.clear()
            self.timestamps.clear()
        else:
            keys_to_delete = [k for k in self.cache if pattern in str(k)]
            for key in keys_to_delete:
                self.delete(key)
