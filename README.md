# 🛡️ TrustLoop: Continuous Zero-Trust Authentication via Behavioral Biometrics

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.103%2B-009688.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18%2B-61DAFB.svg)](https://reactjs.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.0%2B-3178C6.svg)](https://www.typescriptlang.org/)
[![Vite](https://img.shields.io/badge/Vite-5.0%2B-646CFF.svg)](https://vitejs.dev/)
[![Pytest](https://img.shields.io/badge/Pytest-42%2F42%20Passing-success.svg)](pytest_report.json)
[![OWASP ZAP](https://img.shields.io/badge/OWASP%20ZAP-Baseline%20Passed-green.svg)](docs/security/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **TrustLoop** is an open-core, enterprise-ready **Continuous Behavioral Authentication Platform**. It replaces the dangerous assumption that a login token guarantees identity forever with an unbroken, privacy-preserving chain of real-time behavioral verification.

---

## 📖 The Story of the Empty Chair

Consider a familiar enterprise scenario:

> At 9:00 AM, Alice sits down at her workstation. She enters her 16-character master password, taps her hardware FIDO2 security key, and logs into her corporate dashboard. Her identity provider marks her as **authenticated** and issues an 8-hour JSON Web Token (JWT).
>
> At 9:15 AM, Alice walks down the hall to grab a coffee. An unauthorized coworker glances at her unlocked terminal and sits in her chair. 
> 
> At 11:30 AM, an adversary using infostealer malware extracts Alice’s active session cookie and injects it into a browser located in Frankfurt.
>
> To traditional perimeter security, **nothing is wrong**. The cookie is valid. The token is cryptographically signed. The user passed 2FA. The front gate opened, and no one ever checked the chair again.

**TrustLoop was engineered to solve the problem of the empty chair.** 

Rather than viewing authentication as a one-time gate check, TrustLoop treats trust as a **decaying physical quantity** that must be continuously earned through human interaction. Every individual’s neuro-muscular typing cadence—the exact millisecond hold time of a key (*dwell*) and the rhythm between letters (*flight*)—alongside their cursor kinematics (velocity, curvature, acceleration jitter), is as unique as a signature.

When an impostor sits at Alice's keyboard or an automation bot replays her session, TrustLoop’s real-time Isolation Forest engine detects the kinematic shift within seconds, lowers the trust score, triggers a graduated step-up challenge, and locks the session before data exfiltration occurs.

---

## 🏛️ System Architecture

```mermaid
flowchart TD
    subgraph Client ["Client Browser (React + TypeScript + Vite)"]
        UI["User Interactions (Workspace, Kanban, Forms)"] --> CAP["Silent Behavioral Hooks (useBiometrics.ts)"]
        CAP -->|Micro-Dwell & Flight Intervals| VEC["Privacy Vectorizer (Zero Keylogging)"]
        CAP -->|Curvature, Velocity & Jerk| VEC
        VEC -->|Rolling 2s Spatiotemporal Vectors| WS_CLIENT["WebSocket Telemetry Streamer"]
    end

    subgraph Backend ["FastAPI Continuous Trust Engine"]
        WS_ENDPOINT["WebSocket Gateway: /ws/session/{id}"] <--> WS_CLIENT
        WS_ENDPOINT --> DISPATCH["Biometrics & Telemetry Dispatcher"]
        
        subgraph Models ["Multi-Modal Anomaly Ensemble"]
            IF["Isolation Forest (scikit-learn)"]
            MSD["Manhattan Scaled Distance (MSD)"]
            GMM["Gaussian Mixture Model (GMM)"]
        end
        
        subgraph Network ["Continuous Network Watcher"]
            GEO["Haversine Impossible Travel (>900 km/h)"]
            TOR["Tor Exit Node & VPN Detector"]
            LAT["RTT Network Latency & Jitter Tracker"]
        end
        
        DISPATCH --> Models
        DISPATCH --> Network
        
        Models --> FUSE["Temporal Trust Score Fusion Engine"]
        Network --> FUSE
        
        FUSE --> GRAD["Graduated Response Controller"]
        GRAD -->|Score >= 75%| ST_MON["STATE: MONITOR (Silent Protection)"]
        GRAD -->|50% <= Score < 75%| ST_STEP["STATE: STEP-UP (Password Re-Entry)"]
        GRAD -->|Score < 50%| ST_LOCK["STATE: LOCK (Workstation Isolation)"]
        
        GRAD --> EXPLAIN["Explainability Engine (Ranked Signal Diagnostics)"]
        EXPLAIN --> WS_ENDPOINT
    end

    subgraph Storage ["Immutable Persistence Layer (SQLite / PostgreSQL)"]
        DB[(trustloop.db)]
        GRAD -->|Log Audit Events & Transitions| DB
        Security["Security Headers + IP Rate Limiting + CORS Guard"] --> Backend
    end
```

---

## 🔬 Academic Evaluation & Empirical Results

TrustLoop evaluates continuous behavioral biometrics against standard academic public benchmarks: the **CMU Keystroke Dynamics Benchmark** (*Killourhy & Maxion, 2009*) across 51 subjects and the **Balabit Mouse Dynamics Challenge** (*Fülöp et al., 2016*) across 10 users.

### Benchmark Comparison Table

All models are evaluated under the strict standard protocol: **train on first 200 genuine repetitions, evaluate on remaining 200 genuine repetitions plus cross-subject impostor trials**.

| Model / Architecture | Modality Evaluated | Academic Dataset Source | User Cohort | Equal Error Rate (EER) | ROC AUC | Algorithmic Paradigm |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **Isolation Forest (TrustLoop Engine)** | **Keystroke Dynamics** | **CMU Benchmark (Killourhy & Maxion, 2009)** | **51 Users** | **9.09%** | **0.9596** | **Unsupervised Tree Ensemble** |
| **Gaussian Mixture Model (GMM)** | Keystroke Dynamics | CMU Benchmark (Killourhy & Maxion, 2009) | 51 Users | 9.98% | 0.9551 | Probabilistic Density Estimation |
| **Manhattan Scaled Distance (MSD)** | Keystroke Dynamics | CMU Benchmark (Killourhy & Maxion, 2009) | 51 Users | 10.88% | 0.9435 | Statistical Distance Baseline |
| **Isolation Forest (Mouse Kinematics)** | Mouse Trajectories | Balabit Challenge (Fülöp et al., 2016) | 10 Users | 34.98% | 0.7077 | Continuous Interaction Modeling |

> Multi-panel publication-grade trade-off curves (ROC curves, FAR vs. FRR trade-offs, and score distributions) are generated at [`evaluation_results.png`](evaluation_results.png).

---

## 🛡️ The Seven TrustLoop Differentiators

1. **Fused Multi-Modal Trust Score**: Blends keystroke timing distributions, mouse kinematics, and network threat telemetry into a single unified score (0–100) with responsive exponential smoothing.
2. **Explainable Flags**: No black-box mystery numbers. Flagged sessions receive a ranked breakdown with human-readable diagnostics: *"Typing 2.3x slower than baseline dwell (253ms vs 110ms)"* or *"Mouse path exhibits robotic linearity"*.
3. **Graduated Response Architecture**: Avoids jarring binary logouts. Suspicious drift enters `STEP-UP` state prompting a lightweight re-authentication password challenge. Catastrophic risk triggers immediate `LOCK` quarantine.
4. **Privacy-First Invariant**: **Zero typed characters, keys, ASCII codes, or text content are ever stored.** Verified by automated tests inspecting database schemas and raw storage.
5. **Transparent Empirical Metrics**: Every KPI on the administrative dashboard reads directly from verifiable academic benchmark reports (`evaluation_report.json`).
6. **100% Self-Hostable**: Free from third-party cloud lock-in. Fully operational in air-gapped on-premises datacenters and sovereign clouds.
7. **Production-Grade Test Suite**: 42 automated tests across 8 suites passing 100% of the time, backed by containerized OWASP ZAP baseline vulnerability scans.

---

## ⚡ Quick Start: One Command Deployment

TrustLoop features a robust, self-healing one-click launcher (`run.bat` / `start.py`) that handles environment detection, dependency installation, database seeding, Docker orchestration, and local fallback automatically.

### Option A: The One-Click Launcher (Recommended)
On Windows, simply double-click or run:
```cmd
run.bat
```
Or via Python:
```bash
python start.py
```

**What the launcher does automatically:**
1. Verifies Python, Node.js, and Docker installations.
2. Checks if Docker Desktop is running; if not, attempts to start it and waits up to 90 seconds.
3. If Docker is available: runs `docker compose up --build -d`, waits for container health checks, and opens the browser.
4. If Docker is unavailable or fails: automatically falls back to **Local Standalone Mode** (creates `backend/venv`, installs `requirements.txt` and `node_modules`, seeds realistic demo data via `seed_demo.py`, starts Uvicorn and Vite, and opens the browser).
5. Prints a clear status summary of active endpoints and demo accounts.

### Option B: Direct Docker Compose
To run purely in Docker without the Python launcher:
```bash
# 1. Clone & copy environment configuration
copy .env.example .env

# 2. Build and start with persistent SQLite volume and health checks
docker compose up --build -d

# 3. Verify health checks
python scripts/check_ready.py
```

### Stop Services Cleanly
To stop all TrustLoop processes (Docker containers or local background servers):
```cmd
stop.bat
```

### Verify Platform Readiness
Verify that backend health checks, frontend endpoints, database integrity, datasets, and reports are all green:
```bash
python scripts/check_ready.py
```

### Active Endpoints & Demonstration Accounts

* **Frontend Console**: [http://localhost:5173](http://localhost:5173)
* **Backend API Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
* **System Health Check**: [http://localhost:8000/health](http://localhost:8000/health)

| Role | Username | Password | Purpose |
| :--- | :--- | :--- | :--- |
| **System Administrator** | `admin` | `admin123` | Accesses SOC Console, Attack Simulation, Model Evaluation, and Audit Logs |
| **Lead Engineer** | `emp_01` | `password123` | Active workspace session with live keystroke/mouse biometrics monitoring |
| **Finance Analyst** | `emp_02` | `password456` | Monitored corporate workstation session |
| **Support Specialist**| `emp_03` | `password789` | Enrolled baseline identity with graduated response controls |

---

## 🔧 Troubleshooting & Common Issues

### 1. Docker Desktop Not Running or Starting Slowly
* **Symptom**: `Docker CLI not found` or `Docker daemon not responding`.
* **Behavior**: `start.py` attempts to launch Docker Desktop and waits up to 90 seconds. If Docker Desktop does not start or is not installed, the launcher **automatically falls back to Local Mode**.
* **Fix**: Ensure Docker Desktop is installed and has WSL2 backend enabled. If running without Docker, simply let the launcher proceed in Local Standalone Mode.

### 2. Port Already in Use (Port 8000 or 5173)
* **Symptom**: `Address already in use: 8000` or `Port 5173 occupied`.
* **Fix**: Run `stop.bat` to terminate lingering background processes, or let `start.py` automatically clear stale processes via its built-in port cleanup routine. You can also customize ports in `.env` (`BACKEND_PORT=8001`, `FRONTEND_PORT=5174`).

### 3. Missing Node.js, npm, or Python Dependencies
* **Symptom**: `npm is not recognized` or module import errors.
* **Fix**:
  - Install **Python 3.10+** (ensure "Add Python to PATH" is checked during setup).
  - Install **Node.js v18+** (LTS) from [nodejs.org](https://nodejs.org/).
  - If PowerShell restricts script execution (`PSSecurityException` on `npm.ps1`), use `npm.cmd` or run `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`.

### 4. Air-Gapped / Offline Expo Environment
* **Symptom**: No internet connection at a demonstration booth.
* **Behavior**: TrustLoop is engineered with offline safety. If external geolocation services (`ip-api.com`) cannot be reached, the backend automatically serves cached/mocked IP telemetry and displays an **"Air-Gapped Telemetry"** badge in the top navigation bar with zero runtime errors.

### 5. Resetting Database to Clean Demo State
* **Fix**: Run `python seed_demo.py` or click **"Load Demo Data"** in the Admin Settings (`/admin/policy`). It is idempotent and safe to run repeatedly.

---

## 🧪 Testing & Verification

TrustLoop maintains comprehensive test automation covering every API endpoint, model invariant, and security control.

### Run All 42 Pytest Tests
```bash
pytest -v
```
*(All 42 tests pass in ~40 seconds, automatically generating `pytest_report.json` for dashboard telemetry).*

### Run the Attack Simulator
Simulates: (a) perfectly regular bot keystroke replay, (b) an impostor typing cadence, and (c) a Tor exit node login from Frankfurt.
```bash
python attack_simulator.py
```

### Run Academic Benchmark Evaluation
Recomputes EER, AUC, and baseline comparisons across all 51 CMU users and 10 Balabit mouse users:
```bash
python evaluate.py
```

### Run OWASP ZAP Automated Security Scan
Executes the official OWASP ZAP baseline scan via Docker against the running backend:
```cmd
scripts\zap_scan.bat
```
*(Or `scripts/zap_scan.sh` on Linux/macOS).* Reports are generated at `docs/security/zap_report.html` and `docs/security/zap_report.json`.

---

## 📚 Documentation Links

* [Threat Model & Limitations](docs/THREAT_MODEL.md) (`docs/THREAT_MODEL.md`)
* [OWASP ZAP Security Baseline Report (Before Hardening)](docs/security/zap_report_before.html)
* [OWASP ZAP Security Baseline Report (After Hardening)](docs/security/zap_report_after.html)
* [Academic Evaluation Report (JSON)](evaluation_report.json)
* [Attack Simulation Report (JSON)](attack_simulation_report.json)

---

## 🎓 Scientific Citations & Acknowledgments

* **CMU Keystroke Benchmark**:
  > K. S. Killourhy and R. A. Maxion, *"Comparing anomaly-detection algorithms for keystroke dynamics,"* 2009 IEEE/IFIP International Conference on Dependable Systems & Networks (DSN 2009), Estoril, Portugal, 2009, pp. 125-134.
* **Statistical Distance Reference**:
  > Methodology for Manhattan Scaled Distance (MSD) referenced from [`kuntojirohan/key-stroke-dynamics`](https://github.com/kuntojirohan/key-stroke-dynamics).
* **Balabit Mouse Dynamics Challenge**:
  > Fülöp, P. et al., *"Balabit Mouse Dynamics Challenge Dataset,"* 2016. Available at [github.com/balabit/Mouse-Dynamics-Challenge](https://github.com/balabit/Mouse-Dynamics-Challenge).
* **OWASP ZAP**:
  > Zed Attack Proxy Project, zaproxy/zap-stable baseline scan rules.

---

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
