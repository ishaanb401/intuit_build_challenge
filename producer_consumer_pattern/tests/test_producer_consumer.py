"""
Tests for ProducerConsumer

- Test A: Base happy path
- Test B: Slow consumer (backpressure)
- Test C: Slow producer
- Test D: Burst producer
- Test E: Exception handling
- Test G: Sentinel termination
- Test H: Shutdown
- Test I: Deterministic ordering
"""
import pytest
import time
from producer_consumer import ProducerConsumer, Metrics


class TestBasicFunctionality:
    """Basic functionality and correctness tests"""
    
    def test_happy_path(self, simple_source, empty_destination):
        """Test A: Base happy path - items flow correctly"""
        pc = ProducerConsumer(maxsize=5)
        metrics = pc.run(simple_source, empty_destination)
        
        # Verify correctness
        assert empty_destination == simple_source, "Destination doesn't match source"
        assert metrics.produced == 20, "Should produce 20 items"
        assert metrics.consumed == 20, "Should consume 20 items"
        assert metrics.errors == 0, "Should have no errors"
    
    def test_fifo_ordering(self, simple_source, empty_destination):
        """Test I: Verify FIFO ordering is preserved"""
        pc = ProducerConsumer(maxsize=10)
        pc.run(simple_source, empty_destination)
        
        assert empty_destination == simple_source, "Order not preserved"
    
    def test_empty_source(self, empty_destination):
        """Edge case: empty source"""
        pc = ProducerConsumer(maxsize=5)
        metrics = pc.run([], empty_destination)
        
        assert empty_destination == []
        assert metrics.produced == 0
        assert metrics.consumed == 0
    
    def test_single_item(self, empty_destination):
        """Edge case: single item"""
        pc = ProducerConsumer(maxsize=5)
        metrics = pc.run([42], empty_destination)
        
        assert empty_destination == [42]
        assert metrics.produced == 1
        assert metrics.consumed == 1


class TestSynchronization:
    """Synchronization and backpressure tests"""
    
    def test_slow_consumer_backpressure(self, simple_source, empty_destination):
        """Test B: Slow consumer - producer must block, queue stays bounded"""
        pc = ProducerConsumer(maxsize=5)
        metrics = pc.run(
            simple_source, 
            empty_destination,
            producer_delay=0.001,
            consumer_delay=0.01  # Consumer 10x slower
        )
        
        # Verify correctness
        assert empty_destination == simple_source
        # Verify backpressure worked
        assert metrics.max_queue_size <= 5, f"Queue exceeded max: {metrics.max_queue_size}"
    
    def test_slow_producer(self, simple_source, empty_destination):
        """Test C: Slow producer - consumer must wait"""
        pc = ProducerConsumer(maxsize=10)
        metrics = pc.run(
            simple_source,
            empty_destination,
            producer_delay=0.02,  # Producer 20x slower
            consumer_delay=0.001
        )
        
        assert empty_destination == simple_source
        assert metrics.produced == metrics.consumed
    
    def test_bounded_buffer(self, empty_destination):
        """Test D: Buffer never exceeds maxsize"""
        source = list(range(50))
        pc = ProducerConsumer(maxsize=8)
        metrics = pc.run(source, empty_destination)
        
        assert empty_destination == source
        assert metrics.max_queue_size <= 8, f"Buffer exceeded: {metrics.max_queue_size}"
    
    def test_very_small_buffer(self, medium_source, empty_destination):
        """Stress test with minimal buffer size"""
        pc = ProducerConsumer(maxsize=2)
        metrics = pc.run(medium_source, empty_destination)
        
        assert empty_destination == medium_source
        assert metrics.max_queue_size <= 2


class TestErrorHandling:
    """Exception handling and error conditions"""
    
    def test_producer_exception(self, simple_source, empty_destination):
        """Test E: Producer raises exception"""
        pc = ProducerConsumer(maxsize=5)
        metrics = pc.run(
            simple_source,
            empty_destination,
            producer_error_on=5  # Will raise on item 5
        )
        
        assert metrics.errors > 0, "Error not recorded"
        assert len(empty_destination) < 10, "Consumer should have stopped"
    
    def test_consumer_exception(self, simple_source, empty_destination):
        """Test E2: Consumer raises exception"""
        pc = ProducerConsumer(maxsize=5)
        metrics = pc.run(
            simple_source,
            empty_destination,
            consumer_error_on=5  # Will raise on item 5
        )
        
        assert metrics.errors > 0, "Error not recorded"
    
    def test_both_exception(self, simple_source, empty_destination):
        """Both producer and consumer raise exceptions"""
        pc = ProducerConsumer(maxsize=5)
        metrics = pc.run(
            simple_source,
            empty_destination,
            producer_error_on=3,
            consumer_error_on=7
        )
        
        assert metrics.errors > 0


class TestTermination:
    """Sentinel-based and shutdown tests"""
    
    def test_sentinel_termination(self, empty_destination):
        """Test G: Sentinel-based clean shutdown"""
        source = list(range(25))
        pc = ProducerConsumer(maxsize=10)
        metrics = pc.run(source, empty_destination)
        
        # Verify clean completion
        assert empty_destination == source
        assert metrics.produced == metrics.consumed == 25


class TestTransformations:
    """Test transform and process functions"""
    
    def test_producer_transform(self, empty_destination):
        """Producer transforms items before queuing"""
        source = list(range(10))
        pc = ProducerConsumer(maxsize=5)
        metrics = pc.run(
            source, 
            empty_destination,
            producer_transform=lambda x: x * 2
        )
        
        assert empty_destination == [x * 2 for x in source]
        assert metrics.produced == 10
    
    def test_consumer_process(self, empty_destination):
        """Consumer processes items after dequeuing"""
        source = list(range(10))
        pc = ProducerConsumer(maxsize=5)
        metrics = pc.run(
            source, 
            empty_destination,
            consumer_process=lambda x: x ** 2
        )
        
        assert empty_destination == [x ** 2 for x in source]
        assert metrics.consumed == 10
    
    def test_both_transformations(self, empty_destination):
        """Both transform and process"""
        source = list(range(5))
        pc = ProducerConsumer(maxsize=5)
        metrics = pc.run(
            source, 
            empty_destination,
            producer_transform=lambda x: x + 10,
            consumer_process=lambda x: x * 2
        )
        
        expected = [(x + 10) * 2 for x in source]
        assert empty_destination == expected


class TestMetrics:
    """Metrics tracking tests"""
    
    def test_metrics_accuracy(self, medium_source, empty_destination):
        """Verify all metrics are tracked accurately"""
        pc = ProducerConsumer(maxsize=8)
        metrics = pc.run(medium_source, empty_destination)
        
        stats = metrics.get_stats()
        assert stats['produced'] == 50
        assert stats['consumed'] == 50
        assert stats['errors'] == 0
        assert 0 < stats['max_queue_size'] <= 8
    
    def test_metrics_reset(self):
        """Test metrics reset functionality"""
        metrics = Metrics()
        metrics.increment_produced()
        metrics.increment_consumed()
        metrics.increment_errors()
        
        assert metrics.produced == 1
        metrics.reset()
        assert metrics.produced == 0
        assert metrics.consumed == 0


class TestStress:
    """Stress and performance tests"""
    
    def test_large_dataset(self, large_source, empty_destination):
        """Process large dataset"""
        pc = ProducerConsumer(maxsize=20)
        metrics = pc.run(large_source, empty_destination)
        
        assert empty_destination == large_source
        assert metrics.produced == 1000
        assert metrics.consumed == 1000
    
    def test_very_large_dataset(self, empty_destination):
        """Process very large dataset (marked slow for CI)"""
        source = list(range(10000))
        pc = ProducerConsumer(maxsize=50)
        metrics = pc.run(source, empty_destination)
        
        assert len(empty_destination) == 10000
        assert metrics.produced == metrics.consumed