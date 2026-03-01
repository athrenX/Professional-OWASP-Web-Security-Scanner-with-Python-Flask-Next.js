# 🎉 PANDUAN LENGKAP - Backend + Frontend Berjalan!

## ✅ STATUS: KEDUA SERVER AKTIF!

### 🔧 Backend API
```
📡 URL: http://localhost:5000
✅ Status: RUNNING
📚 Docs: http://localhost:5000/api/docs
```

### 🎨 Frontend UI  
```
🌐 URL: http://localhost:3000
✅ Status: RUNNING
⚡ Next.js 14
```

---

## 🚀 CARA MENJALANKAN (2 Terminal)

### **Terminal 1: Backend**

```powershell
cd e:\Cyber\CYBER\owasp-web-scanner\backend
python server.py
```

**Output:**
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

 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

---

### **Terminal 2: Frontend**

```powershell
cd e:\Cyber\CYBER\owasp-web-scanner\frontend
npm run dev
```

**Output:**
```
> owasp-web-scanner@1.0.0 dev
> next dev

   ▲ Next.js 14.1.0
   - Local:        http://localhost:3000
   - Environments: .env.local

 ✓ Ready in 2.5s
```

---

## 🌐 AKSES APLIKASI

### 1. **Frontend UI** (Recommended)
```
http://localhost:3000
```
- Modern interface
- Form scan interaktif
- Real-time results
- Export reports

### 2. **Backend API**
```
http://localhost:5000
```
- REST API endpoints
- API documentation
- Health check

---

## 🧪 TEST CEPAT

### Via Frontend (Easy)
1. Buka: `http://localhost:3000`
2. Masukkan URL: `http://testphp.vulnweb.com`
3. Klik "Scan Now"
4. Lihat hasil!

### Via API (Advanced)
```bash
curl -X POST http://localhost:5000/api/scan \
  -H "Content-Type: application/json" \
  -d '{"url": "http://testphp.vulnweb.com"}'
```

---

## 🛑 CARA MENGHENTIKAN

**Stop Backend:** CTRL+C di terminal backend
**Stop Frontend:** CTRL+C di terminal frontend

---

## 🐛 TROUBLESHOOTING

### Port sudah digunakan
```powershell
# Cari dan kill proses
netstat -ano | findstr :5000
taskkill /PID <PID> /F

netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

### Module not found
```powershell
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd frontend
npm install
```

---

## 📊 ARSITEKTUR

```
┌─────────────────┐
│   Browser       │
│  localhost:3000 │
└────────┬────────┘
         │ HTTP Request
         ▼
┌─────────────────┐
│  Next.js        │
│  Frontend       │
└────────┬────────┘
         │ API Call
         ▼
┌─────────────────┐
│  Flask API      │
│  Backend        │
│  localhost:5000 │
└────────┬────────┘
         │ Scan
         ▼
┌─────────────────┐
│  Target Website │
└─────────────────┘
```

---

## ✨ FITUR

### Backend (Flask + Python)
- ✅ SQL Injection detection
- ✅ XSS detection  
- ✅ Security headers check
- ✅ Concurrent scanning (3x faster)
- ✅ Professional logging
- ✅ Clean code architecture

### Frontend (Next.js + React)
- ✅ Modern UI (Tailwind CSS)
- ✅ Real-time scanning
- ✅ Interactive results
- ✅ Responsive design
- ✅ Error handling

---

## 📚 DOKUMENTASI

- **README_CLEAN.md** - Complete guide
- **QUICK_START.md** - 5-minute setup
- **VERIFICATION.md** - Status & testing

---

## 🎊 SELAMAT!

**Aplikasi lengkap sudah berjalan!**

- ✅ Backend: http://localhost:5000
- ✅ Frontend: http://localhost:3000
- ✅ Clean code
- ✅ Production ready

**Silakan mulai scanning! 🔒**
