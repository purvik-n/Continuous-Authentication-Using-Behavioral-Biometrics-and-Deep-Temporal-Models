import time
import pytest
from starlette.websockets import WebSocketDisconnect

def test_websocket_auth_reject_invalid_token(client):
    with pytest.raises(WebSocketDisconnect) as exc_info:
        with client.websocket_connect("/ws/session/1?token=invalid_token") as ws:
            pass
    assert exc_info.value.code == 4001


def test_websocket_cross_employee_access_denied(client, emp1_token, emp2_token):
    # Create session for employee 2
    login_b = client.post("/api/auth/login", json={"username": "emp_02", "password": "password456"})
    session_b_id = login_b.json()["session_id"]

    # Employee 1 tries to connect to Employee 2's session
    with pytest.raises(WebSocketDisconnect) as exc_info:
        with client.websocket_connect(f"/ws/session/{session_b_id}?token={emp1_token}") as ws:
            pass
    assert exc_info.value.code == 4003


def test_websocket_employee_lifecycle(client, emp1_token):
    login = client.post("/api/auth/login", json={"username": "emp_01", "password": "password123"})
    session_id = login.json()["session_id"]

    with client.websocket_connect(f"/ws/session/{session_id}?token={emp1_token}") as ws:
        # Initial message pushed by server (network telemetry or enroll update)
        init_msg = ws.receive_json()
        assert init_msg["type"] in ["network_update", "enroll_update"]

        # 1. Ping / Pong
        ws.send_json({"action": "ping", "client_time": time.time()})
        pong_msg = ws.receive_json()
        assert pong_msg["type"] == "pong"

        # 2. Complete enrollment
        for _ in range(15):
            ws.send_json({
                "action": "enroll",
                "features": {
                    "avgDwell": 110.0,
                    "avgFlight": 140.0,
                    "mouseVelocity": 450.0,
                    "mouseCurvature": 0.25
                }
            })
            enroll_resp = ws.receive_json()
            assert enroll_resp["type"] == "enroll_update"

        assert enroll_resp["status"] == "model_trained"

        # 3. Live normal scoring keeps risk low
        ws.send_json({
            "action": "live",
            "features": {
                "avgDwell": 110.0,
                "avgFlight": 140.0,
                "mouseVelocity": 450.0,
                "mouseCurvature": 0.25
            }
        })
        score_resp = ws.receive_json()
        assert score_resp["type"] == "score_update"
        assert score_resp["trust_score"] >= 80.0

        # 4. Live anomalous input raises risk
        for _ in range(5):
            ws.send_json({
                "action": "live",
                "features": {
                    "avgDwell": 450.0,
                    "avgFlight": 20.0,
                    "mouseVelocity": 2600.0,
                    "mouseCurvature": 9.0
                }
            })
            score_resp = ws.receive_json()
        assert score_resp["trust_score"] < 60.0

        # 5. Reset
        ws.send_json({"action": "reset"})
        reset_resp = ws.receive_json()
        assert reset_resp["type"] == "score_update"
        assert reset_resp["trust_score"] == 100.0


def test_websocket_admin_can_monitor_any_session(client, admin_token):
    login = client.post("/api/auth/login", json={"username": "emp_01", "password": "password123"})
    session_id = login.json()["session_id"]

    # Admin connects to employee 1 session
    with client.websocket_connect(f"/ws/session/{session_id}?token={admin_token}") as ws:
        msg = ws.receive_json()
        assert msg["type"] in ["network_update", "enroll_update"]
