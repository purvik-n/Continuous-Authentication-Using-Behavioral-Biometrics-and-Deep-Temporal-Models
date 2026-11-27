@echo off
setlocal enabledelayedexpansion
title TrustLoop High School Expo Demo Mode

:: ==============================================================================
:: TrustLoop: Continuous Behavioral Authentication Platform
:: Expo Demo Mode Launcher (School Students / Class 10 & 12)
:: ==============================================================================

echo.
echo ==============================================================================
echo    TRUSTLOOP EXPO DEMO MODE LAUNCHER
echo ==============================================================================
echo    - Target Audience : High School Visitors (Class 10 and 12)
echo    - Environment     : DEMO_MODE=true
echo    - Zero-Setup      : Auto-seeds Alice Smith with complete 15/15 baseline
echo    - Challenge       : "Can you fool TrustLoop?" 5-batch interactive arena
echo    - Display         : Projector-optimized typography (1366x768 / 1920x1080)
echo    - Kiosk Controls  : 60s idle auto-reset, [R] shortcut, privacy proof panel
echo ==============================================================================
echo.

set DEMO_MODE=true

:: Check if Python is available in PATH
where python >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo.
    echo ==============================================================================
    echo [ERROR] Python is not detected in your system PATH!
    echo ==============================================================================
    echo Python 3.10+ is required to launch TrustLoop.
    echo.
    echo Please install Python from:
    echo   https://www.python.org/downloads/
    echo ==============================================================================
    echo.
    pause
    exit /b 1
)

:: Run start.py in demo mode with full-screen auto-launch
python start.py --demo %*

if %ERRORLEVEL% neq 0 (
    echo.
    echo [NOTICE] TrustLoop Demo Mode exited with code %ERRORLEVEL%.
    pause
)
