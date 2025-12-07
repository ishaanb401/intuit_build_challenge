"""
Producer-Consumer implementation using queue.Queue

"""
import threading
import queue
import logging
import time
from typing import Any, List, Optional, Callable

from .metrics import Metrics


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(threadName)-10s] %(levelname)-8s %(message)s',
    datefmt='%H:%M:%S'
)


class ProducerConsumer:
    """
    Producer-Consumer pattern using queue.Queue with built-in blocking semantics.
    
    Features:
    - Thread-safe bounded FIFO queue
    - Automatic backpressure (producer blocks when queue is full)
    - Sentinel-based termination
    - Exception handling with graceful shutdown
    - Metrics tracking (produced, consumed, errors, max queue size)
    
    Example:
        >>> source = list(range(100))
        >>> destination = []
        >>> pc = ProducerConsumer(maxsize=10)
        >>> metrics = pc.run(source, destination)
        >>> assert destination == source
    """
    
    def __init__(self, maxsize: int = 10):
        """
        Initialize the producer-consumer system.
        
        Args:
            maxsize: Maximum size of the queue (enforces backpressure).
                    When queue is full, producer will block until space is available.
        """
        self.queue = queue.Queue(maxsize=maxsize)
        self.metrics = Metrics()
        self.shutdown_event = threading.Event()
        self.sentinel = object()  # Unique sentinel object for termination
        
    def producer(
        self, 
        source: List[Any], 
        delay: float = 0.0, 
        error_on: Optional[Any] = None,
        transform: Optional[Callable[[Any], Any]] = None
    ):
        """
        Producer thread function.
        
        Reads items from source and puts them in the queue. Blocks when queue is full.
        Sends sentinel when finished to signal consumer to stop.
        
        Args:
            source: List of items to produce
            delay: Artificial delay between items (for testing/throttling)
            error_on: Item value that triggers an exception (for testing)
            transform: Optional function to transform items before queuing
        """
        try:
            for item in source:
                # Check for shutdown request
                if self.shutdown_event.is_set():
                    logging.info("Producer: shutdown requested")
                    break
                
                # Simulate error condition (for testing)
                if error_on is not None and item == error_on:
                    raise ValueError(f"Producer error on item: {item}")
                
                # Transform item if function provided
                if transform:
                    item = transform(item)
                
                # Put item in queue (blocks if queue is full)
                self.queue.put(item, block=True, timeout=0.1)
                self.metrics.increment_produced()
                self.metrics.update_max_queue_size(self.queue.qsize())
                logging.debug(f"Producer: put {item}, qsize={self.queue.qsize()}")
                
                # Artificial delay (for testing/throttling)
                if delay > 0:
                    time.sleep(delay)
            
            # Send sentinel to signal completion
            self.queue.put(self.sentinel)
            logging.info("Producer: finished, sent sentinel")
            
        except Exception as e:
            logging.error(f"Producer exception: {e}")
            self.metrics.increment_errors()
            self.shutdown_event.set()
            try:
                # Still try to send sentinel for graceful shutdown
                self.queue.put(self.sentinel, block=False)
                logging.info("Producer: sent sentinel after error")
            except queue.Full:
                try:
                    while not self.queue.empty():
                        self.queue.get_nowait()
                    self.queue.put(self.sentinel, block=False)
                except:
                    pass
    
    def consumer(
        self, 
        destination: List[Any], 
        delay: float = 0.0,
        error_on: Optional[Any] = None,
        process: Optional[Callable[[Any], Any]] = None
    ):
        """
        Consumer thread function.
        
        Gets items from queue and appends to destination. Blocks when queue is empty.
        Exits when sentinel is received.
        
        Args:
            destination: List to append consumed items
            delay: Artificial delay between items (for testing/throttling)
            error_on: Item value that triggers an exception (for testing)
            process: Optional function to process items before storing
        """
        try:
            while not self.shutdown_event.is_set():
                try:
                    # Use shorter timeout to check shutdown more frequently
                    item = self.queue.get(block=True, timeout=0.1)
                    
                    # Check for sentinel
                    if item is self.sentinel:
                        logging.info("Consumer: received sentinel, exiting")
                        self.queue.task_done()
                        break
                    
                    # Simulate error condition
                    if error_on is not None and item == error_on:
                        self.queue.task_done()
                        raise ValueError(f"Consumer error on item: {item}")
                    
                    # Process item
                    if process:
                        item = process(item)
                    
                    destination.append(item)
                    self.metrics.increment_consumed()
                    logging.debug(f"Consumer: got {item}, qsize={self.queue.qsize()}")
                    
                    self.queue.task_done()
                    
                    if delay > 0:
                        time.sleep(delay)
                        
                except queue.Empty:
                    # Timeout - check shutdown and continue
                    continue
                    
            # Exited due to shutdown event
            logging.info("Consumer: exiting due to shutdown event")
                            
        except Exception as e:
            logging.error(f"Consumer exception: {e}")
            self.metrics.increment_errors()
            self.shutdown_event.set()

    def run(self, source, destination, producer_delay=0.0, consumer_delay=0.0,
            producer_error_on=None, consumer_error_on=None,
            producer_transform=None, consumer_process=None) -> Metrics:
        """Start producer and consumer threads, wait for completion"""
        
        # Create producer thread
        producer_thread = threading.Thread(
            target=self.producer,
            args=(source, producer_delay, producer_error_on, producer_transform),
            name="Producer"
        )
        
        # Create consumer thread
        consumer_thread = threading.Thread(
            target=self.consumer,
            args=(destination, consumer_delay, consumer_error_on, consumer_process),
            name="Consumer"
        )
        
        # Start both threads
        producer_thread.start()
        consumer_thread.start()
        
        # Wait for both threads to complete WITH TIMEOUT
        producer_thread.join(timeout=10)
        consumer_thread.join(timeout=10)
        
        # Check if threads are still alive (hung)
        if producer_thread.is_alive():
            logging.error("Producer thread hung, forcing shutdown")
            self.shutdown_event.set()
            producer_thread.join(timeout=1)
        
        if consumer_thread.is_alive():
            logging.error("Consumer thread hung, forcing shutdown")
            self.shutdown_event.set()
            consumer_thread.join(timeout=1)
        
        # Try to join queue (with protection against hanging)
        try:
            # Create a daemon thread to call queue.join() so it doesn't block forever
            def join_queue():
                try:
                    self.queue.join()
                except:
                    pass
            
            join_thread = threading.Thread(target=join_queue, daemon=True)
            join_thread.start()
            join_thread.join(timeout=1)  # Wait max 1 second for queue to empty
        except Exception as e:
            logging.warning(f"Queue join failed: {e}")
        
        logging.info(f"Completed: {self.metrics.get_stats()}")
        return self.metrics


def configure_logging(level: int = logging.INFO):
    """
    Configure logging for the producer-consumer system.
    
    Args:
        level: Logging level (e.g., logging.DEBUG, logging.INFO)
    """
    logging.basicConfig(
        level=level,
        format='%(asctime)s [%(threadName)-10s] %(levelname)-8s %(message)s',
        datefmt='%H:%M:%S',
        force=True  # Reconfigure if already configured
    )