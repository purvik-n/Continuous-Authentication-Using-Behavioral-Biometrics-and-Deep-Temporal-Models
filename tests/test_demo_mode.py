import pytest
import os
from biometrics import is_demo_mode, set_demo_mode_override, guest_profiles, get_session_state, session_states

def test_demo_guest_enroll_and_real_model_scoring(client):
    """Verify guest enrollment takes exactly 5 batches, trains real model, and scores correctly."""
    set_demo_mode_override(True)
    guest_id = "test_expo_visitor_01"
    
    # Send 4 batches -> should be enrolling
    for i in range(4):
        res = client.post("/api/demo/guest/enroll", json={
            "guest_id": guest_id,
            "features": {"avgDwell": 110.0 + i, "avgFlight": 140.0 + i, "mouseVelocity": 450.0, "mouseCurvature": 0.22}
        })
        assert res.status_code == 200
        assert res.json()["status"] == "enrolling"
        assert res.json()["batches"] == i + 1

    # 5th batch -> model trained
    res5 = client.post("/api/demo/guest/enroll", json={
        "guest_id": guest_id,
        "features": {"avgDwell": 115.0, "avgFlight": 145.0, "mouseVelocity": 460.0, "mouseCurvature": 0.24}
    })
    assert res5.status_code == 200
    assert res5.json()["status"] == "model_trained"
    assert res5.json()["progress"] == 1.0

    # Impostor round: friend with very different typing cadence (divergent dwell and flight)
    score_res = client.post("/api/demo/guest/score", json={
        "guest_id": guest_id,
        "features": {"avgDwell": 280.0, "avgFlight": 420.0, "mouseVelocity": 80.0, "mouseCurvature": 0.85}
    })
    assert score_res.status_code == 200
    score_data = score_res.json()
    assert score_data["status"] == "success"
    assert score_data["state"] in ["STEP-UP", "LOCK"]
    assert "explanation" in score_data
    assert "timings" in score_data
    assert "owner_dwell" in score_data["timings"]
    assert "current_dwell" in score_data["timings"]

    # Robot round: bot attack test
    bot_res = client.post("/api/demo/guest/score", json={
        "guest_id": guest_id,
        "is_bot": True
    })
    assert bot_res.status_code == 200
    bot_data = bot_res.json()
    assert bot_data["status"] == "success"
    assert bot_data["is_bot"] is True
    assert bot_data["state"] == "LOCK"
    assert "Robot" in bot_data["explanation"] or "Robotic" in bot_data["explanation"]


def test_demo_guest_data_is_deleted_on_reset(client):
    """Verify that calling /api/demo/reset deletes all guest profiles and temporary session data."""
    set_demo_mode_override(True)
    guest_id = "test_expo_visitor_delete_me"

    # Enroll a guest
    for i in range(5):
        client.post("/api/demo/guest/enroll", json={
            "guest_id": guest_id,
            "features": {"avgDwell": 110.0, "avgFlight": 140.0, "mouseVelocity": 450.0, "mouseCurvature": 0.25}
        })
    assert guest_id in guest_profiles

    # Execute reset
    reset_res = client.post("/api/demo/reset")
    assert reset_res.status_code == 200
    assert reset_res.json()["status"] == "success"

    # Verify guest profile is deleted
    assert guest_id not in guest_profiles
    assert len(guest_profiles) == 0

    # Verify privacy query returns 0 stored vectors
    priv_res = client.get(f"/api/demo/privacy-data?guest_id={guest_id}")
    assert priv_res.status_code == 200
    assert priv_res.json()["total_vectors_stored"] == 0
    assert priv_res.json()["profile_found"] is False


def test_no_raw_typed_characters_stored_in_demo_mode(client):
    """Verify that NO raw characters, words, or keystrokes are stored in Demo Mode; numbers only."""
    set_demo_mode_override(True)
    guest_id = "test_privacy_visitor"

    # Attempt to pass raw text in features payload
    client.post("/api/demo/guest/enroll", json={
        "guest_id": guest_id,
        "features": {
            "avgDwell": 108.5,
            "avgFlight": 135.0,
            "mouseVelocity": 420.0,
            "mouseCurvature": 0.21,
            "raw_text": "SensitivePassword123!",
            "characters_typed": ["S", "e", "n", "s", "i", "t", "i", "v", "e"]
        }
    })

    # Retrieve stored guest profile in memory
    profile = guest_profiles.get(guest_id)
    assert profile is not None
    # Verify enrollment data contains only float/int numbers (4 elements per vector)
    for vector in profile["enrollment_data"]:
        assert len(vector) == 4
        for val in vector:
            assert isinstance(val, (int, float))

    # Retrieve privacy proof report
    priv_res = client.get(f"/api/demo/privacy-data?guest_id={guest_id}")
    assert priv_res.status_code == 200
    data = priv_res.json()
    assert data["raw_keystrokes_stored"] == 0
    assert data["passwords_stored"] == 0
    assert data["letters_or_words_stored"] == 0
    assert data["privacy_notice"] == "No personal data is collected in Demo Mode."


def test_normal_mode_is_unaffected(client):
    """Verify that when Demo Mode is disabled, production enrollment requires 15 batches and starts unenrolled."""
    set_demo_mode_override(False)
    session_states.clear()

    # Normal session state in non-demo mode starts unenrolled
    session_id = 9999
    state = get_session_state(session_id)
    assert state["is_enrolled"] is False
    assert len(state["enrollment_data"]) == 0

    # Normal enrollment requires 15 batches
    from biometrics import process_enrollment_batch
    for i in range(14):
        res = process_enrollment_batch(session_id, {"avgDwell": 110.0, "avgFlight": 140.0, "mouseVelocity": 450.0, "mouseCurvature": 0.25})
        assert res["status"] == "enrolling"
        assert state["is_enrolled"] is False

    res_final = process_enrollment_batch(session_id, {"avgDwell": 110.0, "avgFlight": 140.0, "mouseVelocity": 450.0, "mouseCurvature": 0.25})
    assert res_final["status"] == "model_trained"
    assert state["is_enrolled"] is True


def test_demo_mode_auto_login(client):
    """Verify one-click auto-login for Alice Smith (emp_01) in Demo Mode."""
    set_demo_mode_override(True)
    res = client.post("/api/demo/auto-login", json={"role": "employee"})
    assert res.status_code == 200
    data = res.json()
    assert "access_token" in data
    assert data["user"]["username"] == "emp_01"
    assert data["user"]["full_name"] == "Alice Smith"
    
    # Verify session is pre-seeded with baseline
    sess_id = data["session_id"]
    sess_state = get_session_state(sess_id)
    assert sess_state["is_enrolled"] is True
    assert sess_state["trust_score"] >= 90.0


def test_demo_mode_admin_toggle(client, admin_headers):
    """Verify admin can toggle Demo Mode on and off via API."""
    # Enable demo mode
    res_on = client.post("/api/demo/toggle", json={"enabled": True}, headers=admin_headers)
    assert res_on.status_code == 200
    assert res_on.json()["demo_mode"] is True

    status_res = client.get("/api/demo/status")
    assert status_res.status_code == 200
    assert status_res.json()["demo_mode"] is True

    # Disable demo mode
    res_off = client.post("/api/demo/toggle", json={"enabled": False}, headers=admin_headers)
    assert res_off.status_code == 200
    assert res_off.json()["demo_mode"] is False

    status_res2 = client.get("/api/demo/status")
    assert status_res2.json()["demo_mode"] is False
