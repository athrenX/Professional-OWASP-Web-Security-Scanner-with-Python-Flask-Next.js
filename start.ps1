# OWASP Web Security Scanner - One-Click Launcher
# Menjalankan Backend + Frontend sekaligus

Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "  OWASP Web Security Scanner v2.0" -ForegroundColor Cyan
Write-Host "  Backend + Frontend Launcher" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "Starting Full Stack Application..." -ForegroundColor Green
Write-Host ""

# Get current directory
$projectRoot = $PSScriptRoot
if (-not $projectRoot) {
    $projectRoot = Get-Location
}

# Check if backend and frontend directories exist
if (-Not (Test-Path "$projectRoot\backend")) {
    Write-Host "Error: backend folder not found!" -ForegroundColor Red
    Write-Host "Please run this script from the project root directory." -ForegroundColor Yellow
    pause
    exit 1
}

if (-Not (Test-Path "$projectRoot\frontend")) {
    Write-Host "Error: frontend folder not found!" -ForegroundColor Red
    Write-Host "Please run this script from the project root directory." -ForegroundColor Yellow
    pause
    exit 1
}

Write-Host "Checking dependencies..." -ForegroundColor Yellow
Write-Host ""

# Start Backend in new window
Write-Host "Starting Backend API (Flask)..." -ForegroundColor Magenta
Write-Host "   URL: http://localhost:5000" -ForegroundColor White

$backendScript = @"
Set-Location '$projectRoot\backend'
Write-Host 'Backend API Server' -ForegroundColor Cyan
Write-Host ''
python server.py
"@

Start-Process powershell -ArgumentList "-NoExit", "-Command", $backendScript

Start-Sleep -Seconds 3
Write-Host "   Backend started in new window!" -ForegroundColor Green
Write-Host ""

# Start Frontend in new window  
Write-Host "Starting Frontend UI (Next.js)..." -ForegroundColor Magenta
Write-Host "   URL: http://localhost:3000" -ForegroundColor White

$frontendScript = @"
Set-Location '$projectRoot\frontend'
Write-Host 'Frontend UI Server' -ForegroundColor Cyan
Write-Host ''
npm run dev
"@

Start-Process powershell -ArgumentList "-NoExit", "-Command", $frontendScript

Start-Sleep -Seconds 5
Write-Host "   Frontend started in new window!" -ForegroundColor Green
Write-Host ""

Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "SUKSES! Kedua server sudah berjalan!" -ForegroundColor Green -BackgroundColor DarkGreen
Write-Host ""
Write-Host "Server Information:" -ForegroundColor Cyan
Write-Host "   Backend API  : http://localhost:5000" -ForegroundColor White
Write-Host "   Frontend UI  : http://localhost:3000" -ForegroundColor White  
Write-Host "   API Docs     : http://localhost:5000/api/docs" -ForegroundColor White
Write-Host ""

Write-Host "Opening browser..." -ForegroundColor Yellow
Start-Sleep -Seconds 2
Start-Process "http://localhost:3000"

Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Petunjuk:" -ForegroundColor Yellow
Write-Host "   - Browser akan terbuka otomatis" -ForegroundColor White
Write-Host "   - 2 PowerShell window baru (Backend dan Frontend)" -ForegroundColor White
Write-Host "   - JANGAN tutup kedua window tersebut!" -ForegroundColor Red
Write-Host "   - Untuk stop: Tutup PowerShell windows atau tekan CTRL+C" -ForegroundColor White
Write-Host ""
Write-Host "Quick Test:" -ForegroundColor Yellow
Write-Host "   1. Masukkan URL: http://testphp.vulnweb.com" -ForegroundColor White
Write-Host "   2. Klik 'Scan Now'" -ForegroundColor White
Write-Host "   3. Lihat hasil!" -ForegroundColor White
Write-Host ""
Write-Host "Penting:" -ForegroundColor Red
Write-Host "   Hanya scan website yang Anda miliki atau punya izin!" -ForegroundColor Yellow
Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Happy Scanning! Tekan tombol apapun untuk keluar..." -ForegroundColor Green
Write-Host ""

$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
