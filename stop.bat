@echo off
setlocal enabledelayedexpansion
title TrustLoop - Clean Service Stopper

echo ==============================================================================
echo               Stopping TrustLoop Services Cleanly
echo ==============================================================================
echo.

:: 1. If Docker Compose is running, stop containers
where docker >nul 2>nul
if %ERRORLEVEL% equ 0 (
    echo [*] Checking for running Docker containers...
    docker compose down 2>nul
    if %ERRORLEVEL% equ 0 (
        echo [+] Docker containers stopped successfully.
    )
)

:: 2. Terminate any local processes on port 8000 (Backend) and port 5173 (Frontend)
echo [*] Terminating local backend (port 8000) and frontend (port 5173) processes...
powershell -NoProfile -Command ^
  "$ports = @(8000, 5173); " ^
  "foreach ($p in $ports) { " ^
  "  $conns = Get-NetTCPConnection -LocalPort $p -ErrorAction SilentlyContinue; " ^
  "  if ($conns) { " ^
  "    $pids = $conns | Select-Object -ExpandProperty OwningProcess -Unique; " ^
  "    foreach ($procId in $pids) { " ^
  "      if ($procId -gt 4) { " ^
  "        try { " ^
  "          Stop-Process -Id $procId -Force -ErrorAction SilentlyContinue; " ^
  "          Write-Host ('[+] Cleaned process PID ' + $procId + ' on port ' + $p); " ^
  "        } catch {} " ^
  "      } " ^
  "    } " ^
  "  } " ^
  "}"

echo.
echo ==============================================================================
echo [+] All TrustLoop services have been cleanly stopped.
echo ==============================================================================
echo.
ping -n 3 127.0.0.1 >nul
