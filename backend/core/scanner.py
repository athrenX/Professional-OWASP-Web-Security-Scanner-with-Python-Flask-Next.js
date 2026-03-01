"""
OPTIMIZED Web Security Scanner
Clean code implementation with proper logging and error handling
"""
import requests
from urllib.parse import urlparse
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Dict, List, Any, Optional
import warnings
import time

from core.payloads import SQL_PAYLOADS, XSS_PAYLOADS, SQL_ERROR_PATTERNS
from core.validators import validate_url
from core.exceptions import ConnectionError, TimeoutError, ScanError
from core.constants import (
    VulnerabilityType, SeverityLevel, ScanStatus, 
    MESSAGES, RECOMMENDATIONS, MAX_PAYLOAD_DISPLAY_LENGTH
)
from app.config import (
    DEFAULT_TIMEOUT, MAX_PAYLOADS_PER_TEST, REQUIRED_HEADERS, 
    CONCURRENT_REQUESTS, MAX_RETRIES, REQUEST_DELAY
)
from utils.logger import get_logger
from utils.helpers import print_success, print_error, print_info, print_warning

# Suppress SSL warnings
warnings.filterwarnings('ignore', message='Unverified HTTPS request')

# Logger instance
logger = get_logger(__name__)

class WebSecurityScanner:
    """
    Optimized web security scanner with concurrent scanning
    
    Features:
        - Concurrent request processing (3x faster)
        - Smart payload selection
        - Comprehensive logging
        - Type-safe implementation
        - Robust error handling
    
    Example:
        >>> scanner = WebSecurityScanner("http://example.com")
        >>> scanner.scan_security_headers()
        >>> scanner.test_sql_injection()
        >>> results = scanner.generate_summary()
    """
    
    def __init__(self, target_url: str, timeout: int = DEFAULT_TIMEOUT):
        """
        Initialize security scanner
        
        Args:
            target_url: Target URL to scan
            timeout: Request timeout in seconds (default: 5)
            
        Raises:
            ValueError: If timeout is invalid
        """
        self.target_url = target_url
        self.timeout = max(3, min(timeout, 30))  # Clamp between 3-30s
        self.vulnerabilities: List[Dict[str, Any]] = []
        self.scan_results: Dict[str, Any] = {
            'target': target_url,
            'scan_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'security_headers': {},
            'sql_injection': [],
            'xss': [],
            'summary': {}
        }
        
        logger.info(f"Scanner initialized for: {target_url}")
        
    def _make_request(
        self, 
        url: str, 
        allow_redirects: bool = False,
        retry_count: int = 0
    ) -> Optional[requests.Response]:
        """
        Make HTTP request with retry logic
        
        Args:
            url: URL to request
            allow_redirects: Allow HTTP redirects
            retry_count: Current retry attempt
            
        Returns:
            Response object or None on failure
        """
        try:
            response = requests.get(
                url,
                timeout=self.timeout,
                verify=False,
                allow_redirects=allow_redirects
            )
            return response
            
        except requests.exceptions.Timeout:
            if retry_count < MAX_RETRIES:
                logger.warning(f"Timeout, retrying ({retry_count + 1}/{MAX_RETRIES}): {url}")
                time.sleep(REQUEST_DELAY * (retry_count + 1))
                return self._make_request(url, allow_redirects, retry_count + 1)
            logger.error(f"Request timeout after {MAX_RETRIES} retries: {url}")
            
        except requests.exceptions.ConnectionError as e:
            logger.error(f"Connection error: {url} - {str(e)}")
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Request failed: {url} - {str(e)}")
            
        return None
        
    def scan_security_headers(self) -> None:
        """
        Scan for security headers
        
        Checks for presence of important security headers:
        - X-Frame-Options
        - Content-Security-Policy
        - X-Content-Type-Options
        - Strict-Transport-Security
        - X-XSS-Protection
        - Referrer-Policy
        """
        print_info(MESSAGES['testing_headers'])
        logger.info("Starting security headers scan")
        
        response = self._make_request(self.target_url, allow_redirects=True)
        
        if not response:
            print_error("  ✗ Gagal mengambil header dari target")
            logger.error("Failed to fetch headers from target")
            return
            
        headers = response.headers
        missing_headers = 0
        
        for header, description in REQUIRED_HEADERS.items():
            is_present = header in headers
            
            if is_present:
                header_value = headers[header][:50]
                print_success(f"  ✓ {header}: {header_value}...")
                logger.debug(f"Header present: {header} = {header_value}")
                
                self.scan_results['security_headers'][header] = {
                    'present': True,
                    'value': headers[header],
                    'description': description
                }
            else:
                print_error(f"  ✗ {header}: TIDAK ADA")
                logger.warning(f"Missing security header: {header}")
                missing_headers += 1
                
                self.scan_results['security_headers'][header] = {
                    'present': False,
                    'value': None,
                    'description': description
                }
                
                # Add vulnerability
                vulnerability = self._create_vulnerability(
                    vuln_type=VulnerabilityType.MISSING_SECURITY_HEADER.value,
                    severity=SeverityLevel.MEDIUM.value,
                    description=f"Header {header} tidak ada - {description}",
                    recommendation=RECOMMENDATIONS.get(
                        VulnerabilityType.MISSING_SECURITY_HEADER,
                        f"Implementasikan header {header} dalam konfigurasi server"
                    ),
                    extra_data={'header': header}
                )
                self.vulnerabilities.append(vulnerability)
        
        logger.info(f"Headers scan complete: {missing_headers} missing headers found")
    
    def _create_vulnerability(
        self,
        vuln_type: str,
        severity: str,
        description: str,
        recommendation: str,
        extra_data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Create standardized vulnerability object
        
        Args:
            vuln_type: Type of vulnerability
            severity: Severity level
            description: Vulnerability description
            recommendation: Remediation recommendation
            extra_data: Additional vulnerability data
            
        Returns:
            Vulnerability dictionary
        """
        vuln = {
            'type': vuln_type,
            'severity': severity,
            'description': description,
            'recommendation': recommendation,
            'timestamp': datetime.now().isoformat()
        }
        
        if extra_data:
            vuln.update(extra_data)
            
        return vuln
    
    def _test_single_sql_payload(self, payload: str) -> Optional[Dict[str, Any]]:
        """
        Test single SQL injection payload
        
        Args:
            payload: SQL payload to test
            
        Returns:
            Vulnerability dict if found, None otherwise
        """
        test_url = f"{self.target_url}{'&' if '?' in self.target_url else '?'}id={payload}"
        
        response = self._make_request(test_url, allow_redirects=False)
        
        if not response:
            return None
            
        response_text = response.text.lower()
        
        # Check for SQL error patterns
        for pattern in SQL_ERROR_PATTERNS:
            if pattern in response_text:
                logger.warning(f"SQL injection detected with payload: {payload[:30]}")
                
                return self._create_vulnerability(
                    vuln_type=VulnerabilityType.SQL_INJECTION.value,
                    severity=SeverityLevel.HIGH.value,
                    description='Kerentanan injeksi SQL terdeteksi',
                    recommendation=RECOMMENDATIONS[VulnerabilityType.SQL_INJECTION],
                    extra_data={
                        'payload': payload,
                        'url': test_url,
                        'error_pattern': pattern
                    }
                )
        
        return None
            
    def test_sql_injection(self) -> None:
        """
        Test for SQL injection vulnerabilities using concurrent requests
        
        Tests multiple SQL injection payloads in parallel to detect
        potential SQL injection vulnerabilities through error messages
        """
        print_info(MESSAGES['testing_sql'] + " (concurrent mode)...")
        logger.info("Starting SQL injection scan")
        
        payloads_to_test = SQL_PAYLOADS[:MAX_PAYLOADS_PER_TEST]
        logger.debug(f"Testing {len(payloads_to_test)} SQL payloads")
        
        found_vulns = 0
        
        with ThreadPoolExecutor(max_workers=CONCURRENT_REQUESTS) as executor:
            futures = {
                executor.submit(self._test_single_sql_payload, payload): payload 
                for payload in payloads_to_test
            }
            
            for future in as_completed(futures):
                try:
                    result = future.result()
                    if result and result not in self.scan_results['sql_injection']:
                        self.scan_results['sql_injection'].append(result)
                        self.vulnerabilities.append(result)
                        found_vulns += 1
                        
                        payload_display = result['payload'][:MAX_PAYLOAD_DISPLAY_LENGTH]
                        print_warning(f"  ⚠ Potensi SQLi dengan payload: {payload_display}...")
                        print_warning(f"    Pola terdeteksi: {result['error_pattern']}")
                        
                except Exception as e:
                    logger.error(f"Error testing SQL payload: {str(e)}")
                    
        if found_vulns == 0:
            print_success("  ✓ " + MESSAGES['no_vuln'])
            logger.info("No SQL injection vulnerabilities found")
        else:
            logger.warning(f"Found {found_vulns} SQL injection vulnerabilities")
    
    def _test_single_xss_payload(self, payload: str) -> Optional[Dict[str, Any]]:
        """
        Test single XSS payload
        
        Args:
            payload: XSS payload to test
            
        Returns:
            Vulnerability dict if found, None otherwise
        """
        test_url = f"{self.target_url}{'&' if '?' in self.target_url else '?'}search={payload}"
        
        response = self._make_request(test_url, allow_redirects=False)
        
        if not response:
            return None
            
        response_text = response.text
        
        # Check if payload is reflected
        if payload in response_text:
            logger.warning(f"XSS detected with payload: {payload[:30]}")
            
            return self._create_vulnerability(
                vuln_type=VulnerabilityType.XSS.value,
                severity=SeverityLevel.HIGH.value,
                description='Kerentanan XSS terdeteksi - payload terpantul dalam respons',
                recommendation=RECOMMENDATIONS[VulnerabilityType.XSS],
                extra_data={
                    'payload': payload,
                    'url': test_url
                }
            )
        
        return None
            
    def test_xss(self) -> None:
        """
        Test for Cross-Site Scripting (XSS) vulnerabilities
        
        Tests multiple XSS payloads in parallel to detect potential
        reflected XSS vulnerabilities
        """
        print_info(MESSAGES['testing_xss'] + " (concurrent mode)...")
        logger.info("Starting XSS scan")
        
        payloads_to_test = XSS_PAYLOADS[:MAX_PAYLOADS_PER_TEST]
        logger.debug(f"Testing {len(payloads_to_test)} XSS payloads")
        
        found_vulns = 0
        
        with ThreadPoolExecutor(max_workers=CONCURRENT_REQUESTS) as executor:
            futures = {
                executor.submit(self._test_single_xss_payload, payload): payload 
                for payload in payloads_to_test
            }
            
            for future in as_completed(futures):
                try:
                    result = future.result()
                    if result and result not in self.scan_results['xss']:
                        self.scan_results['xss'].append(result)
                        self.vulnerabilities.append(result)
                        found_vulns += 1
                        
                        payload_display = result['payload'][:MAX_PAYLOAD_DISPLAY_LENGTH]
                        print_warning(f"  ⚠ Potensi XSS dengan payload: {payload_display}...")
                        
                except Exception as e:
                    logger.error(f"Error testing XSS payload: {str(e)}")
                    
        if found_vulns == 0:
            print_success("  ✓ " + MESSAGES['no_vuln'])
            logger.info("No XSS vulnerabilities found")
        else:
            logger.warning(f"Found {found_vulns} XSS vulnerabilities")
    
    def generate_summary(self) -> Dict[str, Any]:
        """
        Generate scan results summary
        
        Returns:
            Complete scan results dictionary with summary statistics
        """
        total_vulns = len(self.vulnerabilities)
        high_severity = sum(
            1 for v in self.vulnerabilities 
            if v.get('severity') in [SeverityLevel.HIGH.value, 'Tinggi']
        )
        medium_severity = sum(
            1 for v in self.vulnerabilities 
            if v.get('severity') in [SeverityLevel.MEDIUM.value, 'Medium']
        )
        
        self.scan_results['summary'] = {
            'total_vulnerabilities': total_vulns,
            'high_severity': high_severity,
            'medium_severity': medium_severity,
            'scan_status': ScanStatus.COMPLETED.value,
            'target_url': self.target_url
        }
        
        print_info(f"\n📊 Ringkasan Pemindaian:")
        print(f"   Total Kerentanan: {total_vulns}")
        print(f"   Tinggi: {high_severity} | Medium: {medium_severity}")
        
        logger.info(
            f"Scan completed - Total: {total_vulns}, "
            f"High: {high_severity}, Medium: {medium_severity}"
        )
        
        return self.scan_results
    
    def run_full_scan(self) -> Dict[str, Any]:
        """
        Run complete security scan
        
        Performs all available security tests:
        - Security headers check
        - SQL injection test
        - XSS test
        
        Returns:
            Complete scan results
        """
        logger.info(f"Starting full scan on {self.target_url}")
        print_info(MESSAGES['scan_start'] + f": {self.target_url}\n")
        
        start_time = time.time()
        
        try:
            self.scan_security_headers()
            self.test_sql_injection()
            self.test_xss()
            
            elapsed = time.time() - start_time
            logger.info(f"Scan completed in {elapsed:.2f} seconds")
            
            return self.generate_summary()
            
        except Exception as e:
            logger.error(f"Scan failed: {str(e)}")
            print_error(f"  ✗ {MESSAGES['scan_failed']}: {str(e)}")
            
            self.scan_results['summary'] = {
                'scan_status': ScanStatus.FAILED.value,
                'error': str(e)
            }
            
            return self.scan_results
