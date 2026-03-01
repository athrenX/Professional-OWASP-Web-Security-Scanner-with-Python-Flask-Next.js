# Run all development checks
# Usage: .\run-checks.ps1

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  OWASP Scanner - Development Checks" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

$passed = 0
$failed = 0

# 1. Run tests
Write-Host "Running Unit Tests..." -ForegroundColor Yellow
python -m pytest tests/ -v
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Tests PASSED`n" -ForegroundColor Green
    $passed++
} else {
    Write-Host "✗ Tests FAILED`n" -ForegroundColor Red
    $failed++
}

# 2. Type checking
Write-Host "Running Type Checking..." -ForegroundColor Yellow
mypy backend/
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Type checking PASSED`n" -ForegroundColor Green
    $passed++
} else {
    Write-Host "✗ Type checking FAILED`n" -ForegroundColor Red
    $failed++
}

# 3. Linting
Write-Host "Running Linter..." -ForegroundColor Yellow
flake8 backend/
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Linting PASSED`n" -ForegroundColor Green
    $passed++
} else {
    Write-Host "✗ Linting FAILED`n" -ForegroundColor Red
    $failed++
}

# 4. Format check
Write-Host "Checking Code Format..." -ForegroundColor Yellow
black --check backend/
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Format check PASSED`n" -ForegroundColor Green
    $passed++
} else {
    Write-Host "✗ Format check FAILED`n" -ForegroundColor Red
    Write-Host "  Run 'black backend/' to auto-format`n" -ForegroundColor Yellow
    $failed++
}

# Summary
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  SUMMARY" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "✓ Passed: $passed" -ForegroundColor Green
Write-Host "✗ Failed: $failed" -ForegroundColor Red
Write-Host "========================================`n" -ForegroundColor Cyan

if ($failed -eq 0) {
    Write-Host "🎉 All checks passed! Code is clean!" -ForegroundColor Green
    exit 0
} else {
    Write-Host "⚠️  $failed check(s) failed." -ForegroundColor Red
    exit 1
}
