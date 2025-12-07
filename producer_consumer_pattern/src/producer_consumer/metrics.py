"""
Thread-safe metrics collection for monitoring
"""
import threading
from dataclasses import dataclass, field
from typing import Dict, Any


@dataclass
class Metrics:
    """Thread-safe metrics for monitoring producer-consumer systems"""
    produced: int = 0
    consumed: int = 0
    errors: int = 0
    max_queue_size: int = 0
    _lock: threading.Lock = field(default_factory=threading.Lock, repr=False)
    
    def increment_produced(self):
        """Thread-safe increment of produced counter"""
        with self._lock:
            self.produced += 1
    
    def increment_consumed(self):
        """Thread-safe increment of consumed counter"""
        with self._lock:
            self.consumed += 1
    
    def increment_errors(self):
        """Thread-safe increment of error counter"""
        with self._lock:
            self.errors += 1
    
    def update_max_queue_size(self, size: int):
        """Thread-safe update of maximum observed queue size"""
        with self._lock:
            if size > self.max_queue_size:
                self.max_queue_size = size
    
    def get_stats(self) -> Dict[str, Any]:
        """Get a snapshot of all metrics"""
        with self._lock:
            return {
                'produced': self.produced,
                'consumed': self.consumed,
                'errors': self.errors,
                'max_queue_size': self.max_queue_size
            }
    
    def reset(self):
        """Reset all metrics to zero"""
        with self._lock:
            self.produced = 0
            self.consumed = 0
            self.errors = 0
            self.max_queue_size = 0