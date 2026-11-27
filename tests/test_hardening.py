import os
import pytest
from fastapi.testclient import TestClient
from main import app
from auth import SECRET_KEY

def test_security_headers_present(client):
    """Verifies that all OWASP-recommended security headers are injected in HTTP responses."""
    res = client.get("/api/auth/users")
    assert res.status_code == 200
    
    headers = res.headers
    assert headers.get("X-Content-Type-Options") == "nosniff"
    assert headers.get("X-Frame-Options") == "DENY"
    assert headers.get("X-XSS-Protection") == "1; mode=block"
    assert "max-age=31536000" in headers.get("Strict-Transport-Security", "")
    assert "default-src 'self'" in headers.get("Content-Security-Policy", "")
    assert headers.get("Referrer-Policy") == "strict-origin-when-cross-origin"
    assert "camera=()" in headers.get("Permissions-Policy", "")

def test_cors_tightened_to_allowed_origins(client):
    """Verifies that untrusted origins are not permitted in CORS headers."""
    # Test valid origin
    valid_res = client.options(
        "/api/auth/users",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "GET"
        }
    )
    assert valid_res.status_code == 200
    assert valid_res.headers.get("access-control-allow-origin") == "http://localhost:5173"

    # Test rogue/attacker origin
    rogue_res = client.options(
        "/api/auth/users",
        headers={
            "Origin": "https://malicious-attacker-site.com",
            "Access-Control-Request-Method": "GET"
        }
    )
    # Rogue origin must not receive Access-Control-Allow-Origin for their domain
    allowed = rogue_res.headers.get("access-control-allow-origin")
    assert allowed != "https://malicious-attacker-site.com"
    assert allowed != "*"

def test_login_ip_rate_limiting(client):
    """Verifies that excessive login attempts from the same IP are throttled with HTTP 429."""
    # Attempt rapid repeated logins from client IP
    exceeded = False
    for i in range(15):
        res = client.post("/api/auth/login", json={
            "username": f"user_attempt_{i}",
            "password": "wrongpassword"
        })
        if res.status_code == 429:
            exceeded = True
            assert "Too many login attempts" in res.json().get("detail", "")
            break
            
    assert exceeded, "Rate limiter failed to block excessive login requests"

def test_password_reset_rate_limiting(client):
    """Verifies that password reset endpoints are throttled against brute-force or enumeration attacks."""
    exceeded = False
    for i in range(10):
        res = client.post("/api/auth/forgot-password", json={
            "username": "emp_01"
        })
        if res.status_code == 429:
            exceeded = True
            assert "Too many password reset requests" in res.json().get("detail", "")
            break
            
    assert exceeded, "Rate limiter failed to block excessive password reset requests"

def test_jwt_secret_configured():
    """Verifies that JWT secret is securely loaded from environment or configured default."""
    assert SECRET_KEY is not None
    assert len(SECRET_KEY) >= 16

def test_graduated_response_step_up_and_reauth(client, emp1_token, emp1_headers):
    """
    Verifies graduated response step-up workflow:
    1. Employee enters correct password to clear step-up challenge -> 200 OK & MONITOR state.
    2. Employee enters incorrect password -> 401 Unauthorized.
    """
    # 1. Invalid step-up password
    bad_res = client.post(
        "/api/employee/stepup",
        json={"password": "wrong_password_999"},
        headers=emp1_headers
    )
    assert bad_res.status_code == 401
    assert "Invalid password" in bad_res.json()["detail"]

    # 2. Valid step-up password (emp_01 password is 'password123')
    good_res = client.post(
        "/api/employee/stepup",
        json={"password": "password123"},
        headers=emp1_headers
    )
    assert good_res.status_code == 200
    data = good_res.json()
    assert data["state"] == "MONITOR"
    assert data["trust_score"] == 100.0
