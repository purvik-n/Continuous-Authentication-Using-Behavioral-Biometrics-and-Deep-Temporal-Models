#!/usr/bin/env python3
"""
TrustLoop One-Click Enterprise Launcher
========================================
Robust startup script for Windows and cross-platform environments.

Capabilities:
1. Validates Python, Node.js, and Docker installations.
2. Checks Docker Desktop status; attempts auto-start with a 90s timeout.
3. If Docker works: runs 'docker compose up --build -d', verifies health checks, and opens browser.
4. If Docker is missing or fails: automatically falls back to Local Mode (venv, pip, npm, seed, uvicorn+vite).
5. Displays a clean status summary with active ports and endpoints.

Usage:
    python start.py
    run.bat
"""

import os
import sys
import time
import socket
import shutil
import urllib.request
import urllib.error
import subprocess
import webbrowser
import signal

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.join(ROOT_DIR, "backend")
FRONTEND_DIR = os.path.join(ROOT_DIR, "frontend")

# Platform specifics
IS_WIN = sys.platform == "win32"
NPM_CMD = "npm.cmd" if IS_WIN else "npm"
VENV_PYTHON = os.path.join(BACKEND_DIR, "venv", "Scripts", "python.exe") if IS_WIN else os.path.join(BACKEND_DIR, "venv", "bin", "python")

def print_banner():
    banner = """
==============================================================================
   TRUSTLOOP: CONTINUOUS AUTHENTICATION & ZERO-TRUST BEHAVIORAL PLATFORM
==============================================================================
    """
    print(banner.strip() + "\n")

def check_port_in_use(port: int) -> bool:
    """Checks whether a TCP port is currently open and accepting connections."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.6)
        return s.connect_ex(("127.0.0.1", port)) == 0

def clean_port_windows(port: int):
    """Cleanly terminates stale processes listening on the given port on Windows."""
    if not IS_WIN:
        return
    cmd = (
        f"$conns = Get-NetTCPConnection -LocalPort {port} -ErrorAction SilentlyContinue; "
        f"if ($conns) {{ "
        f"  $pids = $conns | Select-Object -ExpandProperty OwningProcess -Unique; "
        f"  foreach ($pid in $pids) {{ "
        f"    if ($pid -gt 4) {{ Stop-Process -Id $pid -Force -ErrorAction SilentlyContinue }} "
        f"  }} "
        f"}}"
    )
    try:
        subprocess.run(["powershell", "-NoProfile", "-Command", cmd], capture_output=True, timeout=5)
    except Exception:
        pass

def poll_endpoint(url: str, max_seconds: int = 60, interval: float = 1.5) -> bool:
    """Polls an HTTP endpoint until it returns a successful HTTP 200 response."""
    start_time = time.time()
    while time.time() - start_time < max_seconds:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "TrustLoopLauncher/1.0"})
            with urllib.request.urlopen(req, timeout=2.0) as resp:
                if resp.status == 200:
                    return True
        except Exception:
            pass
        time.sleep(interval)
    return False

def open_browser(url: str, fullscreen: bool = False):
    """Opens browser, attempting fullscreen/kiosk if requested for expo projector display."""
    if fullscreen:
        if IS_WIN:
            for prog in ["msedge", "chrome"]:
                try:
                    subprocess.Popen([prog, "--start-fullscreen", url], shell=True)
                    return
                except Exception:
                    pass
        elif sys.platform == "darwin":
            try:
                subprocess.Popen(["open", "-a", "Google Chrome", "--args", "--start-fullscreen", url])
                return
            except Exception:
                pass
        else:
            try:
                subprocess.Popen(["google-chrome", "--start-fullscreen", url])
                return
            except Exception:
                pass
    try:
        webbrowser.open(url)
    except Exception:
        pass

def configure_env_file(is_demo: bool = False):
    """Ensures .env exists and configures DEMO_MODE accordingly."""
    env_file = os.path.join(ROOT_DIR, ".env")
    env_example = os.path.join(ROOT_DIR, ".env.example")
    
    lines = []
    if os.path.exists(env_file):
        with open(env_file, "r", encoding="utf-8") as f:
            lines = f.readlines()
    elif os.path.exists(env_example):
        with open(env_example, "r", encoding="utf-8") as f:
            lines = f.readlines()

    demo_found = False
    new_lines = []
    for line in lines:
        if line.strip().startswith("DEMO_MODE="):
            if is_demo:
                new_lines.append("DEMO_MODE=true\n")
            else:
                new_lines.append(line)
            demo_found = True
        else:
            new_lines.append(line)

    if not demo_found and is_demo:
        new_lines.append("\n# High School Expo Demo Mode\nDEMO_MODE=true\n")

    if new_lines:
        with open(env_file, "w", encoding="utf-8") as f:
            f.writelines(new_lines)

def check_prerequisites() -> dict:
    """Checks Python, Node.js, and Docker availability."""
    print("[Step 1/5] Checking System Prerequisites...")

    # Python
    py_ver = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    py_ok = sys.version_info >= (3, 9)
    if py_ok:
        print(f"  [+] Python  : v{py_ver} detected ({sys.executable})")
    else:
        print(f"  [-] Python  : v{py_ver} (Warning: Python 3.10+ recommended)")

    # Node.js
    node_ok = False
    node_ver = "Not found"
    try:
        res = subprocess.run(["node", "-v"], capture_output=True, text=True, shell=True, timeout=5)
        if res.returncode == 0 and res.stdout.strip():
            node_ver = res.stdout.strip()
            node_ok = True
            print(f"  [+] Node.js : {node_ver} detected")
    except Exception:
        pass

    if not node_ok:
        print("  [-] Node.js : Not found in system PATH (Download from: https://nodejs.org/)")

    # NPM
    npm_ok = False
    try:
        res = subprocess.run([NPM_CMD, "-v"], capture_output=True, text=True, shell=True, timeout=5)
        if res.returncode == 0 and res.stdout.strip():
            npm_ver = res.stdout.strip()
            npm_ok = True
            print(f"  [+] NPM     : v{npm_ver} detected")
    except Exception:
        pass

    # Docker CLI
    docker_ok = False
    docker_ver = "Not found"
    docker_exe = shutil.which("docker")
    if docker_exe:
        try:
            res = subprocess.run(["docker", "--version"], capture_output=True, text=True, shell=True, timeout=5)
            if res.returncode == 0:
                docker_ver = res.stdout.strip()
                docker_ok = True
                print(f"  [+] Docker  : {docker_ver} detected")
        except Exception:
            pass

    if not docker_ok:
        print("  [-] Docker  : Docker CLI not found in PATH (Local Standalone Mode will be used)")

    print()
    return {
        "python": py_ok,
        "node": node_ok,
        "npm": npm_ok,
        "docker": docker_ok
    }

def check_and_start_docker() -> bool:
    """Checks if Docker daemon is running; attempts to launch Docker Desktop if needed."""
    print("[Step 2/5] Evaluating Docker Engine & Desktop status...")

    if not shutil.which("docker"):
        print("  [-] Docker CLI not present. Skipping container mode.\n")
        return False

    # 1. Quick test: is docker daemon responding?
    try:
        res = subprocess.run(["docker", "info"], capture_output=True, text=True, timeout=5)
        if res.returncode == 0:
            print("  [+] Docker daemon is running and responsive.\n")
            return True
    except Exception:
        pass

    # 2. Daemon not responding. Check for Docker Desktop application.
    print("  [*] Docker daemon not responding. Checking for Docker Desktop...")
    desktop_candidates = [
        r"C:\Program Files\Docker\Docker\Docker Desktop.exe",
        r"C:\Program Files (x86)\Docker\Docker\Docker Desktop.exe",
    ]
    desktop_path = None
    for p in desktop_candidates:
        if os.path.exists(p):
            desktop_path = p
            break

    if not desktop_path:
        print("  [-] Docker Desktop executable not found in standard paths.")
        print("  [*] Falling back to Local Standalone Mode.\n")
        return False

    # 3. Launch Docker Desktop and wait up to 90 seconds
    print(f"  [*] Launching Docker Desktop from: {desktop_path}")
    try:
        subprocess.Popen([desktop_path], shell=False)
    except Exception as e:
        print(f"  [-] Failed to launch Docker Desktop: {e}")
        return False

    print("  [*] Waiting up to 90 seconds for Docker daemon to become ready...")
    start_wait = time.time()
    while time.time() - start_wait < 90:
        elapsed = int(time.time() - start_wait)
        sys.stdout.write(f"\r  [*] Waiting for Docker engine to initialize... ({elapsed}s / 90s)")
        sys.stdout.flush()
        time.sleep(3)
        try:
            res = subprocess.run(["docker", "info"], capture_output=True, text=True, timeout=4)
            if res.returncode == 0:
                print(f"\n  [+] Docker daemon became ready in {elapsed}s!\n")
                return True
        except Exception:
            pass

    print("\n  [-] Docker Desktop did not start within 90s. Falling back to Local Mode.\n")
    return False

def launch_docker_mode(is_demo: bool = False) -> int:
    """Builds and launches containers with Docker Compose."""
    print("[Step 3/5] Starting TrustLoop via Docker Compose...")

    # Ensure root .env exists and has appropriate DEMO_MODE setting
    configure_env_file(is_demo=is_demo)

    # Clean any colliding local ports
    clean_port_windows(8000)
    clean_port_windows(5173)

    compose_cmd = ["docker", "compose", "up", "--build", "-d"]
    print(f"  [*] Executing: {' '.join(compose_cmd)}")
    try:
        res = subprocess.run(compose_cmd, cwd=ROOT_DIR, check=True)
    except Exception as e:
        print(f"  [-] Docker compose failed: {e}. Falling back to local mode.")
        return 1

    print("\n[Step 4/5] Waiting for Docker health checks to pass...")
    backend_ok = poll_endpoint("http://localhost:8000/health", max_seconds=60)
    frontend_ok = poll_endpoint("http://localhost:5173/", max_seconds=60)

    if backend_ok and frontend_ok:
        print("  [+] Backend health check : HEALTHY (http://localhost:8000/health)")
        print("  [+] Frontend health check: READY   (http://localhost:5173/)")
    else:
        print("  [!] Containers started; some health checks are taking longer than expected.")

    print("\n[Step 5/5] Launching Browser & Readying SOC Console...")
    open_browser("http://localhost:5173", fullscreen=is_demo)

    print_status_summary(mode="Docker Compose Containers" + (" (Demo Mode)" if is_demo else ""), backend_port=8000, frontend_port=5173)
    print("  [TIP] To stop containers, run 'stop.bat' or 'docker compose down'.\n")
    return 0

def launch_local_mode(is_demo: bool = False):
    """Starts TrustLoop natively in local standalone mode."""
    print("[Step 3/5] Preparing Local Standalone Environment...")

    # Configure .env file
    configure_env_file(is_demo=is_demo)

    # 1. Clean any zombie processes on ports
    if check_port_in_use(8000):
        print("  [*] Port 8000 is occupied. Clearing stale process...")
        clean_port_windows(8000)
        time.sleep(1)

    if check_port_in_use(5173):
        print("  [*] Port 5173 is occupied. Clearing stale process...")
        clean_port_windows(5173)
        time.sleep(1)

    # 2. Check or create Python virtual environment
    py_exec = sys.executable
    if os.path.exists(VENV_PYTHON):
        py_exec = VENV_PYTHON
        print(f"  [+] Virtualenv python found: {py_exec}")
    else:
        venv_dir = os.path.join(BACKEND_DIR, "venv")
        print(f"  [*] Creating virtual environment in {venv_dir}...")
        try:
            subprocess.run([sys.executable, "-m", "venv", venv_dir], check=True)
            if os.path.exists(VENV_PYTHON):
                py_exec = VENV_PYTHON
                print(f"  [+] Virtual environment created successfully.")
        except Exception as e:
            print(f"  [-] Virtualenv creation warning: {e}. Using system Python.")

    # 3. Check backend dependencies
    print("  [*] Verifying backend dependencies...")
    try:
        chk = subprocess.run([py_exec, "-c", "import fastapi, uvicorn, sklearn; print('OK')"], capture_output=True, text=True)
        if "OK" not in chk.stdout:
            print("  [*] Installing backend dependencies from requirements.txt...")
            req_path = os.path.join(BACKEND_DIR, "requirements.txt")
            subprocess.run([py_exec, "-m", "pip", "install", "-r", req_path], check=True)
    except Exception as e:
        print(f"  [-] Dependency check warning: {e}")

    # 4. Check frontend node_modules
    frontend_modules = os.path.join(FRONTEND_DIR, "node_modules")
    if not os.path.exists(frontend_modules):
        print("  [*] Installing frontend dependencies (npm install)...")
        try:
            subprocess.run([NPM_CMD, "install"], cwd=FRONTEND_DIR, check=True, shell=True)
        except Exception as e:
            print(f"  [-] npm install warning: {e}")

    # Prepare environment variables
    env = os.environ.copy()
    if is_demo:
        env["DEMO_MODE"] = "true"

    # 5. Seed demo database
    print("\n[Step 4/5] Initializing Database & Seeding Realistic Demo Data...")
    try:
        seed_script = os.path.join(ROOT_DIR, "seed_demo.py")
        cmd = [py_exec, seed_script]
        if is_demo:
            cmd.append("--demo")
        subprocess.run(cmd, check=True, env=env)
    except Exception as e:
        print(f"  [!] Demo seed notice: {e}")

    # 6. Start Backend process
    print("\n[Step 5/5] Launching TrustLoop Services...")
    print("  [*] Launching FastAPI Backend (port 8000)...")
    backend_proc = subprocess.Popen(
        [py_exec, "-m", "uvicorn", "main:app", "--reload", "--port", "8000", "--host", "0.0.0.0"],
        cwd=BACKEND_DIR,
        env=env
    )

    # 7. Start Frontend process
    print("  [*] Launching Vite Frontend Dev Server (port 5173)...")
    frontend_proc = subprocess.Popen(
        [NPM_CMD, "run", "dev"],
        cwd=FRONTEND_DIR,
        shell=True,
        env=env
    )

    # Wait for backend and frontend readiness
    print("  [*] Waiting for services to become responsive...")
    poll_endpoint("http://localhost:8000/health", max_seconds=25)
    poll_endpoint("http://localhost:5173", max_seconds=25)

    # Open browser on landing page
    open_browser("http://localhost:5173", fullscreen=is_demo)

    print_status_summary(mode="Local Standalone (Uvicorn + Vite)" + (" [Demo Mode]" if is_demo else ""), backend_port=8000, frontend_port=5173)
    print("  [INFO] Press Ctrl+C at any time to cleanly stop all services.\n")

    # Graceful shutdown handler
    def shutdown_handler(sig, frame):
        print("\n\n[*] Shutting down TrustLoop services...")
        try:
            backend_proc.terminate()
            frontend_proc.terminate()
        except Exception:
            pass
        clean_port_windows(8000)
        clean_port_windows(5173)
        print("[+] All services stopped cleanly.")
        sys.exit(0)

    signal.signal(signal.SIGINT, shutdown_handler)
    if not IS_WIN:
        signal.signal(signal.SIGTERM, shutdown_handler)

    try:
        while True:
            time.sleep(1)
            if backend_proc.poll() is not None:
                print("[-] Backend process terminated unexpectedly.")
                frontend_proc.terminate()
                break
            if frontend_proc.poll() is not None:
                print("[-] Frontend process terminated unexpectedly.")
                backend_proc.terminate()
                break
    except KeyboardInterrupt:
        shutdown_handler(None, None)

def print_status_summary(mode: str, backend_port: int, frontend_port: int):
    """Prints a clear, formatted status summary table."""
    summary = f"""
==============================================================================
   TRUSTLOOP PLATFORM IS RUNNING ({mode})
==============================================================================
   - Frontend Web UI     : http://localhost:{frontend_port}
   - FastAPI Backend API : http://localhost:{backend_port}
   - Swagger OpenAPI Docs: http://localhost:{backend_port}/docs
   - System Health Check : http://localhost:{backend_port}/health
------------------------------------------------------------------------------
   DEMO CREDENTIALS:
   * Administrator       : admin / admin123        (Full SOC Console)
   * Employee 1          : emp_01 / password123    (Alice Smith - Enrolled)
   * Employee 2          : emp_02 / password456    (Bob Jones - Suspicious)
==============================================================================
"""
    print(summary)

def main():
    print_banner()

    is_demo = "--demo" in sys.argv or "-d" in sys.argv or os.environ.get("DEMO_MODE", "").lower() in ("true", "1", "yes")
    if is_demo:
        os.environ["DEMO_MODE"] = "true"
        print("  >>> [DEMO MODE ACTIVE] Configured for school visitors (Class 10 & 12).")
        print("  >>> Auto-seeding baseline users, enabling 5-batch challenge, and projector layout.\n")

    # 1. Check prerequisites
    prereqs = check_prerequisites()

    if not prereqs["python"]:
        print("[CRITICAL] Python 3.9+ is required. Please install Python and try again.")
        sys.exit(1)

    # 2. Try Docker Mode if Docker CLI is present
    docker_ready = False
    if prereqs["docker"]:
        docker_ready = check_and_start_docker()

    if docker_ready:
        ret = launch_docker_mode(is_demo=is_demo)
        if ret == 0:
            return

    # 3. Fallback to Local Standalone Mode
    if not prereqs["node"] or not prereqs["npm"]:
        print("[WARNING] Node.js or npm is missing. Local frontend requires Node.js v18+.")
        print("          Please install Node.js from https://nodejs.org/ for local development.\n")

    launch_local_mode(is_demo=is_demo)

if __name__ == "__main__":
    main()
