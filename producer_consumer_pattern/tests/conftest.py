"""
Pytest configuration and shared fixtures
"""
import pytest
import logging
from producer_consumer import configure_logging


@pytest.fixture(scope="session", autouse=True)
def setup_logging():
    """Configure logging for all tests"""
    configure_logging(level=logging.WARNING)


@pytest.fixture
def simple_source():
    """Simple integer source for testing"""
    return list(range(20))


@pytest.fixture
def medium_source():
    """Medium-sized source"""
    return list(range(50))


@pytest.fixture
def large_source():
    """Large source for stress testing"""
    return list(range(1000))


@pytest.fixture
def empty_destination():
    """Empty list for collecting results"""
    return []


@pytest.fixture
def maxsize_small():
    """Small queue size for backpressure testing"""
    return 5


@pytest.fixture
def maxsize_medium():
    """Medium queue size"""
    return 10