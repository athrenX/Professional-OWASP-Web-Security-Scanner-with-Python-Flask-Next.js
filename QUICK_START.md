# 🚀 Quick Start Guide

## Memulai dalam 5 Menit

### 1️⃣ Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2️⃣ Start Server

```bash
python server.py
```

Output:
```
╔══════════════════════════════════════════════════╗
║     PEMINDAI KEAMANAN WEB OTOMATIS OWASP         ║
║           🔒 Security Scanner v2.0 🔒            ║
╚══════════════════════════════════════════════════╝

🚀 OWASP Scanner API Backend v2.0
📡 Server: http://0.0.0.0:5000
⚡ Optimized & Ready!

✨ Features:
   • Concurrent scanning (3x faster)
   • Smart payload selection
   • Type-safe code
   • Clean architecture
```

### 3️⃣ Test API

#### Health Check
```bash
curl http://localhost:5000/api/health
```

Response:
```json
{
  "status": "healthy",
  "service": "OWASP Scanner API",
  "version": "2.0"
}
```

#### Scan Website
```bash
curl -X POST http://localhost:5000/api/scan \
  -H "Content-Type: application/json" \
  -d '{"url": "http://testphp.vulnweb.com"}'
```

Response:
```json
{
  "status": "success",
  "data": {
    "target": "http://testphp.vulnweb.com",
    "scan_time": "2026-03-01 12:00:00",
    "summary": {
      "total_vulnerabilities": 5,
      "high_severity": 2,
      "medium_severity": 3
    }
  }
}
```

### 4️⃣ View Documentation

Open browser: `http://localhost:5000/api/docs`

### 5️⃣ Run Tests (Optional)

```bash
python -m pytest tests/ -v
```

---

## 📁 File Structure

```
backend/
├── app/          # API layer
├── core/         # Business logic
├── utils/        # Utilities
└── server.py     # Entry point

tests/            # Unit tests
```

---

## 🔧 Development Mode

### Run All Checks
```bash
.\run-checks.ps1
```

Checks:
- ✅ Unit tests
- ✅ Type checking (mypy)
- ✅ Linting (flake8)
- ✅ Format check (black)

---

## 📖 Next Steps

1. Read [README_CLEAN.md](./README_CLEAN.md) for full documentation
2. Review [CLEAN_CODE_SUMMARY.md](./CLEAN_CODE_SUMMARY.md) for changes
3. Check [backend/app/config.py](./backend/app/config.py) for configuration
4. Explore tests in [tests/](./tests/) folder

---

## ⚠️ Important

Only scan websites you own or have permission to test!

---

**Happy Scanning! 🎉**
