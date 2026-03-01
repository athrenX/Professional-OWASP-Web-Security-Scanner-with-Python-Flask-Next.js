"""
API Tests
"""
import unittest
import json
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.app.api import app


class TestAPIEndpoints(unittest.TestCase):
    """Test API endpoints"""
    
    def setUp(self):
        """Set up test client"""
        self.app = app.test_client()
        self.app.testing = True
    
    def test_health_check(self):
        """Test health check endpoint"""
        response = self.app.get('/api/health')
        data = json.loads(response.data)
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['status'], 'healthy')
        self.assertEqual(data['service'], 'OWASP Scanner API')
    
    def test_scan_missing_url(self):
        """Test scan endpoint with missing URL"""
        response = self.app.post('/api/scan', json={})
        data = json.loads(response.data)
        
        self.assertEqual(response.status_code, 400)
        self.assertEqual(data['status'], 'error')
        self.assertIn('URL', data['error'])
    
    def test_scan_empty_url(self):
        """Test scan endpoint with empty URL"""
        response = self.app.post('/api/scan', json={'url': ''})
        data = json.loads(response.data)
        
        self.assertEqual(response.status_code, 400)
        self.assertEqual(data['status'], 'error')
    
    def test_scan_invalid_url(self):
        """Test scan endpoint with invalid URL"""
        response = self.app.post('/api/scan', json={'url': 'not-a-url'})
        data = json.loads(response.data)
        
        # Should either be 400 (invalid) or 200 (processed)
        self.assertIn(response.status_code, [200, 400])
    
    def test_404_error(self):
        """Test 404 error handling"""
        response = self.app.get('/api/nonexistent')
        data = json.loads(response.data)
        
        self.assertEqual(response.status_code, 404)
        self.assertEqual(data['status'], 'error')


if __name__ == '__main__':
    unittest.main()
