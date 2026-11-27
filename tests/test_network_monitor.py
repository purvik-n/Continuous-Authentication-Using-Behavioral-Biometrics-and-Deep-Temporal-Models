import datetime
import pytest
from network_monitor import (
    haversine_distance_km,
    check_impossible_travel,
    lookup_ip_telemetry,
    evaluate_network_risk,
    get_latency_tracker
)
from models import Session as SessionModel
from db import SessionLocal

def test_haversine_distance():
    # SF (37.7749, -122.4194) to London (51.5074, -0.1278) ~ 8610 km
    dist = haversine_distance_km(37.7749, -122.4194, 51.5074, -0.1278)
    assert 8500 < dist < 8700

    # Same location -> 0 km
    same_dist = haversine_distance_km(40.7128, -74.0060, 40.7128, -74.0060)
    assert same_dist == pytest.approx(0.0, abs=0.01)


def test_impossible_travel():
    t0 = datetime.datetime.now(datetime.timezone.utc)
    t_10s = t0 + datetime.timedelta(seconds=10)

    # 8600 km in 10 seconds -> >900 km/h -> impossible!
    res_impossible = check_impossible_travel(
        37.7749, -122.4194, t0,
        51.5074, -0.1278, t_10s
    )
    assert res_impossible["impossible"] is True
    assert res_impossible["speed_kmh"] > 900.0

    # 8600 km in 14 hours -> flight speed ~615 km/h -> physically plausible
    t_14h = t0 + datetime.timedelta(hours=14)
    res_possible = check_impossible_travel(
        37.7749, -122.4194, t0,
        51.5074, -0.1278, t_14h
    )
    assert res_possible["impossible"] is False

    # Under 50 km perimeter movement -> not impossible
    res_local = check_impossible_travel(
        37.7749, -122.4194, t0,
        37.7800, -122.4100, t_10s
    )
    assert res_local["impossible"] is False


def test_tor_and_vpn_risk_scoring():
    db = SessionLocal()
    try:
        sess = SessionModel(
            user_id=1,
            ip_address="185.220.101.5",
            status="active"
        )
        # Tor Exit Node
        tor_telemetry = {"is_tor": True, "isp": "Tor Relay Router", "lat": 52.52, "lon": 13.405}
        tor_eval = evaluate_network_risk(sess, "185.220.101.5", tor_telemetry, None, db)
        assert tor_eval["breakdown"]["tor_node"]["status"] == "FAIL"
        assert tor_eval["network_risk_score"] >= 40.0

        # Commercial VPN / Datacenter Proxy
        vpn_telemetry = {"is_vpn": True, "proxy": True, "isp": "Mullvad VPN", "lat": 59.3, "lon": 18.0}
        vpn_eval = evaluate_network_risk(sess, "185.156.172.5", vpn_telemetry, None, db)
        assert vpn_eval["breakdown"]["vpn_proxy"]["status"] == "FAIL"
    finally:
        db.close()


def test_latency_tracker():
    tracker = get_latency_tracker(session_id=777)
    stats_empty = tracker.get_stats()
    assert stats_empty["avg_latency_ms"] >= 0.0

    # Record round trips
    now = datetime.datetime.now().timestamp()
    tracker.record_pong(client_time=now - 0.025)
    stats = tracker.get_stats()
    assert stats["avg_latency_ms"] > 0.0
