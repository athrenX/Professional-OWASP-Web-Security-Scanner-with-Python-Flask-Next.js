"""
Custom Exceptions for OWASP Scanner
"""
from typing import Optional


class ScannerException(Exception):
    """Base exception for scanner errors"""
    def __init__(self, message: str, details: Optional[dict] = None):
        self.message = message
        self.details = details or {}
        super().__init__(self.message)


class InvalidURLError(ScannerException):
    """Raised when URL is invalid or malformed"""
    pass


class ConnectionError(ScannerException):
    """Raised when connection to target fails"""
    pass


class TimeoutError(ScannerException):
    """Raised when request times out"""
    pass


class ScanError(ScannerException):
    """Raised when scan operation fails"""
    pass


class ValidationError(ScannerException):
    """Raised when input validation fails"""
    pass


class UnsafeURLError(ScannerException):
    """Raised when URL is unsafe to scan"""
    pass
