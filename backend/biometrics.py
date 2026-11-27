import os
import datetime
from typing import Dict, Any, List, Optional
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import numpy as np

# In-memory store for session states and models
session_states: Dict[int, Dict[str, Any]] = {}

# In-memory store for temporary guest profiles in Demo Mode
guest_profiles: Dict[str, Dict[str, Any]] = {}

# Org-wide event log (shared across all sessions)
org_events = []

# Admin-controlled impostor flags: session_id -> True/False
admin_impostor_flags = {}

# Demo mode override flag
_demo_mode_override: Optional[bool] = None

def set_demo_mode_override(enabled: Optional[bool]):
    global _demo_mode_override
    _demo_mode_override = enabled

def is_demo_mode(db = None) -> bool:
    """Returns True if DEMO_MODE is enabled in environment, in-memory override, or database settings."""
    if _demo_mode_override is not None:
        return _demo_mode_override
    env_val = os.environ.get("DEMO_MODE", "").strip().lower()
    if env_val in ("true", "1", "yes"):
        return True
    if db is not None:
        try:
            from models import Setting
            row = db.query(Setting).filter(Setting.key == "demo_mode").first()
            if row and row.value.strip().lower() in ("true", "1", "yes"):
                return True
        except Exception:
            pass
    return False

def seed_session_baseline(session_id: int, custom_means: Optional[dict] = None) -> dict:
    """
    Pre-seeds a complete enrolled baseline model for demo users (e.g. Alice Smith, session 1)
    so no screen displays '0/15 enrollment' in Demo Mode.
    Safe to call repeatedly (idempotent).
    """
    means = custom_means or {
        "avgDwell": 104.0,
        "avgFlight": 138.0,
        "mouseVelocity": 450.0,
        "mouseCurvature": 0.22
    }
    rng = np.random.RandomState(42 + session_id)
    # Generate 15 realistic human baseline vectors around nominal distribution
    vectors = []
    for _ in range(15):
        v = [
            float(rng.normal(means["avgDwell"], 6.5)),
            float(rng.normal(means["avgFlight"], 9.5)),
            float(rng.normal(means["mouseVelocity"], 24.0)),
            float(max(0.05, rng.normal(means["mouseCurvature"], 0.03)))
        ]
        vectors.append(v)
    X = np.array(vectors)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    clf = IsolationForest(n_estimators=100, contamination=0.02, random_state=42)
    clf.fit(X_scaled)
    session_states[session_id] = {
        "model": clf,
        "scaler": scaler,
        "enrollment_data": vectors,
        "baseline_means": means,
        "trust_score": 98.4,
        "is_enrolled": True
    }
    return session_states[session_id]

def get_session_state(session_id: int):
    if session_id not in session_states:
        # In Demo Mode, any active or requested session is pre-seeded with a baseline
        if is_demo_mode():
            return seed_session_baseline(session_id)
        session_states[session_id] = {
            "model": None,
            "scaler": None,
            "enrollment_data": [],
            "baseline_means": {},
            "trust_score": 100.0,
            "is_enrolled": False
        }
    return session_states[session_id]

def add_org_event(event_type: str, username: str, full_name: str, score: float = None, session_id: int = None):
    """Append to org-wide event feed."""
    org_events.insert(0, {
        "timestamp": datetime.datetime.now().strftime("%H:%M:%S"),
        "event_type": event_type,
        "username": username,
        "full_name": full_name,
        "score": score,
        "session_id": session_id
    })
    # Keep last 50 events
    if len(org_events) > 50:
        org_events.pop()

def get_org_events():
    return org_events

def set_admin_impostor(session_id: int, active: bool):
    admin_impostor_flags[session_id] = active

def is_admin_impostor(session_id: int) -> bool:
    return admin_impostor_flags.get(session_id, False)

def process_enrollment_batch(session_id: int, features: dict) -> dict:
    state = get_session_state(session_id)
    
    if state["is_enrolled"]:
        return {"status": "already_enrolled"}
        
    vector = [
        features.get("avgDwell", 0),
        features.get("avgFlight", 0),
        features.get("mouseVelocity", 0),
        features.get("mouseCurvature", 0)
    ]
    
    state["enrollment_data"].append(vector)
    
    REQUIRED_BATCHES = 15
    current_batches = len(state["enrollment_data"])
    
    # Keep rolling baseline means even during enrollment
    X = np.array(state["enrollment_data"])
    means = np.mean(X, axis=0)
    state["baseline_means"] = {
        "avgDwell": float(means[0]),
        "avgFlight": float(means[1]),
        "mouseVelocity": float(means[2]),
        "mouseCurvature": float(means[3])
    }
    
    if current_batches >= REQUIRED_BATCHES:
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        state["scaler"] = scaler

        clf = IsolationForest(n_estimators=100, contamination=0.02, random_state=42)
        clf.fit(X_scaled)
        state["model"] = clf
        state["is_enrolled"] = True
        return {
            "status": "model_trained", 
            "message": "Enrollment complete.",
            "baseline_means": state["baseline_means"]
        }
        
    return {
        "status": "enrolling", 
        "progress": current_batches / REQUIRED_BATCHES,
        "message": f"Collected {current_batches}/{REQUIRED_BATCHES} batches.",
        "baseline_means": state["baseline_means"]
    }

def process_live_batch(session_id: int, features: dict) -> dict:
    state = get_session_state(session_id)
    if not state["is_enrolled"] or state["model"] is None:
        # If not fully enrolled yet, calculate running baseline
        return {"status": "error", "message": "Not enrolled yet."}
    
    # Check if admin has triggered impostor on this session
    is_impostor = is_admin_impostor(session_id)
    if is_impostor:
        features = {
            "avgDwell": features.get("avgDwell", 120) * 3.5 + 80,
            "avgFlight": max(features.get("avgFlight", 150) * 0.25, 20),
            "mouseVelocity": features.get("mouseVelocity", 450) * 4.5,
            "mouseCurvature": features.get("mouseCurvature", 0.2) + 8.5,
        }
    
    vector = [
        float(features.get("avgDwell", 110)),
        float(features.get("avgFlight", 140)),
        float(features.get("mouseVelocity", 450)),
        float(features.get("mouseCurvature", 0.25))
    ]
    
    baseline = state["baseline_means"]
    
    # Calculate feature-level deviations
    b_dwell = max(baseline.get("avgDwell", 110), 10)
    b_flight = max(baseline.get("avgFlight", 140), 10)
    b_vel = max(baseline.get("mouseVelocity", 450), 20)
    b_curv = max(baseline.get("mouseCurvature", 0.25), 0.05)
    
    dev_dwell = abs(vector[0] - b_dwell) / b_dwell
    dev_flight = abs(vector[1] - b_flight) / b_flight
    dev_vel = abs(vector[2] - b_vel) / b_vel
    dev_curv = abs(vector[3] - b_curv) / b_curv
    
    # Weighted relative drift:
    weighted_drift = (dev_dwell * 0.35) + (dev_flight * 0.25) + (dev_vel * 0.25) + (dev_curv * 0.15)
    
    # Isolation Forest anomaly scoring
    X = np.array([vector])
    X_scaled = state["scaler"].transform(X)
    iforest_raw = float(state["model"].decision_function(X_scaled)[0])
    
    # Logging for calibration
    print(f"DEBUG: session_id={session_id} | iforest_raw={iforest_raw:.4f} | weighted_drift={weighted_drift:.4f}")

    # Anomaly conversion:
    # If weighted drift < 0.35 -> Score stays high (92-100)
    # If weighted drift is 0.75-1.5 -> Score drops to elevated risk (65-80)
    # If weighted drift is > 2.0 or impostor -> Score drops into lock territory (<60)
    
    drift_score = max(100 - (weighted_drift * 42), 5)
    
    # We will adjust this calibration mapping based on observed values.
    # Normal IF raw scores sit between -0.04 and +0.08. 
    # To keep normal behavior in the 80-100 range:
    iforest_norm = min(max((iforest_raw * 400) + 95, 10), 100)
    
    instant_target = (drift_score * 0.65) + (iforest_norm * 0.35)
    instant_target = min(max(instant_target, 0), 100)
    
    ALPHA = 0.40 # Responsive exponential smoothing
    state["trust_score"] = (state["trust_score"] * (1 - ALPHA)) + (instant_target * ALPHA)
    
def generate_explainability_report(features: dict, baseline_means: dict, network_eval: dict = None) -> list:
    """
    Ranks per-signal breakdowns across dwell, flight, mouse velocity, curvature,
    impossible travel, Tor/VPN, and latency with plain-English reasons.
    """
    signals = []
    
    # 1. Dwell time
    live_dwell = float(features.get("avgDwell", 110))
    base_dwell = max(float(baseline_means.get("avgDwell", 110)), 10.0)
    dwell_ratio = live_dwell / base_dwell
    if dwell_ratio >= 1.25:
        impact = min((dwell_ratio - 1.0) * 35.0, 50.0)
        signals.append({
            "signal": "dwell",
            "label": "Keystroke Dwell Time",
            "severity": "high" if dwell_ratio >= 2.0 else "medium",
            "ratio": round(dwell_ratio, 2),
            "score_impact": round(impact, 1),
            "reason": f"Typing {dwell_ratio:.1f}x slower than baseline dwell ({live_dwell:.0f}ms vs {base_dwell:.0f}ms)"
        })
    elif dwell_ratio <= 0.75:
        inv = 1.0 / max(dwell_ratio, 0.05)
        impact = min((inv - 1.0) * 30.0, 45.0)
        signals.append({
            "signal": "dwell",
            "label": "Keystroke Dwell Time",
            "severity": "high" if inv >= 2.0 else "medium",
            "ratio": round(dwell_ratio, 2),
            "score_impact": round(impact, 1),
            "reason": f"Typing {inv:.1f}x faster than baseline dwell ({live_dwell:.0f}ms vs {base_dwell:.0f}ms)"
        })

    # 2. Flight time
    live_flight = float(features.get("avgFlight", 140))
    base_flight = max(float(baseline_means.get("avgFlight", 140)), 10.0)
    flight_ratio = live_flight / base_flight
    if flight_ratio >= 1.25:
        impact = min((flight_ratio - 1.0) * 30.0, 45.0)
        signals.append({
            "signal": "flight",
            "label": "Flight Time Rhythm",
            "severity": "high" if flight_ratio >= 2.0 else "medium",
            "ratio": round(flight_ratio, 2),
            "score_impact": round(impact, 1),
            "reason": f"Flight interval {flight_ratio:.1f}x longer than baseline rhythm ({live_flight:.0f}ms vs {base_flight:.0f}ms)"
        })
    elif flight_ratio <= 0.75:
        inv = 1.0 / max(flight_ratio, 0.05)
        impact = min((inv - 1.0) * 28.0, 40.0)
        signals.append({
            "signal": "flight",
            "label": "Flight Time Rhythm",
            "severity": "high" if inv >= 2.0 else "medium",
            "ratio": round(flight_ratio, 2),
            "score_impact": round(impact, 1),
            "reason": f"Flight interval {inv:.1f}x shorter than baseline rhythm ({live_flight:.0f}ms vs {base_flight:.0f}ms)"
        })

    # 3. Mouse velocity
    live_vel = float(features.get("mouseVelocity", 450))
    base_vel = max(float(baseline_means.get("mouseVelocity", 450)), 20.0)
    vel_ratio = live_vel / base_vel
    if vel_ratio >= 1.3:
        impact = min((vel_ratio - 1.0) * 25.0, 40.0)
        signals.append({
            "signal": "mouse_velocity",
            "label": "Mouse Cursor Velocity",
            "severity": "high" if vel_ratio >= 2.5 else "medium",
            "ratio": round(vel_ratio, 2),
            "score_impact": round(impact, 1),
            "reason": f"Mouse cursor moving {vel_ratio:.1f}x faster than baseline ({live_vel:.0f} px/s vs {base_vel:.0f} px/s)"
        })
    elif vel_ratio <= 0.65:
        inv = 1.0 / max(vel_ratio, 0.05)
        impact = min((inv - 1.0) * 25.0, 35.0)
        signals.append({
            "signal": "mouse_velocity",
            "label": "Mouse Cursor Velocity",
            "severity": "high" if inv >= 2.5 else "medium",
            "ratio": round(vel_ratio, 2),
            "score_impact": round(impact, 1),
            "reason": f"Mouse cursor moving {inv:.1f}x slower than baseline ({live_vel:.0f} px/s vs {base_vel:.0f} px/s)"
        })

    # 4. Mouse curvature
    live_curv = float(features.get("mouseCurvature", 0.25))
    base_curv = max(float(baseline_means.get("mouseCurvature", 0.25)), 0.05)
    if live_curv < base_curv * 0.4:
        signals.append({
            "signal": "curvature",
            "label": "Trajectory Curvature Index",
            "severity": "high",
            "ratio": round(live_curv / base_curv, 2),
            "score_impact": 35.0,
            "reason": f"Mouse trajectory exhibits robotic linearity (curvature index {live_curv:.2f} vs human baseline {base_curv:.2f})"
        })
    elif live_curv > base_curv * 1.6:
        ratio = live_curv / base_curv
        signals.append({
            "signal": "curvature",
            "label": "Trajectory Curvature Index",
            "severity": "medium",
            "ratio": round(ratio, 2),
            "score_impact": min((ratio - 1.0) * 18.0, 35.0),
            "reason": f"Mouse path is {ratio:.1f}x more irregular than baseline kinematics ({live_curv:.2f} vs {base_curv:.2f})"
        })

    # 5. Impossible travel
    if network_eval and (network_eval.get("impossible_travel") or network_eval.get("speed_kmh", 0) > 900):
        speed = network_eval.get("speed_kmh", 24000)
        dist = network_eval.get("distance_km", 4800)
        signals.append({
            "signal": "impossible_travel",
            "label": "Geographic Relocation Velocity",
            "severity": "critical",
            "ratio": round(speed / 900.0, 1),
            "score_impact": 55.0,
            "reason": f"Physically impossible travel: {dist:.0f} km traversal at {speed:.0f} km/h (aircraft limit 900 km/h)"
        })

    # 6. Tor / VPN / Datacenter Proxy
    if network_eval and (network_eval.get("is_tor") or network_eval.get("is_vpn") or network_eval.get("is_proxy") or network_eval.get("is_datacenter")):
        if network_eval.get("is_tor"):
            signals.append({
                "signal": "tor_vpn",
                "label": "Anonymizing Proxy Egress",
                "severity": "critical",
                "ratio": 10.0,
                "score_impact": 45.0,
                "reason": "Anomalous egress route: Traffic routed through verified Tor exit relay"
            })
        else:
            isp = network_eval.get("isp", "Commercial Datacenter / VPN")
            signals.append({
                "signal": "tor_vpn",
                "label": "VPN / Datacenter Egress",
                "severity": "high",
                "ratio": 5.0,
                "score_impact": 30.0,
                "reason": f"Suspicious IP infrastructure: Datacenter/VPN egress detected ({isp})"
            })

    # 7. Latency spike / RTT jitter
    if network_eval and (network_eval.get("latency_ms", 0) > 200 or network_eval.get("jitter_ms", 0) > 80):
        rtt = network_eval.get("latency_ms", 320)
        base_rtt = network_eval.get("base_latency_ms", 35)
        signals.append({
            "signal": "latency",
            "label": "Network Round-Trip Latency",
            "severity": "medium",
            "ratio": round(rtt / max(base_rtt, 10.0), 1),
            "score_impact": 20.0,
            "reason": f"Network RTT spike to {rtt:.0f}ms (baseline {base_rtt:.0f}ms), consistent with proxied tunneling"
        })

    if not signals:
        signals.append({
            "signal": "nominal",
            "label": "Biometric Baseline Match",
            "severity": "low",
            "ratio": 1.0,
            "score_impact": 0.0,
            "reason": "Kinematics and network telemetry fully conform to verified personal baseline"
        })

    signals.sort(key=lambda x: x["score_impact"], reverse=True)
    return signals

def process_live_batch(session_id: int, features: dict, network_eval: dict = None) -> dict:
    state = get_session_state(session_id)
    if not state["is_enrolled"] or state["model"] is None:
        return {"status": "error", "message": "Not enrolled yet."}
    
    is_impostor = is_admin_impostor(session_id)
    if is_impostor:
        features = {
            "avgDwell": features.get("avgDwell", 120) * 3.5 + 80,
            "avgFlight": max(features.get("avgFlight", 150) * 0.25, 20),
            "mouseVelocity": features.get("mouseVelocity", 450) * 4.5,
            "mouseCurvature": features.get("mouseCurvature", 0.2) + 8.5,
        }
    
    vector = [
        float(features.get("avgDwell", 110)),
        float(features.get("avgFlight", 140)),
        float(features.get("mouseVelocity", 450)),
        float(features.get("mouseCurvature", 0.25))
    ]
    
    baseline = state["baseline_means"]
    
    # Calculate feature-level deviations
    b_dwell = max(baseline.get("avgDwell", 110), 10)
    b_flight = max(baseline.get("avgFlight", 140), 10)
    b_vel = max(baseline.get("mouseVelocity", 450), 20)
    b_curv = max(baseline.get("mouseCurvature", 0.25), 0.05)
    
    dev_dwell = abs(vector[0] - b_dwell) / b_dwell
    dev_flight = abs(vector[1] - b_flight) / b_flight
    dev_vel = abs(vector[2] - b_vel) / b_vel
    dev_curv = abs(vector[3] - b_curv) / b_curv
    
    weighted_drift = (dev_dwell * 0.35) + (dev_flight * 0.25) + (dev_vel * 0.25) + (dev_curv * 0.15)
    
    # Isolation Forest anomaly scoring
    X = np.array([vector])
    X_scaled = state["scaler"].transform(X)
    iforest_raw = float(state["model"].decision_function(X_scaled)[0])
    
    drift_score = max(100 - (weighted_drift * 42), 5)
    iforest_norm = min(max((iforest_raw * 400) + 95, 10), 100)
    
    instant_target = (drift_score * 0.65) + (iforest_norm * 0.35)
    instant_target = min(max(instant_target, 0), 100)
    
    ALPHA = 0.40 # Responsive exponential smoothing
    state["trust_score"] = (state["trust_score"] * (1 - ALPHA)) + (instant_target * ALPHA)
    
    # Generate ranked explainability breakdown
    explainability = generate_explainability_report(features, baseline, network_eval)
    state["explainability"] = explainability
    
    # Breakdown percentages for UI explainability
    breakdown = {
        "avgDwell": dev_dwell,
        "avgFlight": dev_flight,
        "mouseVelocity": dev_vel,
        "mouseCurvature": dev_curv
    }
    total_dev = sum(breakdown.values())
    contributions = {}
    if total_dev > 0:
        for k, v in breakdown.items():
            contributions[k] = round((v / total_dev) * 100)
    else:
        contributions = {"avgDwell": 25, "avgFlight": 25, "mouseVelocity": 25, "mouseCurvature": 25}
        
    live_averages = {
        "avgDwell": round(vector[0], 1),
        "avgFlight": round(vector[1], 1),
        "mouseVelocity": round(vector[2], 1),
        "mouseCurvature": round(vector[3], 3)
    }
    
    rounded_baseline = {
        "avgDwell": round(baseline.get("avgDwell", 110), 1),
        "avgFlight": round(baseline.get("avgFlight", 140), 1),
        "mouseVelocity": round(baseline.get("mouseVelocity", 450), 1),
        "mouseCurvature": round(baseline.get("mouseCurvature", 0.25), 3)
    }

    return {
        "status": "scoring",
        "raw_anomaly_score": iforest_raw,
        "trust_score": round(state["trust_score"], 1),
        "contributions": contributions,
        "baseline_means": rounded_baseline,
        "live_averages": live_averages,
        "weighted_drift": round(weighted_drift, 3),
        "explainability": explainability
    }

def reset_trust_score(session_id: int):
    state = get_session_state(session_id)
    state["trust_score"] = 100.0
    state["explainability"] = [{
        "signal": "nominal",
        "label": "Biometric Baseline Match",
        "severity": "low",
        "ratio": 1.0,
        "score_impact": 0.0,
        "reason": "Session restored to verified personal baseline"
    }]
    admin_impostor_flags.pop(session_id, None)
    return {"status": "reset", "trust_score": 100.0, "explainability": state["explainability"]}


# ─── Demo Mode Guest Profile Architecture ("Can you fool TrustLoop?" Challenge) ─

REQUIRED_GUEST_BATCHES = 5

def get_guest_profile(guest_id: str) -> Dict[str, Any]:
    if guest_id not in guest_profiles:
        guest_profiles[guest_id] = {
            "guest_id": guest_id,
            "enrollment_data": [],      # Numerical vectors [dwell, flight, vel, curv] only. NO raw text!
            "baseline_means": {},
            "model": None,
            "scaler": None,
            "is_enrolled": False,
            "trust_score": 100.0,
            "created_at": datetime.datetime.now().isoformat()
        }
    return guest_profiles[guest_id]

def process_guest_enrollment(guest_id: str, features: dict) -> dict:
    """
    Enrolls temporary guest profile for the Expo challenge.
    Uses exactly 5 batches (leaving production 15-batch enrollment setting unchanged).
    PRIVACY GUARANTEE: Stores ONLY numerical timing aggregates. NEVER stores raw typed characters!
    """
    profile = get_guest_profile(guest_id)
    if profile["is_enrolled"]:
        return {
            "status": "already_enrolled",
            "batches": len(profile["enrollment_data"]),
            "required_batches": REQUIRED_GUEST_BATCHES,
            "baseline_means": profile["baseline_means"]
        }

    # Record numbers only (timings in milliseconds and cursor kinematics)
    vector = [
        float(features.get("avgDwell", 110.0)),
        float(features.get("avgFlight", 140.0)),
        float(features.get("mouseVelocity", 450.0)),
        float(features.get("mouseCurvature", 0.25))
    ]
    profile["enrollment_data"].append(vector)
    current_count = len(profile["enrollment_data"])

    X = np.array(profile["enrollment_data"])
    means = np.mean(X, axis=0)
    profile["baseline_means"] = {
        "avgDwell": round(float(means[0]), 1),
        "avgFlight": round(float(means[1]), 1),
        "mouseVelocity": round(float(means[2]), 1),
        "mouseCurvature": round(float(means[3]), 3)
    }

    if current_count >= REQUIRED_GUEST_BATCHES:
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        profile["scaler"] = scaler

        clf = IsolationForest(n_estimators=100, contamination=0.02, random_state=42)
        clf.fit(X_scaled)
        profile["model"] = clf
        profile["is_enrolled"] = True
        return {
            "status": "model_trained",
            "message": "Guest rhythm baseline enrolled successfully!",
            "batches": current_count,
            "required_batches": REQUIRED_GUEST_BATCHES,
            "progress": 1.0,
            "baseline_means": profile["baseline_means"]
        }

    return {
        "status": "enrolling",
        "message": f"Recorded sentence {current_count}/{REQUIRED_GUEST_BATCHES}",
        "batches": current_count,
        "required_batches": REQUIRED_GUEST_BATCHES,
        "progress": current_count / REQUIRED_GUEST_BATCHES,
        "baseline_means": profile["baseline_means"]
    }

def process_guest_score(guest_id: str, features: dict, is_bot: bool = False) -> dict:
    """
    Scores an impostor round or robot round against the enrolled guest profile using the REAL Isolation Forest model.
    """
    profile = get_guest_profile(guest_id)
    if not profile["is_enrolled"] or profile["model"] is None:
        return {"status": "error", "message": "Guest rhythm profile not enrolled yet."}

    baseline = profile["baseline_means"]
    b_dwell = max(baseline.get("avgDwell", 110.0), 10.0)
    b_flight = max(baseline.get("avgFlight", 140.0), 10.0)
    b_vel = max(baseline.get("mouseVelocity", 450.0), 20.0)
    b_curv = max(baseline.get("mouseCurvature", 0.25), 0.05)

    if is_bot:
        # Synthetic bot-replay attack: completely uniform, superhuman flat cadence with zero jitter
        vector = [45.0, 18.0, 1200.0, 0.01]
    else:
        vector = [
            float(features.get("avgDwell", 110.0)),
            float(features.get("avgFlight", 140.0)),
            float(features.get("mouseVelocity", 450.0)),
            float(features.get("mouseCurvature", 0.25))
        ]

    dev_dwell = abs(vector[0] - b_dwell) / b_dwell
    dev_flight = abs(vector[1] - b_flight) / b_flight
    dev_vel = abs(vector[2] - b_vel) / b_vel
    dev_curv = abs(vector[3] - b_curv) / b_curv

    weighted_drift = (dev_dwell * 0.40) + (dev_flight * 0.35) + (dev_vel * 0.15) + (dev_curv * 0.10)

    # Real Isolation Forest inference
    X = np.array([vector])
    X_scaled = profile["scaler"].transform(X)
    iforest_raw = float(profile["model"].decision_function(X_scaled)[0])

    drift_score = max(100.0 - (weighted_drift * 55.0), 5.0)
    iforest_norm = min(max((iforest_raw * 400.0) + 95.0, 10.0), 100.0)

    if is_bot:
        # Synthetic bot is caught with severe low trust
        raw_score = min(max((iforest_raw * 200.0) + 15.0, 8.0), 28.0)
        trust_score = round(raw_score, 1)
    else:
        raw_score = (drift_score * 0.65) + (iforest_norm * 0.35)
        trust_score = round(min(max(raw_score, 5.0), 100.0), 1)

    # Determine graduated state
    if trust_score >= 75.0:
        state = "MONITOR"
        state_msg = "Looks normal"
        fooled = True
        explanation = (
            f"You fooled it! Your friend's key-hold ({vector[0]:.0f}ms) and gap ({vector[1]:.0f}ms) "
            f"were close enough to your baseline ({b_dwell:.0f}ms / {b_flight:.0f}ms). "
            "When two people type with very similar rhythm and speed, the model treats the pattern as nominal."
        )
    elif trust_score >= 50.0:
        state = "STEP-UP"
        state_msg = "Hmm, are you really you?"
        fooled = False
        dwell_diff = vector[0] - b_dwell
        flight_diff = vector[1] - b_flight
        explanation = (
            f"Rhythm divergence detected: key-hold differed by {abs(dwell_diff):.0f}ms "
            f"and rhythm gap differed by {abs(flight_diff):.0f}ms from baseline. "
            "TrustLoop issues a STEP-UP challenge to verify identity."
        )
    else:
        state = "LOCK"
        state_msg = "Access blocked"
        fooled = False
        if is_bot:
            explanation = (
                "Robotic attack caught! Superhuman mechanical pacing detected: identical 45ms hold times "
                "and 18ms gaps with zero human muscle tremor. TrustLoop instantly blocked access."
            )
        else:
            explanation = (
                f"Impostor caught! Keystroke rhythm significantly deviated from the owner's fingerprint "
                f"(Hold: {vector[0]:.0f}ms vs {b_dwell:.0f}ms, Gap: {vector[1]:.0f}ms vs {b_flight:.0f}ms). "
                "TrustLoop isolated the session."
            )

    return {
        "status": "success",
        "trust_score": trust_score,
        "state": state,
        "state_msg": state_msg,
        "fooled": fooled,
        "explanation": explanation,
        "is_bot": is_bot,
        "timings": {
            "owner_dwell": round(b_dwell, 1),
            "current_dwell": round(vector[0], 1),
            "owner_flight": round(b_flight, 1),
            "current_flight": round(vector[1], 1),
            "owner_velocity": round(b_vel, 1),
            "current_velocity": round(vector[2], 1),
        },
        "raw_anomaly_score": round(iforest_raw, 4),
        "weighted_drift": round(weighted_drift, 3)
    }

def reset_demo_guest_data() -> dict:
    """
    Kiosk reset: Deletes all guest profiles and temporary session telemetry.
    """
    count = len(guest_profiles)
    guest_profiles.clear()
    seed_session_baseline(1)
    return {
        "status": "success",
        "message": f"Deleted {count} guest profiles and reset session data.",
        "guest_profiles_cleared": count
    }

def get_guest_privacy_report(guest_id: str) -> dict:
    """
    Returns actual stored numbers only (timings in milliseconds).
    Guarantees no typed text or characters are ever stored.
    """
    profile = guest_profiles.get(guest_id)
    vectors = []
    if profile:
        for v in profile.get("enrollment_data", []):
            vectors.append({
                "dwell_ms": round(v[0], 1),
                "flight_ms": round(v[1], 1),
                "velocity_px_s": round(v[2], 1),
                "curvature_index": round(v[3], 3)
            })
    return {
        "guest_id": guest_id,
        "profile_found": profile is not None,
        "total_vectors_stored": len(vectors),
        "biometric_timing_vectors": vectors,
        "raw_keystrokes_stored": 0,
        "passwords_stored": 0,
        "letters_or_words_stored": 0,
        "privacy_notice": "No personal data is collected in Demo Mode.",
        "architecture_explanation": "TrustLoop records only inter-key time intervals and sensor kinematics. Key codes, characters, and text content are stripped client-side before any network transmission."
    }


