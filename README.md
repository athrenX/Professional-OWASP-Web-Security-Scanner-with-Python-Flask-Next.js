# 🔒 Pemindai Keamanan Web Otomatis OWASP

Alat penilaian keamanan web otomatis tingkat profesional yang melakukan pemindaian kerentanan komprehensif berdasarkan risiko keamanan OWASP Top 10. Dibangun dengan Python untuk tujuan pendidikan dan pengujian keamanan resmi.

![Versi Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![Lisensi](https://img.shields.io/badge/license-MIT-green.svg)
![Keamanan](https://img.shields.io/badge/security-OWASP-red.svg)

## 📋 Ikhtisar

Pemindai keamanan berbasis CLI ini melakukan penilaian kerentanan otomatis pada aplikasi web, mendeteksi kelemahan keamanan umum termasuk:

- Header keamanan yang hilang
- Kerentanan Injeksi SQL
- Kerentanan Cross-Site Scripting (XSS)
- Pembuatan laporan HTML otomatis

Sempurna untuk mahasiswa cybersecurity, insinyur keamanan junior, dan ethical hacker yang belajar pengujian keamanan aplikasi web.

## ✨ Fitur

### 🛡️ Analisis Header Keamanan
- Mendeteksi header keamanan HTTP penting yang hilang:
  - `X-Frame-Options` - Perlindungan clickjacking
  - `Content-Security-Policy` - Pencegahan serangan XSS dan injeksi
  - `X-Content-Type-Options` - Perlindungan MIME-sniffing
  - `Strict-Transport-Security` - Pemaksaan HTTPS
  - `X-XSS-Protection` - Filter XSS tingkat browser
  - `Referrer-Policy` - Kontrol informasi referrer

### 💉 Deteksi Injeksi SQL
- Menguji beberapa payload injeksi SQL
- Mendeteksi pesan kesalahan database
- Mengidentifikasi parameter query yang rentan
- Mendukung berbagai jenis database (MySQL, PostgreSQL, MSSQL, Oracle)

### ⚡ Deteksi Cross-Site Scripting (XSS)
- Menguji kerentanan XSS reflected
- Variasi payload XSS beragam
- Pengujian event handler dan protokol JavaScript
- Vektor XSS spesifik HTML5

### 📊 Laporan HTML Profesional
- Desain HTML modern dan responsif
- Pengkodean warna berdasarkan tingkat keparahan (Tinggi/Menengah/Rendah)
- Deskripsi kerentanan terperinci
- Rekomendasi keamanan
- Timestamp dan metadata pemindaian

## 🚀 Instalasi

### Prasyarat
- Python 3.7 atau lebih tinggi
- pip (pengelola paket Python)

### Instruksi Pengaturan

1. **Clone atau unduh repositori**
```bash
cd owasp-web-scanner
```

2. **Buat virtual environment (disarankan)**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. **Instal dependensi**
```bash
pip install -r requirements.txt
```

## 💻 Penggunaan

### Pemindaian Dasar

```bash
python scanner.py <url_target>
```

### Contoh

**Pindai website pengujian yang rentan:**
```bash
python scanner.py http://testphp.vulnweb.com
```

**Pindai dengan parameter tertentu:**
```bash
python scanner.py http://testphp.vulnweb.com/artists.php?artist=1
```

**Pindai server pengembangan lokal:**
```bash
python scanner.py http://localhost:8080
```

## 📸 Contoh Output

```
╔═══════════════════════════════════════════════════════════╗
║       Pemindai Keamanan Web Otomatis v1.0.0              ║
║          Pemindai Kerentanan OWASP Top 10                ║
╚═══════════════════════════════════════════════════════════╝

Target: http://testphp.vulnweb.com
Pemindaian dimulai pada: 2026-02-28 15:30:45

Memindai header keamanan...
  ✗ X-Frame-Options: TIDAK ADA
  ✗ Content-Security-Policy: TIDAK ADA
  ✓ X-Content-Type-Options: nosniff

Menguji kerentanan Injeksi SQL...
  ⚠ Potensi SQLi dengan payload: ' OR '1'='1
    Pola terdeteksi: mysql syntax error

Menguji kerentanan XSS...
  ⚠ Potensi XSS dengan payload: <script>alert(1)</script>

============================================================
RINGKASAN PEMINDAIAN
============================================================
Total Kerentanan Ditemukan: 5
  Tingkat Tinggi: 2
  Tingkat Menengah: 3

⚠ 5 kerentanan terdeteksi!

Membuat laporan HTML...
Laporan disimpan di: laporan_keamanan_20260228_153052.html
```

## 📁 Struktur Proyek

```
owasp-web-scanner/
│
├── scanner.py          # Mesin pemindai utama dan orkestrasi
├── payloads.py         # Payload pengujian keamanan (SQLi, XSS)
├── reporter.py         # Modul pembuatan laporan HTML
├── utils.py            # Fungsi utilitas dan helper
├── requirements.txt    # Dependensi Python
└── README.md          # Dokumentasi proyek
```

## 🎯 Implementasi Teknis

### Arsitektur
- **Desain Modular**: Pemisahan concern dengan modul khusus
- **Penanganan Kesalahan**: Penanganan exception yang kuat untuk masalah jaringan
- **Timeout yang Dapat Dikonfigurasi**: Mencegah hang pada target yang tidak responsif
- **Cross-Platform**: Bekerja di Windows, Linux, dan macOS

### Metodologi Pengujian Keamanan
1. **Reconnaissance**: Analisis header dan fingerprinting server
2. **Deteksi Kerentanan**: Injeksi payload dan analisis respons
3. **Pencocokan Pola**: Deteksi berbasis error dan reflection
4. **Pelaporan**: Dokumentasi komprehensif dengan panduan remediasi

## 🛠️ Kustomisasi

### Menambahkan Payload Kustom

Edit `payloads.py` untuk menambahkan payload pengujian Anda sendiri:

```python
SQL_PAYLOADS = [
    "' OR '1'='1",
    "payload_kustom_anda_disini",
]

XSS_PAYLOADS = [
    "<script>alert(1)</script>",
    "payload_xss_kustom_anda",
]
```

### Menyesuaikan Timeout Pemindaian

Modifikasi parameter timeout di `scanner.py`:

```python
scanner = WebSecurityScanner(target_url, timeout=15)  # 15 detik
```

## ⚠️ Penyangkalan Hukum

**PENTING: BACA DENGAN SEKSAMA**

Alat ini disediakan **HANYA UNTUK TUJUAN PENDIDIKAN** dan pengujian keamanan resmi. 

### Anda HARUS:
- ✅ Mendapatkan izin tertulis eksplisit sebelum memindai sistem apa pun
- ✅ Hanya menguji sistem yang Anda miliki atau memiliki otorisasi untuk menguji
- ✅ Mematuhi semua hukum dan peraturan yang berlaku
- ✅ Menggunakan secara bertanggung jawab dan etis

### Anda TIDAK BOLEH:
- ❌ Memindai sistem tanpa otorisasi
- ❌ Menggunakan untuk tujuan jahat
- ❌ Melanggar undang-undang penipuan dan penyalahgunaan komputer
- ❌ Merusak atau mengganggu sistem atau jaringan

**Akses tidak sah ke sistem komputer adalah ilegal.** Pengembang tidak bertanggung jawab atas penyalahgunaan alat ini.

## 🎓 Sumber Belajar

### Sumber OWASP
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Panduan Pengujian OWASP](https://owasp.org/www-project-web-security-testing-guide/)
- [Seri Cheat Sheet OWASP](https://cheatsheetseries.owasp.org/)

### Platform Latihan yang Disarankan
- [OWASP WebGoat](https://owasp.org/www-project-webgoat/)
- [DVWA (Damn Vulnerable Web Application)](http://www.dvwa.co.uk/)
- [HackTheBox](https://www.hackthebox.eu/)
- [TryHackMe](https://tryhackme.com/)

## 🚧 Peningkatan di Masa Depan

Fitur yang direncanakan untuk rilis mendatang:

- [ ] Deteksi directory traversal
- [ ] Pengujian injeksi perintah
- [ ] Analisis token CSRF
- [ ] Pengujian konfigurasi SSL/TLS
- [ ] Enumerasi subdomain
- [ ] Kemampuan pemindaian port
- [ ] Pengujian endpoint API
- [ ] Format laporan JSON/XML
- [ ] Pemindaian multi-threaded
- [ ] Rate limiting dan throttling

## 🤝 Kontribusi

Kontribusi diterima! Ini adalah proyek pendidikan yang sempurna untuk:
- Peneliti keamanan
- Mahasiswa cybersecurity
- Ethical hacker
- Pengembang Python yang tertarik pada keamanan

### Cara Berkontribusi
1. Fork repositori
2. Buat branch fitur
3. Buat perbaikan Anda
4. Submit pull request

## 📜 Lisensi

Proyek ini dilisensikan di bawah Lisensi MIT - lihat file LICENSE untuk detail.

## 👨‍💻 Penulis

Dibuat oleh Profesional Cybersecurity  
**Untuk tujuan pendidikan dan pengujian keamanan resmi**

---

## 🎯 Kasus Penggunaan

### Untuk Mahasiswa
- Pelajari kerentanan OWASP Top 10
- Memahami pengujian keamanan aplikasi web
- Bangun proyek portofolio untuk lamaran pekerjaan

### Untuk Profesional Keamanan
- Penilaian kerentanan cepat
- Alat pelatihan dan demonstrasi
- Framework dasar untuk pemindai keamanan kustom

### Untuk Pengembang
- Uji aplikasi Anda sendiri
- Pelajari praktik pengkodean yang aman
- Memahami kerentanan umum

---

**⭐ Jika Anda merasa proyek ini berguna, silakan beri bintang di GitHub!**

**🔐 Ingat: Selalu praktikkan ethical hacking dan dapatkan otorisasi yang tepat sebelum menguji sistem apa pun.**
