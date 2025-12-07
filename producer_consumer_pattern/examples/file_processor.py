"""
Real-world example: File processing pipeline
"""
import os
import time
from pathlib import Path
from producer_consumer import ProducerConsumer, configure_logging
import logging


def process_file(filepath):
    """Simulate file processing (count lines)"""
    time.sleep(0.01)  # Simulate work
    try:
        with open(filepath, 'r') as f:
            return {
                'file': filepath,
                'lines': len(f.readlines()),
                'size': os.path.getsize(filepath)
            }
    except Exception as e:
        return {'file': filepath, 'error': str(e)}


def example_file_processor():
    """Process multiple files using producer-consumer"""
    print("\n" + "="*60)
    print("File Processing Pipeline")
    print("="*60)
    
    configure_logging(level=logging.INFO)
    
    # Find Python files in current directory
    files = list(Path('.').glob('**/*.py'))[:10]  # Limit to 10 files
    results = []
    
    if not files:
        print("No Python files found in current directory")
        return
    
    print(f"\nProcessing {len(files)} files...")
    
    # Use producer-consumer to process files
    pc = ProducerConsumer(maxsize=3)
    metrics = pc.run(
        source=files,
        destination=results,
        consumer_process=process_file
    )
    
    # Display results
    print(f"\n{'File':<40} {'Lines':>8} {'Size':>10}")
    print("-" * 60)
    for result in results:
        if 'error' in result:
            print(f"{result['file']:<40} ERROR")
        else:
            print(f"{result['file']:<40} {result['lines']:>8} {result['size']:>10}")
    
    print(f"\nProcessed {metrics.consumed} files")
    print(f"Max queue size: {metrics.max_queue_size}")


if __name__ == "__main__":
    example_file_processor()