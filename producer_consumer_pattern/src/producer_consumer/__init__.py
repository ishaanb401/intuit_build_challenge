"""
Producer-Consumer Pattern Package
A package implementing the producer-consumer design pattern with metrics tracking.
Provides classes for managing concurrent production and consumption of data items.
Classes:
    ProducerConsumer: Main class implementing the producer-consumer pattern
    Metrics: Class for tracking and reporting performance metrics
Version:
    1.0.0

"""

__version__ = '1.0.0'

from .producer_consumer import ProducerConsumer, configure_logging
from .metrics import Metrics

__all__ = ['ProducerConsumer', 'Metrics']