@echo off
:: OWASP Scanner - Start All Services
:: Menjalankan Backend (Flask) dan Frontend (Next.js)

echo.
echo ========================================================
echo.
echo      OWASP Web Security Scanner v2.0
echo.
echo ========================================================
echo.

echo [*] Starting Full Stack Application...
echo.

:: Check if directories exist
if not exist "backend" (
    echo [ERROR] backend folder not found!
    echo Please run this script from the project root directory.
    pause
    exit /b 1
)

if not exist "frontend" (
    echo [ERROR] frontend folder not found!
    echo Please run this script from the project root directory.
    pause
    exit /b 1
)

echo [*] Checking dependencies...
echo.

:: Start Backend in new window
echo [*] Starting Backend API (Flask)...
echo     URL: http://localhost:5000
start "OWASP Scanner - Backend API" cmd /k "cd backend && python server.py"

:: Wait for backend to start
timeout /t 3 /nobreak > nul

echo     [OK] Backend started!
echo.

:: Start Frontend in new window
echo [*] Starting Frontend UI (Next.js)...
echo     URL: http://localhost:3000
start "OWASP Scanner - Frontend UI" cmd /k "cd frontend && npm run dev"

:: Wait for frontend to start
timeout /t 5 /nobreak > nul

echo     [OK] Frontend started!
echo.
echo ========================================================
echo.
echo [SUCCESS] Kedua server sudah berjalan!
echo.
echo Server Information:
echo   - Backend API  : http://localhost:5000
echo   - Frontend UI  : http://localhost:3000
echo   - API Docs     : http://localhost:5000/api/docs
echo.
echo [*] Opening browser...
timeout /t 2 /nobreak > nul

:: Open browser
start http://localhost:3000

echo.
echo ========================================================
echo.
echo Instructions:
echo   * 2 Command Prompt windows opened (Backend and Frontend)
echo   * Do NOT close those windows!
echo   * To stop: Close the CMD windows or press CTRL+C
echo.
echo Quick Test:
echo   1. Enter URL: http://testphp.vulnweb.com
echo   2. Click 'Scan Now'
echo   3. View results!
echo.
echo WARNING: Only scan websites you own or have permission!
echo.
echo ========================================================
echo.
echo Happy Scanning!
echo.
pause
