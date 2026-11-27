import pytest

def test_admin_rbac_protection(client, emp1_headers):
    # Anonymous -> 401
    assert client.get("/api/admin/employees").status_code == 401
    assert client.get("/api/admin/events").status_code == 401
    assert client.get("/api/admin/settings").status_code == 401

    # Employee token -> 403
    assert client.get("/api/admin/employees", headers=emp1_headers).status_code == 403
    assert client.get("/api/admin/events", headers=emp1_headers).status_code == 403
    assert client.get("/api/admin/settings", headers=emp1_headers).status_code == 403


def test_get_employees(client, admin_headers):
    res = client.get("/api/admin/employees", headers=admin_headers)
    assert res.status_code == 200
    employees = res.json()
    assert isinstance(employees, list)
    usernames = [e["username"] for e in employees]
    assert "emp_01" in usernames
    assert "emp_02" in usernames


def test_employee_crud(client, admin_headers):
    # 1. Add employee
    new_emp_payload = {
        "full_name": "Charlie Chaplin",
        "username": "charlie_c",
        "department": "Security Research"
    }
    create_res = client.post("/api/admin/employees", json=new_emp_payload, headers=admin_headers)
    assert create_res.status_code == 200
    created = create_res.json()
    user_id = created["id"]
    assert created["username"] == "charlie_c"
    assert "temp_password" in created

    # Duplicate creation fails
    dup_res = client.post("/api/admin/employees", json=new_emp_payload, headers=admin_headers)
    assert dup_res.status_code == 400

    # 2. Edit employee
    update_res = client.put(f"/api/admin/employees/{user_id}", json={
        "full_name": "Charles Spencer Chaplin",
        "department": "DevOps",
        "reset_password": True
    }, headers=admin_headers)
    assert update_res.status_code == 200
    assert update_res.json()["temp_password"] is not None

    # 3. Deactivate employee
    del_res = client.delete(f"/api/admin/employees/{user_id}", headers=admin_headers)
    assert del_res.status_code == 200
    assert del_res.json()["status"] == "deactivated"


def test_admin_events_and_network_stats(client, admin_headers):
    events_res = client.get("/api/admin/events", headers=admin_headers)
    assert events_res.status_code == 200
    assert isinstance(events_res.json(), list)

    stats_res = client.get("/api/admin/network_stats", headers=admin_headers)
    assert stats_res.status_code == 200
    data = stats_res.json()
    assert "recognized" in data
    assert "unrecognized" in data


def test_admin_settings_get_and_update(client, admin_headers):
    # Get settings
    get_res = client.get("/api/admin/settings", headers=admin_headers)
    assert get_res.status_code == 200
    settings = get_res.json()
    assert "lock_threshold" in settings
    assert "risk_threshold" in settings

    # Update settings
    update_res = client.post("/api/admin/settings", json={
        "lock_threshold": 55.0,
        "risk_threshold": 75.0
    }, headers=admin_headers)
    assert update_res.status_code == 200

    # Verify updated settings
    verify_res = client.get("/api/admin/settings", headers=admin_headers)
    assert verify_res.json()["lock_threshold"] == 55.0
    assert verify_res.json()["risk_threshold"] == 75.0

    # Restore default
    client.post("/api/admin/settings", json={
        "lock_threshold": 60.0,
        "risk_threshold": 80.0
    }, headers=admin_headers)


def test_admin_network_operations_and_events(client, admin_headers):
    ops_res = client.get("/api/admin/network/operations", headers=admin_headers)
    assert ops_res.status_code == 200
    assert isinstance(ops_res.json(), list)

    events_res = client.get("/api/admin/network/events", headers=admin_headers)
    assert events_res.status_code == 200
    assert isinstance(events_res.json(), list)


def test_admin_allowlist_crud(client, admin_headers):
    # Get allowlist
    get_res = client.get("/api/admin/network/allowlist", headers=admin_headers)
    assert get_res.status_code == 200
    entries = get_res.json()
    assert isinstance(entries, list)

    # Add entry
    add_res = client.post("/api/admin/network/allowlist", json={
        "entry_type": "ISP",
        "value": "Test Corporate Satellite ISP",
        "description": "Satellite fallback link"
    }, headers=admin_headers)
    assert add_res.status_code == 200
    new_id = add_res.json()["id"]

    # Delete entry
    del_res = client.delete(f"/api/admin/network/allowlist/{new_id}", headers=admin_headers)
    assert del_res.status_code == 200
    assert del_res.json()["status"] == "deleted"


def test_admin_model_evaluation(client, admin_headers):
    eval_res = client.get("/api/admin/evaluation", headers=admin_headers)
    assert eval_res.status_code == 200
    data = eval_res.json()
    assert "auc" in data
    assert "eer" in data
    assert "roc_curve" in data
    assert "far_frr_curve" in data
    assert 0.0 <= data["auc"] <= 1.0
    assert 0.0 <= data["eer"] <= 1.0


def test_admin_session_impostor_and_threat_simulation(client, admin_headers):
    # Create an employee session first
    login_res = client.post("/api/auth/login", json={"username": "emp_01", "password": "password123"})
    session_id = login_res.json()["session_id"]

    # Toggle impostor simulation
    sim_on = client.post(f"/api/admin/simulate/{session_id}?active=true", headers=admin_headers)
    assert sim_on.status_code == 200
    assert sim_on.json()["impostor_active"] is True

    sim_off = client.post(f"/api/admin/simulate/{session_id}?active=false", headers=admin_headers)
    assert sim_off.status_code == 200
    assert sim_off.json()["impostor_active"] is False

    # Simulate network threat (tor_relay)
    threat_res = client.post(f"/api/admin/network/simulate_threat/{session_id}", json={
        "threat_type": "tor_relay"
    }, headers=admin_headers)
    assert threat_res.status_code == 200
    t_data = threat_res.json()
    assert t_data["threat_type"] == "tor_relay"
    assert t_data["new_risk_score"] >= 40.0
    assert t_data["severity"] in ["medium", "high", "critical"]

    # Terminate session
    term_res = client.post(f"/api/admin/sessions/{session_id}/terminate", headers=admin_headers)
    assert term_res.status_code == 200
    assert term_res.json()["status"] == "terminated"


def test_admin_simulation_and_metrics_reports(client, admin_headers):
    # Attack simulation reports
    sim_latest = client.get("/api/admin/simulations/latest", headers=admin_headers)
    assert sim_latest.status_code == 200
    sim_data = sim_latest.json()
    assert "total_attacks" in sim_data
    assert "detected_count" in sim_data
    assert len(sim_data["results"]) == 3

    # Metrics report
    metrics_res = client.get("/api/admin/metrics/report", headers=admin_headers)
    assert metrics_res.status_code == 200
    metrics_data = metrics_res.json()
    assert "auc" in metrics_data
    assert "eer" in metrics_data
    assert "eer_percent" in metrics_data

    # Metrics chart image
    chart_res = client.get("/api/admin/metrics/chart", headers=admin_headers)
    assert chart_res.status_code == 200
    assert "image/png" in chart_res.headers.get("content-type", "")

    # Tests summary report
    tests_summary = client.get("/api/admin/tests/summary", headers=admin_headers)
    assert tests_summary.status_code == 200
    t_sum = tests_summary.json()
    assert t_sum["status"] == "passed"
    assert t_sum["total_tests"] >= 30
