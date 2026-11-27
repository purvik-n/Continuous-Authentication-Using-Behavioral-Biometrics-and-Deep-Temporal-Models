import pytest
from auth import reset_failed_logins

def test_login_success_admin(client):
    res = client.post("/api/auth/login", json={"username": "admin", "password": "admin123"})
    assert res.status_code == 200
    data = res.json()
    assert "access_token" in data
    assert data["role"] == "admin"
    assert data["username"] == "admin" if "username" in data else True
    assert data["initial_trust"] == 100.0


def test_login_success_employee(client):
    res = client.post("/api/auth/login", json={"username": "emp_01", "password": "password123"})
    assert res.status_code == 200
    data = res.json()
    assert "access_token" in data
    assert data["role"] == "employee"
    assert data["full_name"] == "Alice Smith"
    assert "session_id" in data


def test_login_invalid_password_and_lockout(client):
    username = "emp_02"
    reset_failed_logins(username)

    # 4 bad attempts -> 401
    for i in range(1, 5):
        res = client.post("/api/auth/login", json={"username": username, "password": "wrongpassword"})
        assert res.status_code == 401
        assert f"{5 - i} attempt(s) remaining" in res.json()["detail"]

    # 5th bad attempt -> 429 lockout
    res_lock = client.post("/api/auth/login", json={"username": username, "password": "wrongpassword"})
    assert res_lock.status_code == 429
    assert "temporarily locked" in res_lock.json()["detail"]

    # 6th attempt (even with correct password) -> still locked out
    res_locked_good_pwd = client.post("/api/auth/login", json={"username": username, "password": "password456"})
    assert res_locked_good_pwd.status_code == 429

    # Reset lockout via endpoint
    clear_res = client.post("/api/auth/reset-lockout", json={"username": username})
    assert clear_res.status_code == 200

    # Now login succeeds
    res_after = client.post("/api/auth/login", json={"username": username, "password": "password456"})
    assert res_after.status_code == 200


def test_get_users(client):
    res = client.get("/api/auth/users")
    assert res.status_code == 200
    users = res.json()
    assert isinstance(users, list)
    usernames = [u["username"] for u in users]
    assert "emp_01" in usernames
    assert "emp_02" in usernames
    assert "admin" not in usernames  # Only employees in this selector


def test_get_me_valid_and_invalid(client, emp1_token):
    # Valid token
    res = client.get("/api/auth/me", headers={"Authorization": f"Bearer {emp1_token}"})
    assert res.status_code == 200
    data = res.json()
    assert data["username"] == "emp_01"
    assert data["role"] == "employee"

    # Missing header -> 401
    res_no_auth = client.get("/api/auth/me")
    assert res_no_auth.status_code == 401

    # Invalid token -> 401
    res_bad_tok = client.get("/api/auth/me", headers={"Authorization": "Bearer not-a-real-token"})
    assert res_bad_tok.status_code == 401


def test_password_recovery_flow(client):
    # 1. Request forgot password for existing user
    res = client.post("/api/auth/forgot-password", json={"username": "emp_01"})
    assert res.status_code == 200
    data = res.json()
    assert "token" in data
    token = data["token"]

    # Request for non-existent user -> 404
    res_404 = client.post("/api/auth/forgot-password", json={"username": "non_existent_user_999"})
    assert res_404.status_code == 404

    # 2. Reset password with token
    res_reset = client.post("/api/auth/reset-password", json={"token": token, "new_password": "newpassword123"})
    assert res_reset.status_code == 200

    # 3. Verify old password fails and new password works
    res_old = client.post("/api/auth/login", json={"username": "emp_01", "password": "password123"})
    assert res_old.status_code == 401

    res_new = client.post("/api/auth/login", json={"username": "emp_01", "password": "newpassword123"})
    assert res_new.status_code == 200

    # Reset it back to password123 for other tests
    res_recover = client.post("/api/auth/forgot-password", json={"username": "emp_01"})
    client.post("/api/auth/reset-password", json={"token": res_recover.json()["token"], "new_password": "password123"})
