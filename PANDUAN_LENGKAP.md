# 🚀 PANDUAN LENGKAP - OWASP Web Scanner

## ✅ LANGKAH-LANGKAH MENJALANKAN

### 📌 **PENTING:** Anda butuh 2 Terminal yang berjalan bersamaan!

---

## 🔧 TERMINAL 1: API Backend (Python)

```powershell
# 1. Buka PowerShell pertama
# 2. Jalankan perintah ini:

cd e:\Cyber\CYBER\owasp-web-scanner\api
python server.py
```

**Tunggu sampai muncul:**
```
🚀 OWASP Scanner API Backend
📡 Running on http://localhost:5000
⚡ Ready to scan!
```

✅ **Jangan tutup terminal ini!** Biarkan tetap berjalan.

---

## 🌐 TERMINAL 2: Frontend Web (Next.js)

```powershell
# 1. Buka PowerShell KEDUA (terminal baru)
# 2. Jalankan perintah ini:

cd e:\Cyber\CYBER\owasp-web-scanner\web-version
npm run dev
```

**Tunggu sampai muncul:**
```
✓ Ready in 8.6s
- Local: http://localhost:3000
```

✅ **Jangan tutup terminal ini!** Biarkan tetap berjalan.

---

## 🎯 Akses Web Scanner

**Buka browser dan pergi ke:**
```
http://localhost:3000
```

---

## 🧪 Test API (Opsional)

Sebelum menggunakan web interface, Anda bisa test API terlebih dahulu:

```powershell
# Buka file test di browser
start e:\Cyber\CYBER\owasp-web-scanner\test-api.html
```

Klik tombol:
1. **"Test Health Endpoint"** → Cek API berjalan
2. **"Test Scan Endpoint"** → Test scanning langsung

---

## ✨ Cara Menggunakan Web Scanner

1. **Masukkan URL target** di form input
   - Contoh: `http://testphp.vulnweb.com`

2. **Klik "Mulai Pemindaian"**

3. **Tunggu 10-30 detik**
   - Scanner akan mengecek header keamanan
   - Test SQL Injection
   - Test XSS

4. **Lihat hasil ASLI!**
   - Summary kerentanan
   - Detail header keamanan
   - Daftar kerentanan yang ditemukan
   - Rekomendasi perbaikan

---

## 🌍 Website untuk Testing (Legal & Aman)

```
http://testphp.vulnweb.com
http://demo.testfire.net
http://zero.webappsecurity.com
```

---

## ⚠️ Troubleshooting

### ❌ Error: "Could not connect to API"
**Solusi:** Pastikan API Backend (Terminal 1) berjalan di port 5000

### ❌ Error: "CORS policy"
**Solusi:** Pastikan Flask-CORS terinstall:
```powershell
cd e:\Cyber\CYBER\owasp-web-scanner\api
python -m pip install flask-cors
```

### ❌ Frontend tidak muncul
**Solusi:** Pastikan npm dependencies terinstall:
```powershell
cd e:\Cyber\CYBER\owasp-web-scanner\web-version
npm install
```

---

## 🛑 Cara Menghentikan

1. **Terminal 1 (API):** Tekan `Ctrl + C`
2. **Terminal 2 (Frontend):** Tekan `Ctrl + C`

---

## 📊 Perbedaan Data Dummy vs Real Scanning

### ❌ **SEBELUM (Dummy):**
- Semua website → 6 kerentanan
- Hasil selalu sama
- Tidak scan sungguhan

### ✅ **SEKARANG (Real Scanning):**
- **Setiap website berbeda**
- Scan header keamanan ASLI
- Test SQL Injection ASLI
- Test XSS ASLI
- **Hasil akurat & real-time**

---

## 🎉 SELAMAT MENCOBA!

**Proyek Anda sekarang:**
- ✅ Full-stack (Python + Next.js)
- ✅ UI/UX Modern
- ✅ Real scanning engine
- ✅ Siap untuk portfolio
- ✅ Siap di-deploy ke Vercel (Frontend) + Heroku (Backend)

---

**Dibuat dengan ❤️ untuk pendidikan cybersecurity**
