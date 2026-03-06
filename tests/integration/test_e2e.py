"""End-to-end integration tests."""
import unittest
import requests


class TestE2E(unittest.TestCase):
    """End-to-end test suite."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test environment."""
        cls.base_url = "http://localhost:8080"
        cls.api_key = "test-api-key"
        
    def test_health_check(self):
        """Test health endpoint."""
        try:
            response = requests.get(f"{self.base_url}/health", timeout=5)
            self.assertEqual(response.status_code, 200)
        except requests.exceptions.ConnectionError:
            self.skipTest("Server not running")
            
    def test_complete_workflow(self):
        """
        Test complete user workflow.
        
        # FIXME: Test depends on external service availability
        # Should use mocks or test containers instead
        """
        user_data = {'username': 'testuser', 'email': 'test@example.com'}
        try:
            response = requests.post(f"{self.base_url}/users", json=user_data, timeout=5)
            self.assertEqual(response.status_code, 201)
        except requests.exceptions.ConnectionError:
            self.skipTest("External service unavailable")
