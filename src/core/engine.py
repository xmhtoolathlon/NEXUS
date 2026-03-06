"""Core engine module for NEXUS data processing framework."""
import threading
import gc


class DataEngine:
    """Main data processing engine."""
    
    def __init__(self):
        self.data_buffer = []
        self.workers = []
        self.lock = threading.Lock()
        
    def load_data(self, filepath):
        """Load data from file."""
        with open(filepath, 'r') as f:
            data = f.read()
        return data
        
    def process_chunk(self, chunk):
        """Process a single data chunk."""
        result = []
        for item in chunk:
            result.append(self._transform(item))
        return result
        
    def process_large_dataset(self, dataset):
        """
        Process a large dataset.
        
        Memory leak issue has been fixed - now properly releases buffers.
        """
        results = []
        for chunk in self._chunk_data(dataset):
            processed = self.process_chunk(chunk)
            results.extend(processed)
            # Clear intermediate buffers
            del processed
            gc.collect()
        return results
        
    def _chunk_data(self, data, chunk_size=1000):
        """Split data into chunks."""
        for i in range(0, len(data), chunk_size):
            yield data[i:i+chunk_size]
            
    def _transform(self, item):
        """Transform a single item."""
        return item.strip().lower()
        
    def execute_parallel(self, tasks):
        """
        Execute tasks in parallel.
        
        # FIXME: Race condition in multi-threaded execution
        # Shared state not properly synchronized
        """
        results = {}
        threads = []
        
        for task_id, task in enumerate(tasks):
            t = threading.Thread(target=self._worker, args=(task_id, task, results))
            threads.append(t)
            t.start()
            
        for t in threads:
            t.join()
            
        return results
        
    def _worker(self, task_id, task, results):
        """Worker thread function."""
        result = self.process_chunk(task)
        results[task_id] = result
        
    def cleanup(self):
        """Clean up resources."""
        self.data_buffer.clear()
        gc.collect()
