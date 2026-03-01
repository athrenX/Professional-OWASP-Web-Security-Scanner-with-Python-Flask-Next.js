# 🎯 CARA MENJALANKAN - OWASP Scanner v2.0

## ⚡ Quick Start (Paling Mudah!)

### 1️⃣ Jalankan Launcher Script
```powershell
.\start.ps1
```

**Script ini otomatis:**
- ✅ Check port availability (5000 & 3000)
- ✅ Start backend Python Flask
- ✅ Start frontend Next.js
- ✅ Buka browser ke `http://localhost:3000`

---

## 🔧 Manual Start (Advanced)

### Terminal 1: Backend
```powershell
cd backend
python server.py
```
Backend akan jalan di: `http://localhost:5000`

### Terminal 2: Frontend
```powershell
cd frontend
npm run dev
```
Frontend akan jalan di: `http://localhost:3000`

---

## 🧪 Test API (Opsional)

### Health Check
```bash
curl http://localhost:5000/api/health
```

**Response:**
```json
{
  "status": "healthy",
  "service": "OWASP Scanner API",
  "version": "2.0"
}
```

### Scan Website
```bash
curl -X POST http://localhost:5000/api/scan \
  -H "Content-Type: application/json" \
  -d '{"url": "http://testphp.vulnweb.com"}'
```

---

## 🌐 Menggunakan Web Interface

1. **Buka browser** → `http://localhost:3000`
2. **Masukkan URL** target (contoh: `http://testphp.vulnweb.com`)
3. **Klik "Mulai Pemindaian"**
4. **Tunggu 8-12 detik** untuk hasil
5. **Lihat hasil:**
   - Summary kerentanan
   - Detail header keamanan
   - SQL Injection findings
   - XSS vulnerabilities
   - Rekomendasi perbaikan

---

## ⏱️ Berapa Lama Scanning?

| Website Complexity | Estimated Time |
|-------------------|----------------|
| Simple (1-2 pages) | 8-10 detik |
| Medium (3-5 pages) | 10-12 detik |
| Complex | 12-15 detik |

**Old version: 30+ detik** 🐌  
**New version: 8-12 detik** ⚡

---

## 🎯 Website untuk Testing

**Legal & Safe:**
```
✅ http://testphp.vulnweb.com
✅ http://demo.testfire.net
✅ http://zero.webappsecurity.com
```

⚠️ **JANGAN scan website tanpa izin!**

---

## ❌ Troubleshooting

### Port Sudah Digunakan
```powershell
# Check port 5000
Get-Process -Id (Get-NetTCPConnection -LocalPort 5000).OwningProcess | Stop-Process

# Check port 3000
Get-Process -Id (Get-NetTCPConnection -LocalPort 3000).OwningProcess | Stop-Process
```

### Backend Error
```powershell
cd backend
python -m pip install -r requirements.txt
python server.py
```

### Frontend Error
```powershell
cd frontend
npm install
npm run dev
```

### CORS Error
Pastikan Flask-CORS terinstall:
```powershell
cd backend
python -m pip install flask-cors
```

---

## 🛑 Cara Menghentikan

### Jika pakai start.ps1
Tekan `Ctrl + C` di terminal

### Jika manual start
- Terminal backend: `Ctrl + C`
- Terminal frontend: `Ctrl + C`

---

## 📊 Expected Output

### Console (Backend)
```
🚀 OWASP Scanner API Backend v2.0
📡 Server: http://0.0.0.0:5000
⚡ Optimized & Ready!

✨ Features:
   • Concurrent scanning (3x faster)
   • Smart payload selection
   • Type-safe code
   • Clean architecture
```

### Console (Frontend)
```
✓ Ready in 3.2s
- Local: http://localhost:3000
- Network: http://192.168.x.x:3000
```

### Browser Interface
```
Total Kerentanan: 6
Tingkat Tinggi: 2
Tingkat Medium: 4
```

---

## 🚀 Performance Tips

1. **Pastikan dependencies updated:**
   ```powershell
   cd backend
   python -m pip install --upgrade -r requirements.txt
   ```

2. **Clear cache jika slow:**
   ```powershell
   cd frontend
   Remove-Item .next -Recurse -Force
   npm run dev
   ```

3. **Monitor resources:**
   - Backend: Lihat terminal output
   - Frontend: Buka DevTools → Network tab

---

## 🎉 Ready to Scan!

**Struktur baru:**
- ✅ Clean & organized
- ✅ 3x faster scanning
- ✅ Production-ready
- ✅ Easy to maintain

**Selamat scanning! 🔒**
