"""
URL Validation Utilities
Clean implementation with proper error handling
"""
from urllib.parse import urlparse
from typing import Tuple
import re

from .exceptions import InvalidURLError, UnsafeURLError


def validate_url(url: str) -> Tuple[bool, str]:
    """
    Validate URL format and structure
    
    Args:
        url: URL string to validate
        
    Returns:
        Tuple of (is_valid, validated_url_or_error_message)
        
    Example:
        >>> validate_url("example.com")
        (True, "http://example.com")
        >>> validate_url("")
        (False, "URL tidak boleh kosong")
    """
    if not url:
        return False, "URL tidak boleh kosong"
    
    # Remove whitespace
    url = url.strip()
    
    # Add http:// if no scheme present
    if not url.startswith(('http://', 'https://')):
        url = f'http://{url}'
    
    try:
        result = urlparse(url)
        
        # Validate required components
        if not all([result.scheme, result.netloc]):
            return False, "Format URL tidak valid"
        
        # Validate scheme
        if result.scheme not in ['http', 'https']:
            return False, "Hanya HTTP/HTTPS yang didukung"
        
        # Validate netloc (domain)
        if not _is_valid_domain(result.netloc):
            return False, "Domain tidak valid"
            
        return True, url
        
    except Exception as e:
        return False, f"Error parsing URL: {str(e)}"


def _is_valid_domain(domain: str) -> bool:
    """
    Validate domain format
    
    Args:
        domain: Domain string to validate
        
    Returns:
        True if valid domain
    """
    # Remove port if present
    domain = domain.split(':')[0]
    
    # Check for empty domain
    if not domain:
        return False
    
    # Basic domain pattern (simplified)
    # Allows localhost, IPs, and standard domains
    pattern = r'^([a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?\.)*[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?$'
    
    # Allow localhost and IPs
    if domain == 'localhost' or _is_valid_ip(domain):
        return True
    
    return bool(re.match(pattern, domain))


def _is_valid_ip(ip: str) -> bool:
    """
    Check if string is valid IP address
    
    Args:
        ip: IP string to check
        
    Returns:
        True if valid IP
    """
    parts = ip.split('.')
    if len(parts) != 4:
        return False
    
    try:
        return all(0 <= int(part) <= 255 for part in parts)
    except (ValueError, TypeError):
        return False


def is_safe_url(url: str) -> bool:
    """
    Check if URL is safe to scan (not internal/localhost)
    
    Args:
        url: URL to check
        
    Returns:
        True if safe to scan
        
    Note:
        Use this in production to prevent scanning internal networks
    """
    # Blocked domains/IPs
    blocked_domains = [
        'localhost',
        '127.0.0.1',
        '0.0.0.0',
        '10.',  # Private network
        '172.16.',  # Private network
        '192.168.',  # Private network
        '169.254.',  # Link-local
    ]
    
    parsed = urlparse(url)
    hostname = parsed.hostname or parsed.netloc
    
    if not hostname:
        return False
    
    hostname_lower = hostname.lower()
    
    # Check against blocked list
    for blocked in blocked_domains:
        if hostname_lower == blocked or hostname_lower.startswith(blocked):
            return False
    
    return True


def sanitize_url_for_display(url: str, max_length: int = 80) -> str:
    """
    Sanitize URL for safe display
    
    Args:
        url: URL to sanitize
        max_length: Maximum display length
        
    Returns:
        Sanitized URL string
    """
    if len(url) > max_length:
        return url[:max_length - 3] + "..."
    return url
