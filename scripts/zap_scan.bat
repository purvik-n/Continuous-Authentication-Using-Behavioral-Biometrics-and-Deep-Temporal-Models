@echo off
REM ==============================================================================
REM TrustLoop - OWASP ZAP Baseline Security Scan (Windows Docker Runner)
REM ==============================================================================
REM This script executes an OWASP ZAP baseline scan via Docker against the running
REM TrustLoop FastAPI backend on port 8000 using host.docker.internal.
REM Reports are saved in docs/security/ as zap_report.html and zap_report.json.
REM ==============================================================================

setlocal enabledelayedexpansion

echo [TrustLoop Security Scan] Checking backend connectivity on port 8000...
powershell -Command "try { $res = Invoke-WebRequest -Uri 'http://127.0.0.1:8000/docs' -UseBasicParsing -TimeoutSec 3; exit 0 } catch { exit 1 }"
if %ERRORLEVEL% neq 0 (
    echo [WARNING] Backend is not currently running on port 8000!
    echo Please start TrustLoop in another terminal first:
    echo   python start.py
    echo or:
    echo   run.bat
    exit /b 1
)

echo [TrustLoop Security Scan] Backend confirmed active on port 8000.
echo [TrustLoop Security Scan] Ensuring docs/security directory exists...
if not exist docs\security mkdir docs\security

echo [TrustLoop Security Scan] Pulling latest OWASP ZAP Docker image (zaproxy/zap-stable)...
docker pull zaproxy/zap-stable:latest

echo [TrustLoop Security Scan] Running OWASP ZAP Baseline Scan against http://host.docker.internal:8000 ...
docker run --rm ^
    -v "%cd%\docs\security:/zap/wrk/:rw" ^
    zaproxy/zap-stable zap-baseline.py ^
    -t http://host.docker.internal:8000 ^
    -g gen.conf ^
    -r zap_report.html ^
    -J zap_report.json ^
    -I

echo.
echo [TrustLoop Security Scan] Scan completed!
echo Reports written to:
echo   - HTML: docs\security\zap_report.html
echo   - JSON: docs\security\zap_report.json
if exist docs\security\zap_report.json copy /Y docs\security\zap_report.json frontend\public\zap_report.json >nul
echo   - Dashboard Feed: frontend\public\zap_report.json synced.
echo.
pause
