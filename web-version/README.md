# 🔒 OWASP Web Scanner - Versi Web

Pemindai Keamanan Web OWASP dengan UI/UX Modern - Versi Web App yang dapat di-hosting di Vercel.

## 🚀 Cara Menjalankan Lokal

### 1. Instal Node.js
Pastikan Node.js versi 18+ terinstal:
```bash
node --version
```

### 2. Instal Dependencies
```bash
npm install
# atau
yarn install
```

### 3. Jalankan Development Server
```bash
npm run dev
# atau
yarn dev
```

Buka [http://localhost:3000](http://localhost:3000) di browser.

## 📦 Deploy ke Vercel

### Metode 1: Deploy via Vercel CLI

1. **Instal Vercel CLI**
```bash
npm install -g vercel
```

2. **Login ke Vercel**
```bash
vercel login
```

3. **Deploy**
```bash
vercel
```

Ikuti instruksi di terminal.

### Metode 2: Deploy via GitHub + Vercel Dashboard

1. **Push ke GitHub**
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/username/owasp-web-scanner.git
git push -u origin main
```

2. **Connect ke Vercel**
- Pergi ke [vercel.com](https://vercel.com)
- Login dengan GitHub
- Klik "New Project"
- Import repository GitHub Anda
- Klik "Deploy"

### Metode 3: Deploy dengan Vercel Button

Klik tombol di bawah untuk deploy langsung:

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/username/owasp-web-scanner)

## 🛠️ Teknologi yang Digunakan

- **Next.js 14** - React Framework
- **React 18** - UI Library
- **TypeScript** - Type Safety
- **Tailwind CSS** - Styling
- **Lucide React** - Icons

## 📁 Struktur Project

```
web-version/
├── app/
│   ├── layout.tsx          # Root layout
│   ├── page.tsx            # Homepage
│   └── globals.css         # Global styles
├── components/
│   ├── ScanForm.tsx        # Form input URL
│   ├── ScanResults.tsx     # Tampilan hasil scan
│   └── FeatureCard.tsx     # Card fitur
├── public/                 # Static assets
├── package.json            # Dependencies
├── tailwind.config.js      # Tailwind config
├── tsconfig.json           # TypeScript config
└── next.config.js          # Next.js config
```

## 🎨 Fitur UI/UX

✅ **Modern & Responsive Design**
- Gradient colors (Purple & Blue theme)
- Smooth animations
- Mobile-friendly layout

✅ **Interactive Components**
- Real-time form validation
- Loading animations
- Smooth transitions

✅ **User-Friendly**
- Clear error messages
- Example URLs provided
- Intuitive navigation

✅ **Professional Look**
- Clean typography
- Consistent spacing
- Beautiful color scheme

## 🔧 Konfigurasi Environment (Opsional)

Buat file `.env.local` untuk konfigurasi:

```env
NEXT_PUBLIC_API_URL=https://your-backend-api.com
```

## 📝 Catatan Penting

⚠️ **Versi web ini menggunakan data dummy untuk demonstrasi.**

Untuk versi production yang lengkap, Anda perlu:

1. **Backend API** - Buat API endpoint untuk melakukan scanning sebenarnya
2. **Database** - Simpan hasil scanning
3. **Authentication** - Tambah sistem login untuk keamanan
4. **Rate Limiting** - Batasi jumlah scan per user

## 🌐 URL Deployment

Setelah deploy berhasil, aplikasi akan tersedia di:
```
https://your-project-name.vercel.app
```

## 📧 Support

Untuk pertanyaan atau masalah, silakan buat issue di GitHub repository.

---

**Dibuat dengan ❤️ untuk tujuan pendidikan dan keamanan web**
