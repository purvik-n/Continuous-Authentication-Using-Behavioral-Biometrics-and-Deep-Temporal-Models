"""
TrustLoop Demo Database Seeder
==============================
Fills the SQLite database with realistic employees, active and historical sessions,
explainability breakdown telemetry, network events, and threat alerts.
Safe to run repeatedly (idempotent upserts).
"""

import os
import sys
import json
import datetime
from passlib.context import CryptContext

# Add backend directory to path
BACKEND_DIR = os.path.join(os.path.dirname(__file__), "backend")
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from db import engine, SessionLocal, init_db, _migrate_session_columns
from models import Base, User, Session as SessionModel, Setting, CorporateAllowlist, NetworkEvent

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

DEMO_EMPLOYEES = [
    {
        "username": "admin",
        "full_name": "System Administrator",
        "department": "IT Information Security",
        "role": "admin",
        "password": "admin123"
    },
    {
        "username": "emp_01",
        "full_name": "Alice Smith",
        "department": "Engineering & DevOps",
        "role": "employee",
        "password": "password123"
    },
    {
        "username": "emp_02",
        "full_name": "Bob Jones",
        "department": "Financial Operations",
        "role": "employee",
        "password": "password456"
    },
    {
        "username": "emp_03",
        "full_name": "Clara Vance",
        "department": "AI Infrastructure & ML",
        "role": "employee",
        "password": "password789"
    },
    {
        "username": "emp_04",
        "full_name": "Devon Ray",
        "department": "Customer Architecture",
        "role": "employee",
        "password": "password321"
    }
]

def seed_demo_data():
    """Seeds realistic demo data into TrustLoop database."""
    print("[TrustLoop Seeder] Initializing database schema...")
    init_db()
    db = SessionLocal()

    now = datetime.datetime.now()
    two_hours_ago = now - datetime.timedelta(hours=2)
    yesterday = now - datetime.timedelta(days=1)

    try:
        # 1. Upsert Users
        print("[TrustLoop Seeder] Seeding enterprise employee identities...")
        user_map = {}
        for emp_info in DEMO_EMPLOYEES:
            user = db.query(User).filter(User.username == emp_info["username"]).first()
            if not user:
                user = User(
                    username=emp_info["username"],
                    full_name=emp_info["full_name"],
                    department=emp_info["department"],
                    role=emp_info["role"],
                    password_hash=pwd_context.hash(emp_info["password"]),
                    is_active=True
                )
                db.add(user)
                db.commit()
                db.refresh(user)
            else:
                user.full_name = emp_info["full_name"]
                user.department = emp_info["department"]
                user.role = emp_info["role"]
                user.is_active = True
                user.password_hash = pwd_context.hash(emp_info["password"])
                db.commit()
            user_map[user.username] = user

        # 2. Ensure Default Threshold Settings
        print("[TrustLoop Seeder] Verifying graduated response threshold settings...")
        default_settings = {
            "lock_threshold": "50",
            "step_up_threshold": "75",
            "risk_threshold": "75"
        }
        is_demo = os.environ.get("DEMO_MODE", "").lower() in ("true", "1", "yes") or "--demo" in sys.argv
        if is_demo:
            default_settings["demo_mode"] = "true"

        for k, v in default_settings.items():
            row = db.query(Setting).filter(Setting.key == k).first()
            if not row:
                db.add(Setting(key=k, value=v))
            else:
                row.value = v
        db.commit()

        # 3. Ensure Corporate Allowlist
        print("[TrustLoop Seeder] Seeding corporate network perimeter allowlist...")
        allowlist_items = [
            ("ISP", "Acme Corp Internal Network", "Headquarters corporate intranet fiber"),
            ("IP", "127.0.0.1", "Local development loopback interface"),
            ("IP", "::1", "IPv6 loopback interface"),
            ("ISP", "Cloudflare, Inc.", "Zero-Trust Warp secure edge proxy"),
            ("ASN", "AS13335", "Cloudflare Autonomous System"),
            ("ISP", "Google LLC", "Enterprise cloud authentication gateway"),
            ("ASN", "AS15169", "Google Autonomous System"),
            ("ISP", "Amazon.com, Inc.", "Trusted AWS corporate bastion VPC"),
            ("ASN", "AS16509", "Amazon AWS Autonomous System")
        ]
        for entry_type, val, desc in allowlist_items:
            existing = db.query(CorporateAllowlist).filter(CorporateAllowlist.value == val).first()
            if not existing:
                db.add(CorporateAllowlist(entry_type=entry_type, value=val, description=desc))
        db.commit()

        # 4. Seed Diverse Sessions
        print("[TrustLoop Seeder] Seeding realistic continuous behavioral sessions...")
        # Clear existing sessions for a fresh presentation state
        db.query(SessionModel).delete()
        db.commit()

        # Define 4 realistic demo sessions:
        # Session 1: Alice (Normal - MONITOR state, high trust 98.4)
        alice = user_map["emp_01"]
        s1 = SessionModel(
            user_id=alice.id,
            ip_address="192.168.1.104",
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
            network_isp="Acme Corp Internal Network",
            network_recognized=1,
            network_risk_score=0.0,
            initial_trust_score=100.0,
            trust_score=98.4,
            status="active",
            state="MONITOR",
            lat=37.7749,
            lon=-122.4194,
            asn="AS15169 Acme Internal",
            is_vpn=False,
            is_tor=False,
            is_proxy=False,
            is_datacenter=False,
            avg_latency_ms=11.2,
            jitter_ms=1.4,
            reconnect_count=0,
            started_at=two_hours_ago,
            last_active_at=now,
            device_fingerprint=json.dumps({"browser": "Chrome 122", "os": "Windows 11", "screen": "1920x1080", "timezone": "America/Los_Angeles"}),
            explainability=json.dumps([
                {"name": "Dwell Latency Match", "score": 98.2, "status": "OPTIMAL", "description": "Keypress hold durations consistently align with baseline distribution (mean: 104ms)."},
                {"name": "Flight Time Variance", "score": 97.4, "status": "OPTIMAL", "description": "Inter-key flight intervals match established typing cadence (mean: 138ms)."},
                {"name": "Cursor Trajectory Curvature", "score": 99.1, "status": "OPTIMAL", "description": "Micro-curvature and path velocity conform to natural human biomechanics."},
                {"name": "Network Perimeter Integrity", "score": 100.0, "status": "OPTIMAL", "description": "Direct connection via Acme Corp Internal Network (Allowlisted)."}
            ])
        )
        db.add(s1)

        # Session 2: Bob (Suspicious - STEP-UP state, trust score 71.5)
        bob = user_map["emp_02"]
        s2 = SessionModel(
            user_id=bob.id,
            ip_address="172.56.21.89",
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15",
            network_isp="T-Mobile USA Wireless",
            network_recognized=0,
            network_risk_score=35.0,
            initial_trust_score=85.0,
            trust_score=71.5,
            status="active",
            state="STEP-UP",
            lat=34.0522,
            lon=-118.2437,
            asn="AS21928 T-Mobile",
            is_vpn=False,
            is_tor=False,
            is_proxy=False,
            is_datacenter=False,
            avg_latency_ms=68.5,
            jitter_ms=24.1,
            reconnect_count=2,
            started_at=now - datetime.timedelta(minutes=45),
            last_active_at=now,
            device_fingerprint=json.dumps({"browser": "Safari 17", "os": "macOS Sonoma", "screen": "1440x900", "timezone": "America/Los_Angeles"}),
            explainability=json.dumps([
                {"name": "Dwell Latency Shift", "score": 73.0, "status": "WARNING", "description": "Average hold time elevated (+42ms), indicating fatigue or secondary user."},
                {"name": "Flight Interval Anomaly", "score": 69.4, "status": "WARNING", "description": "Typing rhythm exhibiting erratic pacing across standard sequences."},
                {"name": "Mouse Kinematic Jerk", "score": 72.8, "status": "WARNING", "description": "Abrupt velocity stops and high jerk ratios diverging from enrolled baseline."},
                {"name": "Untrusted Cellular Carrier", "score": 65.0, "status": "WARNING", "description": "Cellular roaming IP not present in corporate perimeter allowlist."}
            ])
        )
        db.add(s2)

        # Session 3: Clara (Attack / Compromise - LOCK state, trust score 32.8)
        clara = user_map["emp_03"]
        s3 = SessionModel(
            user_id=clara.id,
            ip_address="185.220.101.5",
            user_agent="Mozilla/5.0 (X11; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/115.0",
            network_isp="Tor Anonymizing Exit Router",
            network_recognized=0,
            network_risk_score=92.0,
            initial_trust_score=50.0,
            trust_score=32.8,
            status="locked",
            state="LOCK",
            lat=52.3676,
            lon=4.9041,
            asn="AS208323 Anonymized Node",
            is_vpn=True,
            is_tor=True,
            is_proxy=True,
            is_datacenter=True,
            avg_latency_ms=342.0,
            jitter_ms=189.5,
            reconnect_count=5,
            started_at=now - datetime.timedelta(minutes=20),
            last_active_at=now - datetime.timedelta(minutes=2),
            device_fingerprint=json.dumps({"browser": "Firefox 115", "os": "Linux", "screen": "1366x768", "timezone": "Europe/Amsterdam"}),
            explainability=json.dumps([
                {"name": "Critical Tor Ingress", "score": 8.0, "status": "CRITICAL", "description": "Session traffic originates from verified Tor public exit node (185.220.101.5)."},
                {"name": "Impossible Travel Speed", "score": 5.0, "status": "CRITICAL", "description": "Location jump from San Francisco to Amsterdam (8,800 km in 90 seconds, > 350,000 km/h)."},
                {"name": "Keystroke Cadence Impostor", "score": 24.1, "status": "CRITICAL", "description": "Continuous keystroke vectors deviate by > 4.2 sigma from enrolled user model."},
                {"name": "Synthetic Mouse Trajectory", "score": 22.0, "status": "CRITICAL", "description": "Linear point-to-point cursor interpolation with near-zero angular variation."}
            ])
        )
        db.add(s3)

        # Session 4: Devon (Normal - MONITOR state, trust score 91.2)
        devon = user_map["emp_04"]
        s4 = SessionModel(
            user_id=devon.id,
            ip_address="104.28.19.45",
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 14_2) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
            network_isp="Cloudflare, Inc.",
            network_recognized=1,
            network_risk_score=0.0,
            initial_trust_score=95.0,
            trust_score=91.2,
            status="active",
            state="MONITOR",
            lat=40.7128,
            lon=-74.0060,
            asn="AS13335 Cloudflare",
            is_vpn=False,
            is_tor=False,
            is_proxy=False,
            is_datacenter=False,
            avg_latency_ms=18.4,
            jitter_ms=2.1,
            reconnect_count=0,
            started_at=now - datetime.timedelta(hours=1),
            last_active_at=now,
            device_fingerprint=json.dumps({"browser": "Chrome 121", "os": "macOS Sonoma", "screen": "2560x1440", "timezone": "America/New_York"}),
            explainability=json.dumps([
                {"name": "Dwell Latency Match", "score": 93.4, "status": "OPTIMAL", "description": "Hold timings closely track individual biometric baseline."},
                {"name": "Flight Interval Consistency", "score": 90.8, "status": "OPTIMAL", "description": "Dwell/flight acceleration curve remains stable."},
                {"name": "Smooth Cursor Kinematics", "score": 89.5, "status": "OPTIMAL", "description": "Natural human trajectory with consistent speed variance."},
                {"name": "Secure Gateway Authentication", "score": 100.0, "status": "OPTIMAL", "description": "Routed via verified corporate Cloudflare Zero-Trust edge."}
            ])
        )
        db.add(s4)
        db.commit()

        # Pre-seed realistic biometric baselines so no session shows 0/15
        try:
            from biometrics import seed_session_baseline
            for sess in [s1, s2, s4]:
                seed_session_baseline(sess.id)
            print("[TrustLoop Seeder] Seeded full biometric baseline models (15/15 batches).")
        except Exception as b_err:
            print(f"[TrustLoop Seeder] Biometrics baseline note: {b_err}")

        # 5. Seed Realistic Network Events / Alerts
        print("[TrustLoop Seeder] Seeding audit log events and threat notifications...")
        db.query(NetworkEvent).delete()
        db.commit()

        events_data = [
            {
                "session_id": s3.id,
                "user_id": clara.id,
                "event_type": "TOR_EXIT_NODE_DETECTED",
                "severity": "critical",
                "risk_score": 95.0,
                "ip_address": "185.220.101.5",
                "location": "Amsterdam, Netherlands",
                "details": "Connection routed through verified Tor Exit Relay. Direct quarantine initiated.",
                "timestamp": now - datetime.timedelta(minutes=18)
            },
            {
                "session_id": s3.id,
                "user_id": clara.id,
                "event_type": "IMPOSSIBLE_TRAVEL",
                "severity": "critical",
                "risk_score": 98.0,
                "ip_address": "185.220.101.5",
                "location": "Amsterdam, Netherlands",
                "details": "Impossible travel jump: SF to Amsterdam (8,800 km in 90 seconds, > 350,000 km/h).",
                "timestamp": now - datetime.timedelta(minutes=17)
            },
            {
                "session_id": s3.id,
                "user_id": clara.id,
                "event_type": "SESSION_STATE_TRANSITION",
                "severity": "critical",
                "risk_score": 95.0,
                "ip_address": "185.220.101.5",
                "location": "Amsterdam, Netherlands",
                "details": "Session transitioned to LOCK quarantine state. Tokens revoked.",
                "timestamp": now - datetime.timedelta(minutes=16)
            },
            {
                "session_id": s2.id,
                "user_id": bob.id,
                "event_type": "STEP_UP_CHALLENGE_ISSUED",
                "severity": "medium",
                "risk_score": 35.0,
                "ip_address": "172.56.21.89",
                "location": "Los Angeles, CA",
                "details": "Trust score dipped below step-up threshold (71.5 < 75.0). User prompted for verification.",
                "timestamp": now - datetime.timedelta(minutes=30)
            },
            {
                "session_id": s2.id,
                "user_id": bob.id,
                "event_type": "DEVICE_FINGERPRINT_DRIFT",
                "severity": "medium",
                "risk_score": 30.0,
                "ip_address": "172.56.21.89",
                "location": "Los Angeles, CA",
                "details": "Secondary browser and screen resolution detected on cellular connection.",
                "timestamp": now - datetime.timedelta(minutes=35)
            },
            {
                "session_id": s1.id,
                "user_id": alice.id,
                "event_type": "CORPORATE_ALLOWLIST_VERIFIED",
                "severity": "low",
                "risk_score": 0.0,
                "ip_address": "192.168.1.104",
                "location": "San Francisco, CA",
                "details": "Connection verified via internal Acme Corp campus fiber network.",
                "timestamp": now - datetime.timedelta(hours=1, minutes=50)
            },
            {
                "session_id": s4.id,
                "user_id": devon.id,
                "event_type": "CONTINUOUS_VERIFICATION_PASS",
                "severity": "low",
                "risk_score": 0.0,
                "ip_address": "104.28.19.45",
                "location": "New York, NY",
                "details": "Continuous keystroke & mouse kinematics match enrolled profile (91.2% confidence).",
                "timestamp": now - datetime.timedelta(minutes=55)
            }
        ]

        for ed in events_data:
            ev = NetworkEvent(
                session_id=ed["session_id"],
                user_id=ed["user_id"],
                event_type=ed["event_type"],
                severity=ed["severity"],
                risk_score=ed["risk_score"],
                ip_address=ed["ip_address"],
                location=ed["location"],
                details=ed["details"],
                timestamp=ed["timestamp"]
            )
            db.add(ev)
        db.commit()

        print("[TrustLoop Seeder] Successfully seeded demo dataset:")
        print(f"  -> {len(DEMO_EMPLOYEES)} Users (admin, emp_01..emp_04)")
        print(f"  -> 4 Active/Representative Sessions (MONITOR: 2, STEP-UP: 1, LOCK: 1)")
        print(f"  -> {len(events_data)} Network & Audit Events")
        print(f"  -> {len(allowlist_items)} Corporate Allowlist Entries")
        return {
            "status": "success",
            "users_seeded": len(DEMO_EMPLOYEES),
            "sessions_seeded": 4,
            "events_seeded": len(events_data)
        }

    except Exception as e:
        db.rollback()
        print(f"[TrustLoop Seeder] Error seeding demo data: {e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    seed_demo_data()
