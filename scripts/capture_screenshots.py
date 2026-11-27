"""
Automated High-Resolution UI Screenshot Capture for TrustLoop
Captures 1920x1080 full-window screenshots across all active pages and states.
"""
import os
import time
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE_URL = "http://127.0.0.1:5173"
API_URL = "http://127.0.0.1:8000"
OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "outputs", "screenshots")
os.makedirs(OUT_DIR, exist_ok=True)

def setup_driver():
    opts = Options()
    opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1920,1080")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=opts)
    driver.set_window_size(1920, 1080)
    return driver

def get_auth_data(username, password):
    resp = requests.post(f"{API_URL}/api/auth/login", json={"username": username, "password": password})
    if resp.status_code == 200:
        return resp.json()
    raise RuntimeError(f"Login failed for {username}: {resp.status_code} {resp.text}")

def inject_auth(driver, auth_data):
    driver.get(f"{BASE_URL}/")
    time.sleep(1)
    driver.execute_script("""
        const data = arguments[0];
        localStorage.clear();
        sessionStorage.clear();
        localStorage.setItem('trustloop_token', data.access_token);
        localStorage.setItem('trustloop_session_id', String(data.session_id));
        localStorage.setItem('trustloop_user_id', String(data.user_id || 1));
        localStorage.setItem('trustloop_role', data.role);
        localStorage.setItem('trustloop_full_name', data.full_name);
        localStorage.setItem('trustloop_network_isp', data.network_isp || 'Corporate HQ');
        localStorage.setItem('trustloop_initial_trust', String(data.initial_trust || 100));
        localStorage.setItem('trustloop_network_logic', data.network_logic || '');
        localStorage.setItem('trustloop_is_simulated', data.is_simulated ? 'true' : 'false');
    """, auth_data)
    time.sleep(0.5)

def capture_all():
    admin_auth = get_auth_data("admin", "admin123")
    emp_auth = get_auth_data("emp_01", "password123")
    print("Authenticated successfully via backend API!")

    driver = setup_driver()
    try:
        print("[1/15] Capturing Landing Page...")
        driver.get(f"{BASE_URL}/")
        time.sleep(3)
        driver.save_screenshot(os.path.join(OUT_DIR, "01_landing_page.png"))

        print("[2/15] Capturing Login Portal...")
        driver.get(f"{BASE_URL}/login")
        time.sleep(2)
        driver.save_screenshot(os.path.join(OUT_DIR, "02_login_portal.png"))

        print("[3/15] Capturing Demo Challenge Page...")
        driver.get(f"{BASE_URL}/demo/challenge")
        time.sleep(3)
        driver.save_screenshot(os.path.join(OUT_DIR, "03_demo_challenge_page.png"))

        # Inject Admin Auth
        print("Injecting Admin authentication tokens...")
        inject_auth(driver, admin_auth)

        print("[4/15] Capturing Admin Overview...")
        driver.get(f"{BASE_URL}/admin/overview")
        time.sleep(4)
        driver.save_screenshot(os.path.join(OUT_DIR, "04_admin_overview.png"))

        print("[5/15] Capturing Attack Simulations Studio...")
        driver.get(f"{BASE_URL}/admin/simulations")
        time.sleep(3)
        driver.save_screenshot(os.path.join(OUT_DIR, "05_attack_simulations.png"))

        print("[6/15] Capturing Machine Learning Model Evaluation Lab...")
        driver.get(f"{BASE_URL}/admin/evaluation")
        time.sleep(4)
        driver.save_screenshot(os.path.join(OUT_DIR, "06_model_evaluation_lab.png"))

        print("[7/15] Capturing Global Network Threat Map...")
        driver.get(f"{BASE_URL}/admin/network")
        time.sleep(3)
        driver.save_screenshot(os.path.join(OUT_DIR, "07_global_network_threat_map.png"))

        print("[8/15] Capturing Session Detail & Explainability View...")
        driver.get(f"{BASE_URL}/admin/sessions/1")
        time.sleep(3)
        driver.save_screenshot(os.path.join(OUT_DIR, "08_session_detail_explainability.png"))

        print("[9/15] Capturing SOC Audit Log...")
        driver.get(f"{BASE_URL}/admin/audit")
        time.sleep(3)
        driver.save_screenshot(os.path.join(OUT_DIR, "09_soc_audit_log.png"))

        print("[10/15] Capturing Policy Settings & Threshold Controls...")
        driver.get(f"{BASE_URL}/admin/policy")
        time.sleep(3)
        driver.save_screenshot(os.path.join(OUT_DIR, "10_policy_settings_controls.png"))

        print("[11/15] Capturing Employee Directory...")
        driver.get(f"{BASE_URL}/admin/employees")
        time.sleep(3)
        driver.save_screenshot(os.path.join(OUT_DIR, "11_employee_directory.png"))

        print("[12/15] Capturing Why TrustLoop Architecture Page...")
        driver.get(f"{BASE_URL}/admin/why")
        time.sleep(3)
        driver.save_screenshot(os.path.join(OUT_DIR, "12_why_trustloop_architecture.png"))

        # Inject Employee Auth
        print("Injecting Employee authentication tokens...")
        inject_auth(driver, emp_auth)

        print("[13/15] Capturing Employee Workspace (MONITOR State)...")
        driver.get(f"{BASE_URL}/dashboard/workspace")
        time.sleep(4)
        driver.save_screenshot(os.path.join(OUT_DIR, "13_employee_workspace_monitor.png"))

        print("[14/15] Capturing Employee Network Status...")
        driver.get(f"{BASE_URL}/dashboard/network")
        time.sleep(3)
        driver.save_screenshot(os.path.join(OUT_DIR, "14_employee_network_status.png"))

        print("[15/15] Capturing Employee Alerts...")
        driver.get(f"{BASE_URL}/dashboard/alerts")
        time.sleep(3)
        driver.save_screenshot(os.path.join(OUT_DIR, "15_employee_alerts.png"))

        print("All 15 screenshots captured successfully with clean authenticated state!")

    finally:
        driver.quit()

if __name__ == "__main__":
    capture_all()
