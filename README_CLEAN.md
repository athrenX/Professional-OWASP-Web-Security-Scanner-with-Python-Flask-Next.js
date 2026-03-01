# 🔒 OWASP Web Security Scanner v2.0

**Clean Code Edition** - Professional web security scanner with automated vulnerability detection.

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Code Style: Black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Type Checked: mypy](https://img.shields.io/badge/type%20checked-mypy-blue.svg)](http://mypy-lang.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🚀 Features

✨ **Clean Code Architecture**
- Type-safe implementation with full type hints
- Comprehensive logging system
- Custom exception handling
- Modular design with clear separation of concerns

⚡ **High Performance**
- Concurrent request processing (3x faster)
- Smart payload selection
- In-memory caching
- Rate limiting

🛡️ **Security Testing**
- SQL Injection detection
- Cross-Site Scripting (XSS) detection
- Security headers analysis
- OWASP Top 10 coverage

📊 **Professional Reporting**
- Detailed vulnerability reports
- Risk severity classification
- Actionable recommendations
- HTML report generation

## 📋 Requirements

- Python 3.9+
- pip (Python package manager)
- 2GB RAM minimum
- Internet connection

## 🔧 Installation

### 1. Clone Repository

```bash
git clone <repository-url>
cd owasp-web-scanner
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

## 🎯 Quick Start

### Start API Server

```bash
cd backend
python server.py
```

Server akan berjalan di: `http://localhost:5000`

### API Endpoints

#### Health Check
```bash
GET http://localhost:5000/api/health
```

#### Scan Website
```bash
POST http://localhost:5000/api/scan
Content-Type: application/json

{
  "url": "http://testphp.vulnweb.com"
}
```

## 📚 API Documentation

Akses dokumentasi lengkap di: `http://localhost:5000/api/docs`

### Response Format

```json
{
  "status": "success",
  "data": {
    "target": "http://example.com",
    "scan_time": "2026-03-01 12:00:00",
    "security_headers": { ... },
    "sql_injection": [ ... ],
    "xss": [ ... ],
    "summary": {
      "total_vulnerabilities": 5,
      "high_severity": 2,
      "medium_severity": 3
    }
  }
}
```

## 🧪 Testing

### Run Unit Tests

```bash
cd tests
python -m pytest test_validators.py -v
python -m pytest test_scanner.py -v
python -m pytest test_api.py -v
```

### Run All Tests with Coverage

```bash
pytest --cov=backend --cov-report=html
```

### Type Checking

```bash
mypy backend/
```

### Code Linting

```bash
flake8 backend/
```

## 📁 Project Structure

```
owasp-web-scanner/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── api.py           # Flask API routes
│   │   ├── config.py        # Configuration
│   │   └── docs.py          # API documentation
│   ├── core/
│   │   ├── __init__.py
│   │   ├── scanner.py       # Main scanner logic
│   │   ├── payloads.py      # Test payloads
│   │   ├── validators.py    # Input validation
│   │   ├── exceptions.py    # Custom exceptions
│   │   ├── constants.py     # Constants & enums
│   │   └── reporter.py      # Report generation
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── logger.py        # Logging system
│   │   ├── helpers.py       # Helper functions
│   │   └── performance.py   # Performance utils
│   ├── server.py            # Server entry point
│   └── requirements.txt
├── tests/
│   ├── __init__.py
│   ├── test_validators.py   # Validator tests
│   ├── test_scanner.py      # Scanner tests
│   └── test_api.py          # API tests
├── frontend/                # Next.js frontend
├── docs/                    # Documentation
├── mypy.ini                 # Type checking config
├── .flake8                  # Linting config
└── README.md
```

## 🔍 Usage Examples

### Python Client

```python
import requests

# Scan a website
response = requests.post('http://localhost:5000/api/scan', json={
    'url': 'http://testphp.vulnweb.com'
})

results = response.json()
print(f"Found {results['data']['summary']['total_vulnerabilities']} vulnerabilities")
```

### cURL

```bash
curl -X POST http://localhost:5000/api/scan \
  -H "Content-Type: application/json" \
  -d '{"url": "http://testphp.vulnweb.com"}'
```

### JavaScript/TypeScript

```typescript
const scanWebsite = async (url: string) => {
  const response = await fetch('http://localhost:5000/api/scan', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ url })
  });
  
  return await response.json();
};
```

## 🔐 Security Features

### 1. SQL Injection Detection
- Error-based detection
- Boolean-based blind detection
- Time-based blind detection
- Union-based detection

### 2. XSS Detection
- Reflected XSS
- Payload reflection analysis
- Multiple encoding tests

### 3. Security Headers
- X-Frame-Options
- Content-Security-Policy
- X-Content-Type-Options
- Strict-Transport-Security
- X-XSS-Protection
- Referrer-Policy

## ⚙️ Configuration

Edit `backend/app/config.py`:

```python
# API Configuration
API_HOST = '0.0.0.0'
API_PORT = 5000
DEBUG_MODE = False

# Scanner Configuration
DEFAULT_TIMEOUT = 5
MAX_PAYLOADS_PER_TEST = 10
CONCURRENT_REQUESTS = 3

# Logging
LOG_LEVEL = 'INFO'
LOG_TO_FILE = True
```

## 📊 Performance Metrics

- **Scan Speed**: 3x faster with concurrent requests
- **Memory Usage**: ~50MB per scan
- **Rate Limit**: 60 requests/minute
- **Cache TTL**: 5 minutes

## 🐛 Troubleshooting

### Issue: Import Error

```bash
# Solution: Install dependencies
pip install -r backend/requirements.txt
```

### Issue: Port Already in Use

```bash
# Solution: Change port in config.py or kill process
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

### Issue: SSL Verification Error

Scanner automatically disables SSL verification for testing purposes.

## 🤝 Contributing

1. Fork repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📝 Code Style

Project follows:
- **PEP 8** style guide
- **Black** code formatter
- **mypy** type checking
- **flake8** linting

```bash
# Format code
black backend/

# Check types
mypy backend/

# Lint code
flake8 backend/
```

## ⚠️ Legal Disclaimer

**PENTING**: Tool ini hanya untuk:
- Pembelajaran keamanan siber
- Pengujian website yang Anda miliki
- Pengujian dengan izin tertulis

**DILARANG** untuk:
- Scanning website tanpa izin
- Aktivitas ilegal
- Eksploitasi kerentanan pada sistem orang lain

Pengguna bertanggung jawab penuh atas penggunaan tool ini.

## 📄 License

MIT License - see LICENSE file for details

## 👨‍💻 Author

Security Research Team

## 🙏 Acknowledgments

- OWASP Foundation
- Python Security Community
- Flask Framework
- Contributors

## 📞 Support

- **Issues**: GitHub Issues
- **Email**: support@example.com
- **Docs**: [Documentation](./docs/)

---

**Made with ❤️ for Security Professionals**
