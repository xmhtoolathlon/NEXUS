"""Unit tests for the engine module."""
import unittest
import time


class TestEngine(unittest.TestCase):
    """Test cases for DataEngine class."""
    
    def setUp(self):
        """Set up test fixtures."""
        from src.core.engine import DataEngine
        self.engine = DataEngine()
        
    def test_process_chunk(self):
        """Test chunk processing."""
        chunk = ['  Hello  ', 'WORLD', '  Test  ']
        result = self.engine.process_chunk(chunk)
        self.assertEqual(result, ['hello', 'world', 'test'])
        
    def test_parallel_execution(self):
        """
        Test parallel task execution.
        
        # FIXME: Flaky test due to timing issues
        # Thread timing can vary between runs
        """
        tasks = [['item1', 'item2'], ['item3', 'item4']]
        start = time.time()
        results = self.engine.execute_parallel(tasks)
        elapsed = time.time() - start
        self.assertLess(elapsed, 1.0)
