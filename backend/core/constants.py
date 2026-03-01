"""
Constants and Enumerations
Centralized constants for the scanner
"""
from enum import Enum
from typing import Final


class VulnerabilityType(str, Enum):
    """Vulnerability types"""
    MISSING_SECURITY_HEADER = "missing_security_header"
    SQL_INJECTION = "sql_injection"
    XSS = "xss"
    CSRF = "csrf"
    OPEN_REDIRECT = "open_redirect"


class SeverityLevel(str, Enum):
    """Severity levels"""
    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"
    INFO = "Info"


class ScanStatus(str, Enum):
    """Scan status"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"


# Display Constants
MAX_URL_DISPLAY_LENGTH: Final[int] = 80
MAX_PAYLOAD_DISPLAY_LENGTH: Final[int] = 50
MAX_TEXT_LENGTH: Final[int] = 100

# HTTP Constants
USER_AGENT: Final[str] = "OWASP-Scanner/2.0 (Security Testing)"
DEFAULT_HEADERS: Final[dict] = {
    "User-Agent": USER_AGENT,
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9"
}

# Scanning Constants
MIN_TIMEOUT: Final[int] = 3
MAX_TIMEOUT: Final[int] = 30
DEFAULT_RETRY_ATTEMPTS: Final[int] = 2
REQUEST_DELAY_MS: Final[int] = 100

# Vulnerability Thresholds
LOW_RISK_THRESHOLD: Final[int] = 3
MEDIUM_RISK_THRESHOLD: Final[int] = 7

# File Constants
REPORT_FILE_PREFIX: Final[str] = "security_report"
LOG_FILE_PREFIX: Final[str] = "scanner"
MAX_LOG_FILE_SIZE_MB: Final[int] = 10

# Messages (Indonesian for user-facing)
MESSAGES = {
    'scan_start': '🎯 Memulai pemindaian keamanan',
    'scan_complete': '✓ Pemindaian selesai',
    'scan_failed': '✗ Pemindaian gagal',
    'testing_sql': 'Menguji kerentanan SQL Injection',
    'testing_xss': 'Menguji kerentanan XSS',
    'testing_headers': 'Memindai header keamanan',
    'vuln_found': '⚠ Kerentanan ditemukan',
    'no_vuln': '✓ Tidak ada kerentanan ditemukan',
}

# Recommendations (Indonesian)
RECOMMENDATIONS = {
    VulnerabilityType.MISSING_SECURITY_HEADER: 
        "Implementasikan header keamanan yang hilang dalam konfigurasi server",
    VulnerabilityType.SQL_INJECTION: 
        "Gunakan prepared statements dan validasi input yang ketat",
    VulnerabilityType.XSS: 
        "Implementasikan sanitasi input dan encoding output yang proper",
}
