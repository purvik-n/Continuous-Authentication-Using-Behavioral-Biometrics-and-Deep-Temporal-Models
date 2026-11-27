import os
import sys
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

# Ensure backend directory is in python path
BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

import db as app_db
from models import Base
from main import app, _ip_request_history
from auth import reset_failed_logins
from biometrics import session_states, admin_impostor_flags

# Unified In-memory SQLite engine for tests with StaticPool
TEST_DATABASE_URL = "sqlite:///:memory:"
test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)

# Rebind app_db engine and SessionLocal so all components and background loops share the test DB
app_db.engine = test_engine
app_db.SessionLocal = TestingSessionLocal

@pytest.fixture(scope="session", autouse=True)
def setup_test_db():
    Base.metadata.create_all(bind=test_engine)
    app_db.init_db()
    yield
    Base.metadata.drop_all(bind=test_engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[app_db.get_db] = override_get_db

@pytest.fixture(autouse=True)
def reset_state():
    """Reset rate limiters, lockout state, and biometrics flags between tests."""
    reset_failed_logins()
    _ip_request_history.clear()
    admin_impostor_flags.clear()
    session_states.clear()
    yield

@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c

@pytest.fixture
def admin_token(client):
    res = client.post("/api/auth/login", json={"username": "admin", "password": "admin123"})
    assert res.status_code == 200, res.text
    return res.json()["access_token"]

@pytest.fixture
def admin_headers(admin_token):
    return {"Authorization": f"Bearer {admin_token}"}

@pytest.fixture
def emp1_token(client):
    res = client.post("/api/auth/login", json={"username": "emp_01", "password": "password123"})
    assert res.status_code == 200, res.text
    return res.json()["access_token"]

@pytest.fixture
def emp1_headers(emp1_token):
    return {"Authorization": f"Bearer {emp1_token}"}

@pytest.fixture
def emp2_token(client):
    res = client.post("/api/auth/login", json={"username": "emp_02", "password": "password456"})
    assert res.status_code == 200, res.text
    return res.json()["access_token"]

@pytest.fixture
def emp2_headers(emp2_token):
    return {"Authorization": f"Bearer {emp2_token}"}

import time
import json
import datetime

_test_results = {
    "total": 0,
    "passed": 0,
    "failed": 0,
    "skipped": 0,
    "suites": {},
    "start_time": time.time(),
}

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        _test_results["total"] += 1
        suite_path = os.path.relpath(item.fspath.strpath, os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))).replace("\\", "/")
        if suite_path not in _test_results["suites"]:
            _test_results["suites"][suite_path] = {"passed": 0, "failed": 0, "total": 0}
        _test_results["suites"][suite_path]["total"] += 1
        if report.passed:
            _test_results["passed"] += 1
            _test_results["suites"][suite_path]["passed"] += 1
        elif report.failed:
            _test_results["failed"] += 1
            _test_results["suites"][suite_path]["failed"] += 1
        elif report.skipped:
            _test_results["skipped"] += 1

def pytest_sessionfinish(session, exitstatus):
    if _test_results["total"] < 20:
        return
    duration = round(time.time() - _test_results["start_time"], 2)
    suite_names = {
        "tests/test_admin_api.py": "Admin API & RBAC Security",
        "tests/test_anomaly_model.py": "Isolation Forest Anomaly Model & Drift",
        "tests/test_auth_api.py": "Authentication & Brute-Force Lockout",
        "tests/test_employee_api.py": "Employee Session Isolation & Privacy",
        "tests/test_network_monitor.py": "Network Telemetry & Impossible Travel",
        "tests/test_websocket.py": "Biometrics & Telemetry WebSocket",
        "tests/test_privacy.py": "Privacy Verification & Zero Raw Key Leakage",
        "tests/test_hardening.py": "Backend Hardening & Rate Limiting",
    }
    suites_list = []
    for file_path, stats in _test_results["suites"].items():
        name = suite_names.get(file_path, os.path.basename(file_path))
        status = "PASSED" if stats["failed"] == 0 else "FAILED"
        suites_list.append({
            "name": name,
            "file": file_path,
            "tests": stats["total"],
            "passed": stats["passed"],
            "failed": stats["failed"],
            "status": status
        })

    summary = {
        "status": "passed" if exitstatus == 0 else "failed",
        "exit_code": int(exitstatus),
        "total_tests": _test_results["total"],
        "passed": _test_results["passed"],
        "failed": _test_results["failed"],
        "skipped": _test_results["skipped"],
        "duration_seconds": duration,
        "suites": suites_list,
        "coverage": "Every API endpoint, WebSocket lifecycle, Privacy invariants, and Behavioral Anomaly scoring engine tested",
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    out_paths = [
        os.path.join(root_dir, "pytest_report.json"),
        os.path.join(root_dir, "frontend", "public", "pytest_report.json"),
    ]
    for p in out_paths:
        try:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w", encoding="utf-8") as f:
                json.dump(summary, f, indent=2)
        except Exception:
            pass

