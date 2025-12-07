# Producer-Consumer Pattern

A production-ready implementation of the classic producer-consumer pattern using Python's `queue.Queue`.

## Features

- ✅ Thread-safe bounded FIFO queue
- ✅ Automatic backpressure (producer blocks when full)
- ✅ Sentinel-based termination
- ✅ Exception handling with graceful shutdown
- ✅ Comprehensive metrics tracking
- ✅ Optional data transformation pipeline

## Installation

```bash
pip install -e .
```

## Quick Start

```python
from producer_consumer import ProducerConsumer

# Create source data
source = list(range(100))
destination = []

# Run producer-consumer
pc = ProducerConsumer(maxsize=10)
metrics = pc.run(source, destination)

print(f"Processed {metrics.consumed} items")
```

## Examples

See the `examples/` directory for more:

- `basic_usage.py` - Simple examples
- `file_processor.py` - Real-world file processing

## Running Tests

```bash
pytest tests/ -v
```

## License

MIT
