@echo off
setlocal enabledelayedexpansion
title TrustLoop Platform Launcher

:: ==============================================================================
:: TrustLoop: Continuous Behavioral Authentication & Zero-Trust Network Guard
:: Windows One-Click Launcher (Supports --demo option or run_demo.bat)
:: ==============================================================================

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
    echo.
    echo IMPORTANT: Make sure to check the box "Add Python to PATH" during installation.
    echo ==============================================================================
    echo.
    pause
    exit /b 1
)

:: Run start.py with all arguments
python start.py %*

if %ERRORLEVEL% neq 0 (
    echo.
    echo [NOTICE] TrustLoop launcher exited with code %ERRORLEVEL%.
    pause
)
