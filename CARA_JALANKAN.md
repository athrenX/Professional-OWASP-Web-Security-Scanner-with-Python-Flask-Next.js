# 🔧 Cara Menjalankan OWASP Web Scanner (Full Stack)

## 📋 Langkah-langkah:

### 1️⃣ **Jalankan API Backend (Python)**

Buka Terminal PowerShell PERTAMA:

```powershell
cd e:\Cyber\CYBER\owasp-web-scanner\api
python -m pip install -r requirements.txt
python server.py
```

Tunggu sampai muncul:
```
🚀 OWASP Scanner API Backend
📡 Running on http://localhost:5000
⚡ Ready to scan!
```

### 2️⃣ **Jalankan Frontend (Next.js)**

Buka Terminal PowerShell KEDUA:

```powershell
cd e:\Cyber\CYBER\owasp-web-scanner\web-version
npm run dev
```

Tunggu sampai muncul:
```
✓ Ready in 7.4s
- Local: http://localhost:3000
```

### 3️⃣ **Buka Browser**

Buka: **http://localhost:3000**

---

## 🎯 Cara Cepat dengan Batch File:

### Terminal 1 - API Backend:
```powershell
cd e:\Cyber\CYBER\owasp-web-scanner\api
.\start-api.bat
```

### Terminal 2 - Frontend:
```powershell
cd e:\Cyber\CYBER\owasp-web-scanner\web-version
.\start.bat
```

---

## ✅ Sekarang Scanning ASLI!

- ✅ **Data REAL** dari Python scanner
- ✅ **Header keamanan** dicek langsung ke website target
- ✅ **SQL Injection** ditest dengan payload asli
- ✅ **XSS** ditest dengan payload asli
- ✅ **Hasil berbeda** untuk setiap website

---

## 📝 Catatan:

- **2 Terminal** harus berjalan bersamaan
- Backend di port **5000**, Frontend di port **3000**
- Jika error CORS, pastikan Flask-CORS terinstall
