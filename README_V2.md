# 🔒 OWASP Web Security Scanner v2.0

**Clean Architecture | 3x Faster | Production Ready**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Next.js](https://img.shields.io/badge/Next.js-14.0-black.svg)](https://nextjs.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)](https://flask.palletsprojects.com/)

> Pemindai Keamanan Web Otomatis berbasis OWASP Top 10 dengan optimasi kecepatan, clean code architecture, dan modern UI/UX.

---

## ✨ What's New in v2.0

### 🚀 Performance (3x Faster!)
- ⚡ Scan time: **30s → 8-12s**
- 🔄 Concurrent scanning dengan ThreadPoolExecutor
- 🎯 Smart payload selection (top 10 most effective)
- ⏱️ Reduced timeout: 10s → 5s

### 🏗️ Clean Architecture
```
backend/               # Python API
├── app/              # Flask app & config
├── core/             # Scanner logic
└── utils/            # Helpers

frontend/             # Next.js UI
└── src/
    ├── app/          # Pages
    ├── components/   # React components
    ├── lib/          # API client
    └── types/        # TypeScript types
```

### 🎨 Modern Tech Stack
- **Backend**: Python + Flask + Type Hints
- **Frontend**: Next.js 14 + TypeScript + Tailwind
- **Architecture**: Separation of Concerns + DRY principles

---

## 🚀 Quick Start

### 1. Install Dependencies

**Backend:**
```powershell
cd backend
python -m pip install -r requirements.txt
```

**Frontend:**
```powershell
cd frontend
npm install
```

### 2. Launch (One Command!)

```powershell
.\start.ps1
```

Otomatis akan:
- ✅ Start backend di `http://localhost:5000`
- ✅ Start frontend di `http://localhost:3000`
- ✅ Buka browser

---

## 📊 Performance Comparison

| Metric | v1.0 (Old) | v2.0 (New) | Improvement |
|--------|------------|------------|-------------|
| Scan Time | 30+ detik | 8-12 detik | **3x faster** ⚡ |
| Payloads | 20+ | 10 (smart) | **Optimized** 🎯 |
| Requests | Sequential | Concurrent | **Parallel** 🔄 |
| Architecture | Messy | Clean | **Professional** 🏗️ |

---

## 🔍 Features

### Security Testing
- ✅ **6 Security Headers** (X-Frame-Options, CSP, HSTS, dll)
- ✅ **SQL Injection** dengan 10 payload top & error detection
- ✅ **XSS Testing** dengan reflection detection
- ✅ **Real-time Results** (bukan dummy data!)

### UI/UX
- 💎 Modern responsive design
- 🌈 Loading animations
- 📱 Mobile-friendly
- 🎨 Tailwind CSS styling

---

## 🧪 Testing

**Legal Testing Targets:**
```
✅ http://testphp.vulnweb.com
✅ http://demo.testfire.net
✅ http://zero.webappsecurity.com
```

⚠️ **Jangan scan website tanpa izin!**

---

## 📁 Project Structure

```
owasp-web-scanner/
├── backend/                    # Python Backend
│   ├── app/
│   │   ├── api.py             # Flask routes
│   │   └── config.py          # Configuration
│   ├── core/
│   │   ├── scanner.py         # Optimized scanner
│   │   ├── payloads.py        # Attack vectors
│   │   ├── validators.py     # URL validation
│   │   └── reporter.py        # Report generator
│   └── utils/
│       └── helpers.py         # Helper functions
│
├── frontend/                   # Next.js Frontend
│   └── src/
│       ├── app/               # Pages & layouts
│       ├── components/        # React components
│       ├── lib/               # API client
│       └── types/             # TypeScript types
│
├── start.ps1                  # Launcher script
└── README.md
```

---

## 🛠️ Tech Stack

**Backend:**
- Python 3.8+ dengan type hints
- Flask 3.0 + Flask-CORS
- Concurrent scanning (ThreadPoolExecutor)
- Requests library untuk HTTP

**Frontend:**
- Next.js 14 (App Router)
- React 18
- TypeScript (type-safe)
- Tailwind CSS

---

## 🔒 Security & Ethics

### ✅ Legal Usage
1. Hanya scan website yang Anda miliki
2. Dapatkan izin tertulis untuk penetration testing
3. Gunakan di controlled environment
4. Patuhi hukum lokal & internasional

### ⚠️ Disclaimer
Tool ini untuk **pendidikan cybersecurity**. Penggunaan ilegal adalah tanggung jawab user.

---

## 🚀 Deployment

### Frontend → Vercel
```bash
cd frontend
vercel
```

### Backend → Railway/Heroku
```bash
cd backend
# Deploy sesuai platform
```

---

## 📖 Documentation

Lihat folder `docs/` untuk:
- Installation guide
- Usage guide
- API documentation

---

## 🙏 Credits

- [OWASP Foundation](https://owasp.org/)
- [Acunetix Test Sites](http://testphp.vulnweb.com/)
- [Next.js](https://nextjs.org/)
- [Flask](https://flask.palletsprojects.com/)

---

<div align="center">

**Dibuat dengan ❤️ untuk Cybersecurity Education**

⭐ **Star repo ini jika membantu!** ⭐

</div>
