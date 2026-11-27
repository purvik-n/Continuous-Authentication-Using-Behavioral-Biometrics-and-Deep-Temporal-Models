import pytest
from biometrics import (
    get_session_state,
    process_enrollment_batch,
    process_live_batch,
    set_admin_impostor,
    reset_trust_score
)

def test_enrollment_workflow():
    session_id = 9901
    state = get_session_state(session_id)
    assert not state["is_enrolled"]
    assert state["model"] is None

    # Normal user baseline: dwell ~110ms, flight ~140ms, velocity ~450, curvature ~0.25
    sample_feature = {
        "avgDwell": 110.0,
        "avgFlight": 140.0,
        "mouseVelocity": 450.0,
        "mouseCurvature": 0.25
    }

    # Submit 14 batches -> should be enrolling
    for i in range(1, 15):
        res = process_enrollment_batch(session_id, sample_feature)
        assert res["status"] == "enrolling"
        assert res["progress"] == pytest.approx(i / 15.0, abs=0.01)

    # 15th batch -> triggers model training
    res15 = process_enrollment_batch(session_id, sample_feature)
    assert res15["status"] == "model_trained"
    assert state["is_enrolled"] is True
    assert state["model"] is not None
    assert "baseline_means" in res15

    # Subsequent enrollment attempt returns already_enrolled
    res_extra = process_enrollment_batch(session_id, sample_feature)
    assert res_extra["status"] == "already_enrolled"


def test_live_batch_not_enrolled():
    session_id = 9902
    res = process_live_batch(session_id, {"avgDwell": 110})
    assert res["status"] == "error"
    assert "Not enrolled yet" in res["message"]


def test_normal_input_keeps_risk_low():
    """Normal behavioral input consistent with trained baseline keeps risk score low (trust score high)."""
    session_id = 9903
    # 1. Enroll user with baseline around ~110ms dwell, ~140ms flight
    for _ in range(15):
        process_enrollment_batch(session_id, {
            "avgDwell": 110.0,
            "avgFlight": 140.0,
            "mouseVelocity": 450.0,
            "mouseCurvature": 0.25
        })

    # 2. Feed legitimate user samples close to baseline
    for _ in range(5):
        live_res = process_live_batch(session_id, {
            "avgDwell": 112.0,
            "avgFlight": 138.0,
            "mouseVelocity": 445.0,
            "mouseCurvature": 0.26
        })
        assert live_res["status"] == "scoring"
        assert live_res["weighted_drift"] < 0.20
        # Trust score must stay high (>= 85.0), meaning Risk Score <= 15.0
        assert live_res["trust_score"] >= 85.0


def test_anomalous_input_raises_risk_score():
    """Anomalous input drastically deviating from baseline must raise risk score (drop trust score)."""
    session_id = 9904
    # 1. Enroll user
    for _ in range(15):
        process_enrollment_batch(session_id, {
            "avgDwell": 110.0,
            "avgFlight": 140.0,
            "mouseVelocity": 450.0,
            "mouseCurvature": 0.25
        })

    # Initial trust score is 100
    initial_score = get_session_state(session_id)["trust_score"]
    assert initial_score == 100.0

    # 2. Feed anomalous impostor / bot interactions:
    # Drastic dwell inflation (400ms), fast erratic flight (30ms), erratic mouse velocity (2500) and crazy curvature (8.0)
    anomalous_feature = {
        "avgDwell": 420.0,
        "avgFlight": 30.0,
        "mouseVelocity": 2400.0,
        "mouseCurvature": 7.5
    }

    # Stream anomalous batches
    latest_score = initial_score
    for _ in range(6):
        res = process_live_batch(session_id, anomalous_feature)
        assert res["status"] == "scoring"
        latest_score = res["trust_score"]

    # Post-attack trust score must drop significantly into risk/lock territory (< 60.0)
    # Risk score = 100 - trust_score, so risk score rises > 40.0+
    assert latest_score < 60.0
    assert res["weighted_drift"] > 1.5


def test_admin_impostor_mode():
    """When admin impostor toggle is active, normal inputs are converted into anomalies and risk rises."""
    session_id = 9905
    for _ in range(15):
        process_enrollment_batch(session_id, {
            "avgDwell": 110.0,
            "avgFlight": 140.0,
            "mouseVelocity": 450.0,
            "mouseCurvature": 0.25
        })

    # Enable impostor mode
    set_admin_impostor(session_id, True)

    # Send what looks like normal input from client
    res = None
    for _ in range(5):
        res = process_live_batch(session_id, {
            "avgDwell": 110.0,
            "avgFlight": 140.0,
            "mouseVelocity": 450.0,
            "mouseCurvature": 0.25
        })

    assert res is not None
    assert res["trust_score"] < 60.0


def test_reset_trust_score():
    session_id = 9906
    state = get_session_state(session_id)
    state["trust_score"] = 45.0
    set_admin_impostor(session_id, True)

    reset_res = reset_trust_score(session_id)
    assert reset_res["status"] == "reset"
    assert reset_res["trust_score"] == 100.0
    assert state["trust_score"] == 100.0
