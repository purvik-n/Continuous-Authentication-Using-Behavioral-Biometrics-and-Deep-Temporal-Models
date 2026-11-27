import pytest

def test_employee_sessions_own_only(client, emp1_token, emp2_token):
    # Log in as Employee 1 and get own sessions
    res1 = client.get("/api/employee/sessions", headers={"Authorization": f"Bearer {emp1_token}"})
    assert res1.status_code == 200
    sessions1 = res1.json()
    assert isinstance(sessions1, list)
    assert len(sessions1) > 0

    # Log in as Employee 2 and get own sessions
    res2 = client.get("/api/employee/sessions", headers={"Authorization": f"Bearer {emp2_token}"})
    assert res2.status_code == 200
    sessions2 = res2.json()
    assert isinstance(sessions2, list)
    assert len(sessions2) > 0

    # Ensure no overlap between employee 1 and employee 2 sessions
    ids1 = {s["session_id"] for s in sessions1}
    ids2 = {s["session_id"] for s in sessions2}
    assert ids1.isdisjoint(ids2), "Employee 1 and Employee 2 sessions must be strictly isolated!"


def test_employee_network_status(client, emp1_token):
    res = client.get("/api/employee/network/status", headers={"Authorization": f"Bearer {emp1_token}"})
    assert res.status_code == 200
    data = res.json()
    assert "status" in data
    assert "connection_ip" in data
    # Last octet of IP must be masked for privacy (e.g. 127.0.0.*** or Localhost)
    assert "***" in data["connection_ip"] or data["connection_ip"] == "Localhost"
    assert "security_score" in data
    assert "network_risk_score" in data
    assert "encrypted_transport" in data


def test_unauthenticated_employee_routes(client):
    assert client.get("/api/employee/sessions").status_code == 401
    assert client.get("/api/employee/network/status").status_code == 401
