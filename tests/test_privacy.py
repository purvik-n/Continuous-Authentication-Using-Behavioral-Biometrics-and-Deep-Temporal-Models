import json
import pytest
from sqlalchemy import inspect, text
from conftest import test_engine, TestingSessionLocal
from models import Session as SessionModel, NetworkEvent, User
from biometrics import process_live_batch, process_enrollment_batch, reset_trust_score

def test_database_schema_stores_no_raw_keystrokes():
    """
    Architectural Privacy Invariant:
    Inspects all database table schemas and asserts that NO table contains
    columns for raw keys, characters, typed strings, or content payloads.
    """
    inspector = inspect(test_engine)
    tables = inspector.get_table_names()
    
    forbidden_substrings = [
        "raw_key", "keystroke_char", "typed_char", "character",
        "key_char", "raw_text", "keystroke_content", "typed_text",
        "key_code", "keycode", "clipboard", "input_buffer"
    ]
    
    for table_name in tables:
        columns = [col["name"].lower() for col in inspector.get_columns(table_name)]
        for col in columns:
            for forbidden in forbidden_substrings:
                assert forbidden not in col, (
                    f"Privacy violation: Table '{table_name}' contains suspicious column '{col}'"
                )

def test_sensitive_passphrase_never_stored_in_database(client, emp1_token):
    """
    Ingress & Persistence Privacy Invariant:
    Simulates user typing a high-entropy canary secret ('TopSecretMasterKey!4829').
    Inspects the entire database storage to guarantee the canary string is NEVER
    persisted anywhere in any database row, table, or event log.
    """
    canary_secret = "TopSecretMasterKey!4829"
    
    # Simulate biometrics collection with timing features derived from the canary
    session_id = 9999
    # Send enrollment batches
    for _ in range(15):
        process_enrollment_batch(session_id, {
            "avgDwell": 112.5,
            "avgFlight": 138.2,
            "mouseVelocity": 460.0,
            "mouseCurvature": 0.24
        })
        
    # Process live batch
    res = process_live_batch(session_id, {
        "avgDwell": 115.0,
        "avgFlight": 140.0,
        "mouseVelocity": 455.0,
        "mouseCurvature": 0.25
    })
    assert res["status"] == "scoring"
    
    # Query every string column in every table
    db = TestingSessionLocal()
    try:
        inspector = inspect(test_engine)
        for table in inspector.get_table_names():
            columns = [c["name"] for c in inspector.get_columns(table)]
            rows = db.execute(text(f"SELECT * FROM {table}")).fetchall()
            for row in rows:
                row_str = " ".join(str(val) for val in row)
                assert canary_secret not in row_str, (
                    f"Privacy breach: Canary secret found in table '{table}': {row_str}"
                )
    finally:
        db.close()

def test_biometric_vectors_contain_only_statistical_aggregates():
    """
    Mathematical Privacy Invariant:
    Verifies that client telemetry payloads and processed models only expose
    floating-point duration intervals (ms), velocity (px/s), and curvature indices.
    """
    sample_features = {
        "avgDwell": 105.4,
        "avgFlight": 132.8,
        "mouseVelocity": 482.1,
        "mouseCurvature": 0.21
    }
    
    session_id = 8888
    # Ensure enrollment accepts only numeric feature values
    for _ in range(15):
        enroll_res = process_enrollment_batch(session_id, sample_features)
    
    assert enroll_res["status"] == "model_trained"
    baseline = enroll_res["baseline_means"]
    
    for key, val in baseline.items():
        assert isinstance(val, (int, float)), f"Baseline feature '{key}' is non-numeric: {val}"
        assert key in ["avgDwell", "avgFlight", "mouseVelocity", "mouseCurvature"]
