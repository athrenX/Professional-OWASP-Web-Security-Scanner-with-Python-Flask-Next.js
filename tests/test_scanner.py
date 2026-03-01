"""
Integration Tests for Scanner
"""
import unittest
from unittest.mock import Mock, patch, MagicMock
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.core.scanner import WebSecurityScanner
from backend.core.constants import VulnerabilityType, SeverityLevel


class TestScannerInit(unittest.TestCase):
    """Test scanner initialization"""
    
    def test_scanner_init(self):
        """Test scanner initializes correctly"""
        scanner = WebSecurityScanner("http://example.com")
        self.assertEqual(scanner.target_url, "http://example.com")
        self.assertEqual(scanner.timeout, 5)
        self.assertEqual(len(scanner.vulnerabilities), 0)
    
    def test_scanner_custom_timeout(self):
        """Test scanner with custom timeout"""
        scanner = WebSecurityScanner("http://example.com", timeout=10)
        self.assertEqual(scanner.timeout, 10)
    
    def test_scanner_timeout_clamping(self):
        """Test timeout is clamped to valid range"""
        scanner1 = WebSecurityScanner("http://example.com", timeout=1)
        self.assertGreaterEqual(scanner1.timeout, 3)
        
        scanner2 = WebSecurityScanner("http://example.com", timeout=100)
        self.assertLessEqual(scanner2.timeout, 30)


class TestVulnerabilityCreation(unittest.TestCase):
    """Test vulnerability object creation"""
    
    def setUp(self):
        """Set up test scanner"""
        self.scanner = WebSecurityScanner("http://example.com")
    
    def test_create_vulnerability(self):
        """Test vulnerability creation"""
        vuln = self.scanner._create_vulnerability(
            vuln_type=VulnerabilityType.SQL_INJECTION.value,
            severity=SeverityLevel.HIGH.value,
            description="Test vulnerability",
            recommendation="Fix it",
            extra_data={"test": "data"}
        )
        
        self.assertEqual(vuln['type'], "sql_injection")
        self.assertEqual(vuln['severity'], "High")
        self.assertEqual(vuln['description'], "Test vulnerability")
        self.assertEqual(vuln['recommendation'], "Fix it")
        self.assertEqual(vuln['test'], "data")
        self.assertIn('timestamp', vuln)


class TestScannerMethods(unittest.TestCase):
    """Test scanner methods with mocked requests"""
    
    def setUp(self):
        """Set up test scanner"""
        self.scanner = WebSecurityScanner("http://example.com")
    
    @patch('backend.core.scanner.requests.get')
    def test_make_request_success(self, mock_get):
        """Test successful HTTP request"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = "Test response"
        mock_get.return_value = mock_response
        
        response = self.scanner._make_request("http://example.com")
        self.assertIsNotNone(response)
        self.assertEqual(response.status_code, 200)
    
    @patch('backend.core.scanner.requests.get')
    def test_make_request_timeout(self, mock_get):
        """Test request timeout handling"""
        mock_get.side_effect = Exception("Timeout")
        
        response = self.scanner._make_request("http://example.com")
        self.assertIsNone(response)
    
    @patch('backend.core.scanner.WebSecurityScanner._make_request')
    def test_scan_security_headers(self, mock_request):
        """Test security headers scanning"""
        mock_response = Mock()
        mock_response.headers = {
            'X-Frame-Options': 'DENY',
            'Content-Security-Policy': 'default-src self'
        }
        mock_request.return_value = mock_response
        
        self.scanner.scan_security_headers()
        
        # Should have recorded headers
        self.assertIn('X-Frame-Options', self.scanner.scan_results['security_headers'])
        
        # Should have vulnerabilities for missing headers
        self.assertGreater(len(self.scanner.vulnerabilities), 0)


class TestScannerSummary(unittest.TestCase):
    """Test summary generation"""
    
    def setUp(self):
        """Set up test scanner"""
        self.scanner = WebSecurityScanner("http://example.com")
    
    def test_generate_summary_no_vulns(self):
        """Test summary with no vulnerabilities"""
        summary = self.scanner.generate_summary()
        
        self.assertEqual(summary['summary']['total_vulnerabilities'], 0)
        self.assertEqual(summary['summary']['high_severity'], 0)
        self.assertEqual(summary['summary']['medium_severity'], 0)
    
    def test_generate_summary_with_vulns(self):
        """Test summary with vulnerabilities"""
        self.scanner.vulnerabilities = [
            {'severity': 'High'},
            {'severity': 'High'},
            {'severity': 'Medium'}
        ]
        
        summary = self.scanner.generate_summary()
        
        self.assertEqual(summary['summary']['total_vulnerabilities'], 3)
        self.assertEqual(summary['summary']['high_severity'], 2)
        self.assertEqual(summary['summary']['medium_severity'], 1)


if __name__ == '__main__':
    unittest.main()
