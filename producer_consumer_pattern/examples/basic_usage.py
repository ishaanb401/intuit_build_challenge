"""
Basic usage examples for ProducerConsumer
"""
from producer_consumer import ProducerConsumer, configure_logging
import logging


def example_1_simple():
    """Simplest possible example"""
    print("\n" + "="*60)
    print("Example 1: Simple Producer-Consumer")
    print("="*60)
    
    configure_logging(level=logging.INFO)
    
    # Create source data
    source = list(range(10))
    destination = []
    
    # Create and run producer-consumer
    pc = ProducerConsumer(maxsize=5)
    metrics = pc.run(source, destination)
    
    # Display results
    print(f"\nSource:      {source}")
    print(f"Destination: {destination}")
    print(f"Stats:       {metrics.get_stats()}")
    print(f"Success:     {source == destination}")


def example_2_with_delays():
    """Example demonstrating backpressure with delays"""
    print("\n" + "="*60)
    print("Example 2: Backpressure Demonstration")
    print("="*60)
    
    configure_logging(level=logging.INFO)
    
    source = list(range(20))
    destination = []
    
    # Small buffer + slow consumer = backpressure
    pc = ProducerConsumer(maxsize=3)
    metrics = pc.run(
        source, 
        destination,
        producer_delay=0.01,   # Fast producer
        consumer_delay=0.05    # Slow consumer
    )
    
    print(f"\nProcessed {metrics.consumed} items")
    print(f"Max queue size: {metrics.max_queue_size} (should be ≤ 3)")
    print(f"This demonstrates backpressure - producer blocks when queue is full")


def example_3_with_transformation():
    """Example with data transformation"""
    print("\n" + "="*60)
    print("Example 3: Data Transformation Pipeline")
    print("="*60)
    
    configure_logging(level=logging.WARNING)
    
    source = list(range(1, 6))
    destination = []
    
    # Transform: multiply by 10, then square
    pc = ProducerConsumer(maxsize=5)
    metrics = pc.run(
        source,
        destination,
        producer_transform=lambda x: x * 10,
        consumer_process=lambda x: x ** 2
    )
    
    print(f"\nSource:      {source}")
    print(f"After x10:   {[x * 10 for x in source]}")
    print(f"After ^2:    {destination}")
    print(f"Pipeline:    input → (×10) → queue → (^2) → output")


def example_4_error_handling():
    """Example with error handling"""
    print("\n" + "="*60)
    print("Example 4: Error Handling")
    print("="*60)
    
    configure_logging(level=logging.WARNING)
    
    source = list(range(15))
    destination = []
    
    # Trigger error on item 8
    pc = ProducerConsumer(maxsize=5)
    metrics = pc.run(
        source,
        destination,
        producer_error_on=8
    )
    
    print(f"\nSource had {len(source)} items")
    print(f"Processed {metrics.consumed} items before error")
    print(f"Errors: {metrics.errors}")
    print(f"System performed graceful shutdown after error")


if __name__ == "__main__":
    example_1_simple()
    example_2_with_delays()
    example_3_with_transformation()
    example_4_error_handling()