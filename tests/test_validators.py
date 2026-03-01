"""
Unit Tests for OWASP Scanner
"""
import unittest
from unittest.mock import Mock, patch, MagicMock
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.core.validators import validate_url, is_safe_url, _is_valid_ip, _is_valid_domain
from backend.core.constants import VulnerabilityType, SeverityLevel, ScanStatus
from backend.core.exceptions import InvalidURLError, UnsafeURLError


class TestURLValidation(unittest.TestCase):
    """Test URL validation functions"""
    
    def test_validate_url_with_http(self):
        """Test URL validation with http scheme"""
        is_valid, result = validate_url("http://example.com")
        self.assertTrue(is_valid)
        self.assertEqual(result, "http://example.com")
    
    def test_validate_url_with_https(self):
        """Test URL validation with https scheme"""
        is_valid, result = validate_url("https://example.com")
        self.assertTrue(is_valid)
        self.assertEqual(result, "https://example.com")
    
    def test_validate_url_without_scheme(self):
        """Test URL validation adds http:// if missing"""
        is_valid, result = validate_url("example.com")
        self.assertTrue(is_valid)
        self.assertEqual(result, "http://example.com")
    
    def test_validate_url_empty(self):
        """Test validation rejects empty URL"""
        is_valid, message = validate_url("")
        self.assertFalse(is_valid)
        self.assertIn("kosong", message)
    
    def test_validate_url_invalid_scheme(self):
        """Test validation rejects invalid schemes"""
        is_valid, message = validate_url("ftp://example.com")
        self.assertFalse(is_valid)
        self.assertIn("HTTP/HTTPS", message)
    
    def test_validate_url_with_port(self):
        """Test URL validation with port number"""
        is_valid, result = validate_url("http://example.com:8080")
        self.assertTrue(is_valid)
        self.assertEqual(result, "http://example.com:8080")
    
    def test_validate_url_with_path(self):
        """Test URL validation with path"""
        is_valid, result = validate_url("http://example.com/path")
        self.assertTrue(is_valid)
        self.assertEqual(result, "http://example.com/path")
    
    def test_is_valid_ip(self):
        """Test IP validation"""
        self.assertTrue(_is_valid_ip("127.0.0.1"))
        self.assertTrue(_is_valid_ip("192.168.1.1"))
        self.assertFalse(_is_valid_ip("256.1.1.1"))
        self.assertFalse(_is_valid_ip("abc.def.ghi.jkl"))
    
    def test_is_valid_domain(self):
        """Test domain validation"""
        self.assertTrue(_is_valid_domain("example.com"))
        self.assertTrue(_is_valid_domain("sub.example.com"))
        self.assertTrue(_is_valid_domain("localhost"))
        self.assertTrue(_is_valid_domain("192.168.1.1"))


class TestSafeURL(unittest.TestCase):
    """Test safe URL checking"""
    
    def test_safe_url_public(self):
        """Test public URLs are safe"""
        self.assertTrue(is_safe_url("http://example.com"))
        self.assertTrue(is_safe_url("https://google.com"))
    
    def test_unsafe_url_localhost(self):
        """Test localhost is blocked"""
        self.assertFalse(is_safe_url("http://localhost"))
        self.assertFalse(is_safe_url("http://127.0.0.1"))
    
    def test_unsafe_url_private_network(self):
        """Test private networks are blocked"""
        self.assertFalse(is_safe_url("http://192.168.1.1"))
        self.assertFalse(is_safe_url("http://10.0.0.1"))
        self.assertFalse(is_safe_url("http://172.16.0.1"))


class TestConstants(unittest.TestCase):
    """Test constants and enums"""
    
    def test_vulnerability_types(self):
        """Test vulnerability type constants"""
        self.assertEqual(VulnerabilityType.SQL_INJECTION.value, "sql_injection")
        self.assertEqual(VulnerabilityType.XSS.value, "xss")
        self.assertEqual(
            VulnerabilityType.MISSING_SECURITY_HEADER.value,
            "missing_security_header"
        )
    
    def test_severity_levels(self):
        """Test severity level constants"""
        self.assertEqual(SeverityLevel.CRITICAL.value, "Critical")
        self.assertEqual(SeverityLevel.HIGH.value, "High")
        self.assertEqual(SeverityLevel.MEDIUM.value, "Medium")
        self.assertEqual(SeverityLevel.LOW.value, "Low")
    
    def test_scan_status(self):
        """Test scan status constants"""
        self.assertEqual(ScanStatus.PENDING.value, "pending")
        self.assertEqual(ScanStatus.IN_PROGRESS.value, "in_progress")
        self.assertEqual(ScanStatus.COMPLETED.value, "completed")
        self.assertEqual(ScanStatus.FAILED.value, "failed")


class TestExceptions(unittest.TestCase):
    """Test custom exceptions"""
    
    def test_invalid_url_error(self):
        """Test InvalidURLError"""
        with self.assertRaises(InvalidURLError):
            raise InvalidURLError("Invalid URL", {"url": "bad"})
    
    def test_unsafe_url_error(self):
        """Test UnsafeURLError"""
        with self.assertRaises(UnsafeURLError):
            raise UnsafeURLError("Unsafe URL")


if __name__ == '__main__':
    unittest.main()
