# Script untuk menjalankan OWASP Web Scanner
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   OWASP Web Scanner - Development" -ForegroundColor Cyan  
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Pindah ke directory web-version
Set-Location -Path "E:\Cyber\CYBER\owasp-web-scanner\web-version"

Write-Host "Starting Next.js server..." -ForegroundColor Green
Write-Host "Server akan berjalan di: http://localhost:3000" -ForegroundColor Yellow
Write-Host ""
Write-Host "Tekan Ctrl+C untuk menghentikan server" -ForegroundColor Red
Write-Host ""

# Jalankan npm dev
npm run dev
