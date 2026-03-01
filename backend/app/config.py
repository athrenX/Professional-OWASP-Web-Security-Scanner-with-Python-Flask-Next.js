"""
Application Configuration
Centralized configuration for OWASP Scanner
"""
import os
from typing import Final

# API Configuration
API_HOST: Final[str] = os.getenv('API_HOST', '0.0.0.0')
API_PORT: Final[int] = int(os.getenv('API_PORT', 5000))
DEBUG_MODE: Final[bool] = os.getenv('DEBUG', 'False').lower() == 'true'

# Scanner Configuration
DEFAULT_TIMEOUT: Final[int] = 10  # Timeout per request
MAX_PAYLOADS_PER_TEST: Final[int] = 25  # More payloads for thorough testing
CONCURRENT_REQUESTS: Final[int] = 2  # Slower but more stable
MAX_WORKERS: Final[int] = 2  # Thread pool size
REQUEST_DELAY: Final[float] = 0.3  # Delay between requests (seconds) - slower for accuracy

# Retry Configuration
MAX_RETRIES: Final[int] = 2
RETRY_BACKOFF: Final[float] = 0.5  # Exponential backoff multiplier

# Security Headers
REQUIRED_HEADERS: Final[dict] = {
    'X-Frame-Options': 'Melindungi dari serangan clickjacking',
    'Content-Security-Policy': 'Mencegah serangan XSS dan injeksi data',
    'X-Content-Type-Options': 'Mencegah serangan MIME-sniffing',
    'Strict-Transport-Security': 'Memaksa koneksi HTTPS',
    'X-XSS-Protection': 'Perlindungan filter XSS browser',
    'Referrer-Policy': 'Mengontrol informasi referrer'
}

# CORS Configuration
CORS_ORIGINS: Final[list] = [
    'http://localhost:3000',
    'http://localhost:3001',
    'http://localhost:3002',
    'http://localhost:3003',
    'https://*.vercel.app'
]

# Logging Configuration
LOG_LEVEL: Final[str] = os.getenv('LOG_LEVEL', 'INFO')
LOG_TO_FILE: Final[bool] = os.getenv('LOG_TO_FILE', 'True').lower() == 'true'
LOG_FILE_NAME: Final[str] = 'scanner'

# Rate Limiting (requests per minute)
RATE_LIMIT: Final[int] = 60
RATE_LIMIT_WINDOW: Final[int] = 60  # seconds
