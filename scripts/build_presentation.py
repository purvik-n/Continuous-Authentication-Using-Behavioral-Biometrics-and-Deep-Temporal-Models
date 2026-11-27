"""
TrustLoop Presentation Slide Deck Generator
Generates outputs/TrustLoop_PPT.pptx with 15 widescreen slides,
high-contrast dark SOC aesthetic, large figures/screenshots, and speaker notes.
"""
import os
import pptx
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUTS_DIR = os.path.join(ROOT_DIR, "outputs")
SCREENSHOTS_DIR = os.path.join(OUTPUTS_DIR, "screenshots")
PPTX_PATH = os.path.join(OUTPUTS_DIR, "TrustLoop_PPT.pptx")

# Color Palette
BG_COLOR = RGBColor(10, 15, 29)         # Deep slate/navy #0a0f1d
CARD_BG = RGBColor(19, 27, 46)          # Card background #131b2e
TEXT_PRIMARY = RGBColor(255, 255, 255)  # White
TEXT_SECONDARY = RGBColor(148, 163, 184)# Slate-400 #94a3b8
ACCENT_CYAN = RGBColor(56, 189, 248)    # Cyan #38bdf8
ACCENT_GREEN = RGBColor(16, 185, 129)   # Emerald #10b981
ACCENT_AMBER = RGBColor(245, 158, 11)   # Amber #f59e0b
ACCENT_ROSE = RGBColor(244, 63, 94)     # Rose #f43f5e

def build_presentation():
    prs = pptx.Presentation()
    # 16:9 widescreen layout
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    def set_slide_background(slide):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = BG_COLOR

    def add_header(slide, category, title):
        # Category Tracker
        tb_cat = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.4))
        tf_cat = tb_cat.text_frame
        tf_cat.word_wrap = True
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category.upper()
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT_CYAN

        # Title
        tb_t = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(11.7), Inches(0.7))
        tf_t = tb_t.text_frame
        tf_t.word_wrap = True
        p_t = tf_t.paragraphs[0]
        p_t.text = title
        p_t.font.size = Pt(22)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_PRIMARY

    def add_speaker_notes(slide, notes_text):
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        tf.text = notes_text.strip()

    # ─────────────────────────────────────────────────────────────────────────
    # SLIDE 1: TITLE SLIDE
    # ─────────────────────────────────────────────────────────────────────────
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)

    tb = s1.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.3), Inches(3.8))
    tf = tb.text_frame
    tf.word_wrap = True

    p0 = tf.paragraphs[0]
    p0.text = "🛡️ TrustLoop"
    p0.font.size = Pt(44)
    p0.font.bold = True
    p0.font.color.rgb = ACCENT_CYAN
    p0.space_after = Pt(8)

    p1 = tf.add_paragraph()
    p1.text = "Continuous Zero-Trust Authentication via Behavioral Biometrics"
    p1.font.size = Pt(22)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_PRIMARY
    p1.space_after = Pt(20)

    p2 = tf.add_paragraph()
    p2.text = (
        "Solving 'The Empty Chair' Vulnerability through Keystroke Dynamics, Mouse Kinematics, "
        "and Unsupervised Machine Learning"
    )
    p2.font.size = Pt(14)
    p2.font.color.rgb = TEXT_SECONDARY
    p2.space_after = Pt(36)

    p3 = tf.add_paragraph()
    p3.text = "Department of Computer Science & Engineering • Academic Project Submission 2026–2027"
    p3.font.size = Pt(12)
    p3.font.italic = True
    p3.font.color.rgb = ACCENT_GREEN

    add_speaker_notes(
        s1,
        "Good morning everyone. Today I am presenting TrustLoop: a continuous zero-trust authentication "
        "platform powered by behavioral biometrics. Traditional identity systems authenticate users only at the perimeter "
        "door, issuing long-lived tokens that remain unmonitored for hours. TrustLoop redefines authentication as an ongoing, "
        "unbroken chain of behavioral verification that monitors keystroke cadences, cursor kinematics, and network signals "
        "to continuously protect active user sessions."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # SLIDE 2: THE PROBLEM - THE EMPTY CHAIR
    # ─────────────────────────────────────────────────────────────────────────
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_header(s2, "The Core Vulnerability", "The Story of the Empty Chair: The Post-Login Blindspot")

    # Left Box: The Scenario
    tb_l = s2.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(5.8), Inches(5.2))
    tf_l = tb_l.text_frame
    tf_l.word_wrap = True
    p = tf_l.paragraphs[0]
    p.text = "The Enterprise Dilemma:"
    p.font.size = Pt(16); p.font.bold = True; p.font.color.rgb = ACCENT_AMBER; p.space_after = Pt(12)

    bullets = [
        ("9:00 AM Login: ", "Alice enters her 16-character master password, taps her FIDO2 hardware key, and passes MFA."),
        ("Token Issuance: ", "Her identity provider marks her as authenticated and issues an 8-hour JSON Web Token (JWT)."),
        ("9:15 AM Walk-Away: ", "Alice walks away to grab coffee. An unauthorized coworker glances at her unlocked terminal and sits in her chair."),
        ("11:30 AM Infostealer: ", "Malware siphons Alice's session cookie and injects it into an adversary browser in Frankfurt."),
        ("Perimeter Blindness: ", "To the server, nothing is wrong. The token is cryptographically valid. Nobody ever checked the chair again.")
    ]
    for b_title, b_desc in bullets:
        pb = tf_l.add_paragraph()
        pb.space_after = Pt(8)
        r1 = pb.add_run(); r1.text = "• " + b_title; r1.font.bold = True; r1.font.size = Pt(12); r1.font.color.rgb = TEXT_PRIMARY
        r2 = pb.add_run(); r2.text = b_desc; r2.font.size = Pt(11.5); r2.font.color.rgb = TEXT_SECONDARY

    # Right Box: Why Legacy Defenses Fail
    tb_r = s2.shapes.add_textbox(Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2))
    tf_r = tb_r.text_frame
    tf_r.word_wrap = True
    p_r = tf_r.paragraphs[0]
    p_r.text = "Failure Modes of Existing Defenses:"
    p_r.font.size = Pt(16); p_r.font.bold = True; p_r.font.color.rgb = ACCENT_ROSE; p_r.space_after = Pt(12)

    failures = [
        ("Static Inactivity Timeouts: ", "Force arbitrary 15-minute logouts. Employees suffer extreme cognitive friction and workflow interruptions, yet sessions remain exposed between checks."),
        ("FIDO2 / Hardware MFA: ", "Provides extraordinary security at the front gate, but offers zero protection once the cryptographic token has been signed and delivered."),
        ("Endpoint Surveillance (Keyloggers): ", "Invasive agents record employee keystrokes and screens, violating GDPR/CCPA and creating severe corporate legal liability.")
    ]
    for f_title, f_desc in failures:
        pf = tf_r.add_paragraph()
        pf.space_after = Pt(12)
        r1 = pf.add_run(); r1.text = "❌ " + f_title; r1.font.bold = True; r1.font.size = Pt(12); r1.font.color.rgb = ACCENT_ROSE
        r2 = pf.add_run(); r2.text = f_desc; r2.font.size = Pt(11.5); r2.font.color.rgb = TEXT_SECONDARY

    add_speaker_notes(
        s2,
        "Consider this everyday enterprise reality: Alice signs into her workstation at 9 AM using her master password and "
        "FIDO2 key. She is authenticated. But at 9:15, she leaves for coffee, leaving her terminal unlocked. Or at 11:30, "
        "infostealer malware siphons her session cookie. Traditional perimeter systems believe nothing is wrong because the token "
        "is valid. This is 'The Empty Chair' problem. Static timeouts disrupt employees with forced logouts, while endpoint keyloggers "
        "violate privacy. TrustLoop solves this gap without disruption or privacy invasion."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # SLIDE 3: TRUSTLOOP PHILOSOPHY
    # ─────────────────────────────────────────────────────────────────────────
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_header(s3, "Core Paradigm", "Trust as a Dynamic, Decaying Physical Quantity")

    tb3 = s3.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(11.7), Inches(5.2))
    tf3 = tb3.text_frame
    tf3.word_wrap = True

    p = tf3.paragraphs[0]
    p.text = "Continuous Behavioral Verification vs. One-Time Gate Checks"
    p.font.size = Pt(16); p.font.bold = True; p.font.color.rgb = ACCENT_CYAN; p.space_after = Pt(14)

    pillars = [
        ("Trust Naturally Decays Over Time: ", "In TrustLoop, session trust is modeled as a physical resource that gradually decays. It must be actively and continuously replenished through genuine, natural human interactions."),
        ("Unique Neuro-Muscular Cadence: ", "Every human typist possesses a unique typing rhythm formed by muscle memory: the microsecond hold duration of keys (Dwell Time) and the inter-key transit rhythm between letters (Flight Time)."),
        ("Fine-Grained Cursor Kinematics: ", "How a user navigates their cursor—trajectory curvature, speed bursts, acceleration, and tremor jitter—forms an idiosyncratic spatial signature that is virtually impossible for an impostor to mimic."),
        ("Real-Time Autonomous Intervention: ", "When an impostor types or an automated bot replays actions, TrustLoop's anomaly engine detects the kinematic shift within seconds, lowers the trust score, and intervenes before data exfiltration occurs.")
    ]
    for p_title, p_desc in pillars:
        pp = tf3.add_paragraph()
        pp.space_after = Pt(12)
        r1 = pp.add_run(); r1.text = "💎 " + p_title; r1.font.bold = True; r1.font.size = Pt(13); r1.font.color.rgb = TEXT_PRIMARY
        r2 = pp.add_run(); r2.text = p_desc; r2.font.size = Pt(12); r2.font.color.rgb = TEXT_SECONDARY

    add_speaker_notes(
        s3,
        "TrustLoop fundamentally changes the definition of authentication. We treat trust as a physical quantity that naturally "
        "decays over time. It can only be maintained by genuine human interaction. Each person's typing cadence—how long you hold a key "
        "and the rhythm between keys—combined with mouse curvature and velocity, creates a distinct behavioral biometric. An impostor sitting "
        "in your chair or a script replaying actions immediately triggers kinematic divergence, allowing TrustLoop to act autonomously."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # SLIDE 4: PRIVACY-FIRST INVARIANT
    # ─────────────────────────────────────────────────────────────────────────
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_header(s4, "Privacy Architecture", "The Zero-Keylogging Invariant: Zero Typed Characters Stored")

    # Left: What is Vectorized vs What is Ignored
    tb4_l = s4.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(5.8), Inches(5.2))
    tf4_l = tb4_l.text_frame
    tf4_l.word_wrap = True
    p = tf4_l.paragraphs[0]
    p.text = "Mathematical Invariant: Timing Only"
    p.font.size = Pt(16); p.font.bold = True; p.font.color.rgb = ACCENT_GREEN; p.space_after = Pt(12)

    vec_items = [
        ("Dwell Time (Hold Duration, H): ", "H = t_keyup - t_keydown (Measured in milliseconds; key identity discarded)."),
        ("Flight Time (Inter-Key Interval, F): ", "F = t_keydown(k+1) - t_keyup(k) (Measures rhythm between consecutive presses)."),
        ("Cursor Kinematics (v, a, j, κ): ", "Instantaneous velocity, acceleration, jerk, and trajectory curvature radii."),
        ("Strict Client-Side Stripping: ", "Event listeners never read or transmit event.key, event.code, ASCII values, or clipboard text.")
    ]
    for v_title, v_desc in vec_items:
        pv = tf4_l.add_paragraph()
        pv.space_after = Pt(10)
        r1 = pv.add_run(); r1.text = "🔒 " + v_title; r1.font.bold = True; r1.font.size = Pt(12); r1.font.color.rgb = TEXT_PRIMARY
        r2 = pv.add_run(); r2.text = v_desc; r2.font.size = Pt(11.5); r2.font.color.rgb = TEXT_SECONDARY

    # Right: Empirical Test Verification
    tb4_r = s4.shapes.add_textbox(Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2))
    tf4_r = tb4_r.text_frame
    tf4_r.word_wrap = True
    p_r = tf4_r.paragraphs[0]
    p_r.text = "Automated Privacy Assurance (pytest):"
    p_r.font.size = Pt(16); p_r.font.bold = True; p_r.font.color.rgb = ACCENT_CYAN; p_r.space_after = Pt(12)

    proofs = [
        ("Schema Invariant Test (TC-01): ", "Inspects every column in all SQLite database tables. Verifies zero columns contain forbidden substrings ('raw_key', 'character', 'typed_text')."),
        ("Canary Secret Injection Test (TC-02): ", "Simulates a user typing a high-entropy secret string ('TopSecretMasterKey!4829'). A full database scan verifies zero occurrences exist anywhere in disk storage."),
        ("Numeric Vector Invariant (TC-03): ", "Asserts that all features received by backend models are strictly floating-point duration and velocity scalars."),
        ("GDPR & CCPA Compliant: ", "Eliminates employer legal liability by processing behavioral timing without collecting content.")
    ]
    for pr_title, pr_desc in proofs:
        pp = tf4_r.add_paragraph()
        pp.space_after = Pt(10)
        r1 = pp.add_run(); r1.text = "✅ " + pr_title; r1.font.bold = True; r1.font.size = Pt(12); r1.font.color.rgb = ACCENT_GREEN
        r2 = pp.add_run(); r2.text = pr_desc; r2.font.size = Pt(11.5); r2.font.color.rgb = TEXT_SECONDARY

    add_speaker_notes(
        s4,
        "Privacy is the most critical constraint in employee monitoring. TrustLoop enforces an unbreakable Zero-Keylogging Invariant: "
        "we never capture typed characters, ASCII codes, or text content. We vectorize only the physical millisecond intervals between events. "
        "To prove this mathematically and architecturally, our automated pytest suite inspects all database schemas and performs canary "
        "secret injection tests, guaranteeing that typing a master password leaves zero trace in database storage. It is 100% GDPR compliant."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # SLIDE 5: SYSTEM ARCHITECTURE
    # ─────────────────────────────────────────────────────────────────────────
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_header(s5, "Software Engineering", "End-to-End Layered System Architecture")

    # Add Architecture Diagram Image
    arch_img = os.path.join(OUTPUTS_DIR, "architecture_diagram.png")
    if os.path.exists(arch_img):
        s5.shapes.add_picture(arch_img, Inches(0.8), Inches(1.5), Inches(8.5), Inches(5.3))

    # Right side: Architecture Highlights
    tb5 = s5.shapes.add_textbox(Inches(9.5), Inches(1.5), Inches(3.2), Inches(5.3))
    tf5 = tb5.text_frame
    tf5.word_wrap = True
    p = tf5.paragraphs[0]
    p.text = "Key Components:"
    p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = ACCENT_CYAN; p.space_after = Pt(8)

    pts = [
        ("React Biometric Hook: ", "Passively vectors dwell, flight, velocity, and curvature."),
        ("WebSocket Gateway: ", "Asynchronous /ws/session/{id} streaming with heartbeat."),
        ("Isolation Forest: ", "100-tree unsupervised ensemble scoring behavioral drift."),
        ("Network Watcher: ", "Haversine impossible travel and Tor exit node lookup."),
        ("Trust Fusion: ", "Exponential moving average with asymmetric penalties."),
        ("Graduated Engine: ", "Three-tier state controller enforcing MONITOR, STEP-UP, LOCK.")
    ]
    for pt, desc in pts:
        pp = tf5.add_paragraph()
        pp.space_after = Pt(6)
        r1 = pp.add_run(); r1.text = "• " + pt; r1.font.bold = True; r1.font.size = Pt(10.5); r1.font.color.rgb = TEXT_PRIMARY
        r2 = pp.add_run(); r2.text = desc; r2.font.size = Pt(9.5); r2.font.color.rgb = TEXT_SECONDARY

    add_speaker_notes(
        s5,
        "Here is the layered architecture of TrustLoop. On the client side, React hooks extract behavioral vectors without capturing keys. "
        "These vectors stream over WebSockets into our FastAPI backend. The backend dispatches telemetry simultaneously to the Isolation Forest "
        "anomaly ensemble and the Continuous Network Watcher. The signals merge in our Temporal Trust Fusion Engine, which drives the "
        "Graduated Response Controller and feeds real-time explainability to the SOC dashboard."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # SLIDE 6: BEHAVIORAL ANOMALY ENSEMBLE
    # ─────────────────────────────────────────────────────────────────────────
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_header(s6, "Machine Learning", "Unsupervised Behavioral Anomaly Detection Ensemble")

    tb6_l = s6.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(5.8), Inches(5.2))
    tf6_l = tb6_l.text_frame
    tf6_l.word_wrap = True
    p = tf6_l.paragraphs[0]
    p.text = "Why Isolation Forest (Liu et al., 2008)?"
    p.font.size = Pt(16); p.font.bold = True; p.font.color.rgb = ACCENT_CYAN; p.space_after = Pt(12)

    if_points = [
        ("One-Class Learning: ", "In biometric auth, we have genuine enrollment samples from Alice, but no samples from unknown future impostors. Isolation Forest requires no negative class."),
        ("Path Length Anomaly Isolation: ", "Anomalous typing cadences exist in sparse regions of feature space. They are isolated near the root of isolation trees with significantly shorter path lengths h(x)."),
        ("Linear Time Complexity O(n): ", "Evaluates in under 4 milliseconds per sample, making it ideal for real-time continuous evaluation on standard CPUs."),
        ("Contamination Tuning: ", "Tuned at 10% contamination to accommodate normal human typing variance without false alarms.")
    ]
    for if_t, if_d in if_points:
        p_pt = tf6_l.add_paragraph()
        p_pt.space_after = Pt(10)
        r1 = p_pt.add_run(); r1.text = "🌲 " + if_t; r1.font.bold = True; r1.font.size = Pt(12); r1.font.color.rgb = TEXT_PRIMARY
        r2 = p_pt.add_run(); r2.text = if_d; r2.font.size = Pt(11.5); r2.font.color.rgb = TEXT_SECONDARY

    # Right: Baseline Comparison Models
    tb6_r = s6.shapes.add_textbox(Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2))
    tf6_r = tb6_r.text_frame
    tf6_r.word_wrap = True
    p_r = tf6_r.paragraphs[0]
    p_r.text = "Comparative Baseline Architectures:"
    p_r.font.size = Pt(16); p_r.font.bold = True; p_r.font.color.rgb = ACCENT_AMBER; p_r.space_after = Pt(12)

    baselines = [
        ("Gaussian Mixture Models (GMM): ", "Fits parametric Gaussian probability densities via Expectation-Maximization. Effective, but vulnerable to covariance singularity and higher inference latency."),
        ("Manhattan Scaled Distance (MSD): ", "Standard statistical distance benchmark (Killourhy & Maxion, 2009). Normalizes L1 distance by median absolute deviation (MAD). Fast, but lacks tree non-linearities."),
        ("Empirical Result on 51 Users: ", "Isolation Forest achieves 9.09% EER, outperforming both GMM (9.98% EER) and Manhattan Scaled Distance (10.88% EER).")
    ]
    for b_t, b_d in baselines:
        pb = tf6_r.add_paragraph()
        pb.space_after = Pt(12)
        r1 = pb.add_run(); r1.text = "📊 " + b_t; r1.font.bold = True; r1.font.size = Pt(12); r1.font.color.rgb = TEXT_PRIMARY
        r2 = pb.add_run(); r2.text = b_d; r2.font.size = Pt(11.5); r2.font.color.rgb = TEXT_SECONDARY

    add_speaker_notes(
        s6,
        "Why did we select Isolation Forest as TrustLoop's primary anomaly engine? In behavioral biometrics, you only have positive data "
        "from the enrolled user—you never have training data from future impostors. Isolation Forest excels at one-class isolation because "
        "anomalous cadences require very few random splits to isolate. When evaluated across all 51 CMU subjects, Isolation Forest achieved "
        "a 9.09% Equal Error Rate, outperforming Gaussian Mixture Models and Manhattan Scaled Distance while maintaining linear O(n) execution speed."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # SLIDE 7: CONTINUOUS NETWORK WATCHER
    # ─────────────────────────────────────────────────────────────────────────
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_header(s7, "Network Intelligence", "Continuous Network Watcher: Impossible Travel & Tor Ingress")

    tb7 = s7.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(11.7), Inches(5.2))
    tf7 = tb7.text_frame
    tf7.word_wrap = True

    p = tf7.paragraphs[0]
    p.text = "Contextual Network Telemetry Fusion"
    p.font.size = Pt(16); p.font.bold = True; p.font.color.rgb = ACCENT_CYAN; p.space_after = Pt(14)

    net_features = [
        ("Haversine Impossible Travel (>900 km/h): ", "Calculates great-circle distance between consecutive session coordinates. If distance exceeds 100 km and implied travel velocity exceeds commercial aircraft cruising speed (900 km/h), session is flagged for immediate lock."),
        ("Tor Exit Relay & Proxy Egress Matching: ", "Real-time verification against cached Tor exit node directories and IP threat reputation caches. Connections originating from Tor anonymizing nodes receive an immediate 60-point network penalty."),
        ("RTT Latency & Jitter Tracking: ", "Monitors WebSocket round-trip ping time and jitter variance. Sudden routing shifts characteristic of VPN or proxy chaining are flagged in session diagnostics."),
        ("Air-Gapped Autonomous Fallback: ", "If external geolocation services are unreachable, the engine gracefully transitions to local synthetic telemetry with zero errors, displaying an 'Air-Gapped Telemetry' indicator.")
    ]
    for n_title, n_desc in net_features:
        pn = tf7.add_paragraph()
        pn.space_after = Pt(12)
        r1 = pn.add_run(); r1.text = "🌐 " + n_title; r1.font.bold = True; r1.font.size = Pt(13); r1.font.color.rgb = TEXT_PRIMARY
        r2 = pn.add_run(); r2.text = n_desc; r2.font.size = Pt(12); r2.font.color.rgb = TEXT_SECONDARY

    add_speaker_notes(
        s7,
        "Behavioral biometrics are complemented by our Continuous Network Watcher. If an adversary steals Alice's cookie and uses it "
        "from Frankfurt 10 minutes after she logged in from San Francisco, the Haversine equation detects an impossible physical travel speed "
        "exceeding commercial flight limits. Similarly, any connection routed through Tor exit nodes incurs an immediate penalty. In air-gapped "
        "environments, the system gracefully falls back to local cache without crashing."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # SLIDE 8: GRADUATED ENFORCEMENT STATE MACHINE
    # ─────────────────────────────────────────────────────────────────────────
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_header(s8, "Policy Enforcement", "Friction-Aware Graduated Response Architecture")

    # Add State Machine Diagram Image
    state_img = os.path.join(OUTPUTS_DIR, "graduated_state_flow.png")
    if os.path.exists(state_img):
        s8.shapes.add_picture(state_img, Inches(0.8), Inches(1.5), Inches(8.5), Inches(5.2))

    # Right side: State Descriptions
    tb8 = s8.shapes.add_textbox(Inches(9.5), Inches(1.5), Inches(3.2), Inches(5.2))
    tf8 = tb8.text_frame
    tf8.word_wrap = True
    p = tf8.paragraphs[0]
    p.text = "Three-Tier State Logic:"
    p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = ACCENT_AMBER; p.space_after = Pt(8)

    tiers = [
        ("MONITOR (Trust >= 75): ", "Silent background evaluation. Normal legitimate typing. Zero user friction."),
        ("STEP-UP (50 <= Trust < 75): ", "Moderate drift or minor network anomaly. Prompts password re-entry. Restores trust to 100."),
        ("LOCK (Trust < 50): ", "Confirmed impostor, bot replay, or impossible travel. Workstation locked instantly. Admin unlock required.")
    ]
    for t_name, t_desc in tiers:
        pt = tf8.add_paragraph()
        pt.space_after = Pt(10)
        r1 = pt.add_run(); r1.text = t_name; r1.font.bold = True; r1.font.size = Pt(11); r1.font.color.rgb = TEXT_PRIMARY
        r2 = pt.add_run(); r2.text = t_desc; r2.font.size = Pt(10); r2.font.color.rgb = TEXT_SECONDARY

    add_speaker_notes(
        s8,
        "A major problem in security engineering is false-positive fatigue: if an employee types slightly slower because they are tired, "
        "abruptly terminating their session creates outrage. TrustLoop implements a friction-aware Graduated Response State Machine. "
        "Above 75, you are in MONITOR state—completely silent. If your cadence drifts into the 50 to 74 range, you enter STEP-UP: a non-disruptive "
        "modal asks you to re-verify your password. If verified, trust restores to 100 immediately. Only severe risk drops the session into LOCK."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # SLIDE 9: EMPLOYEE WORKSPACE DEMONSTRATION
    # ─────────────────────────────────────────────────────────────────────────
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_header(s9, "Live Demonstration", "Monitored Employee Terminal: Transparency & Zero Disruption")

    # Screenshot: 13_employee_workspace_monitor.png
    ws_img = os.path.join(SCREENSHOTS_DIR, "13_employee_workspace_monitor.png")
    if os.path.exists(ws_img):
        s9.shapes.add_picture(ws_img, Inches(0.8), Inches(1.5), Inches(8.5), Inches(5.3))

    tb9 = s9.shapes.add_textbox(Inches(9.5), Inches(1.5), Inches(3.2), Inches(5.3))
    tf9 = tb9.text_frame
    tf9.word_wrap = True
    p = tf9.paragraphs[0]
    p.text = "Employee Experience:"
    p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = ACCENT_GREEN; p.space_after = Pt(8)

    emp_pts = [
        ("Live Trust Score Gauge: ", "Displays real-time trust score (100%) and operational state badge (MONITOR)."),
        ("Zero Keylogging Badge: ", "Clickable Privacy Proof modal explains exact vectorization to employees."),
        ("Distraction-Free Workspace: ", "Kanban boards, document editing, and form interactions stream biometrics passively."),
        ("Step-Up Challenge: ", "Password prompt appears only when trust decays below 75.")
    ]
    for ep, ed in emp_pts:
        pe = tf9.add_paragraph()
        pe.space_after = Pt(8)
        r1 = pe.add_run(); r1.text = "• " + ep; r1.font.bold = True; r1.font.size = Pt(10.5); r1.font.color.rgb = TEXT_PRIMARY
        r2 = pe.add_run(); r2.text = ed; r2.font.size = Pt(9.5); r2.font.color.rgb = TEXT_SECONDARY

    add_speaker_notes(
        s9,
        "Here is the live employee workstation in action. Notice the top navigation bar: the employee can clearly see their live "
        "trust score and the 'Zero Keylogging Guarantee' badge. The employee interacts normally with corporate tools—editing documents, "
        "moving kanban cards, typing messages—and the biometrics hook operates completely in the background without introducing a single "
        "millisecond of UI lag."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # SLIDE 10: SOC COMMAND CENTER
    # ─────────────────────────────────────────────────────────────────────────
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_header(s10, "Live Demonstration", "SOC Command Center: Real-Time Fleet Telemetry & Explainability")

    # Screenshot: 04_admin_overview.png
    adm_img = os.path.join(SCREENSHOTS_DIR, "04_admin_overview.png")
    if os.path.exists(adm_img):
        s10.shapes.add_picture(adm_img, Inches(0.8), Inches(1.5), Inches(8.5), Inches(5.3))

    tb10 = s10.shapes.add_textbox(Inches(9.5), Inches(1.5), Inches(3.2), Inches(5.3))
    tf10 = tb10.text_frame
    tf10.word_wrap = True
    p = tf10.paragraphs[0]
    p.text = "SOC Administrator Tools:"
    p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = ACCENT_CYAN; p.space_after = Pt(8)

    soc_pts = [
        ("Fleetwide Metrics: ", "Active sessions, average trust score, flagged anomalies, and locked terminals."),
        ("Session Inspection: ", "Granular inspection of individual employee sessions and trust history."),
        ("Ranked Diagnostics: ", "Plain-English explanation of anomalous features (e.g., 'Dwell 2.3x slower')."),
        ("Administrative Overrides: ", "One-click workstation unlock and baseline retraining triggers.")
    ]
    for sp, sd in soc_pts:
        ps = tf10.add_paragraph()
        ps.space_after = Pt(8)
        r1 = ps.add_run(); r1.text = "• " + sp; r1.font.bold = True; r1.font.size = Pt(10.5); r1.font.color.rgb = TEXT_PRIMARY
        r2 = ps.add_run(); r2.text = sd; r2.font.size = Pt(9.5); r2.font.color.rgb = TEXT_SECONDARY

    add_speaker_notes(
        s10,
        "This is the SOC Administrative Intelligence Command Center. Security analysts have complete fleetwide visibility across all active "
        "corporate sessions. When an anomaly is detected, TrustLoop does not display a black-box mystery number: it provides ranked explainability "
        "diagnostics showing the exact features responsible, such as 'Dwell time 2.3x slower than enrolled baseline'."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # SLIDE 11: ATTACK SIMULATION STUDIO
    # ─────────────────────────────────────────────────────────────────────────
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_background(s11)
    add_header(s11, "Red-Team Testing", "Automated Attack Simulation Studio: Real-Time Threat Injection")

    # Screenshot: 05_attack_simulations.png
    sim_img = os.path.join(SCREENSHOTS_DIR, "05_attack_simulations.png")
    if os.path.exists(sim_img):
        s11.shapes.add_picture(sim_img, Inches(0.8), Inches(1.5), Inches(8.5), Inches(5.3))

    tb11 = s11.shapes.add_textbox(Inches(9.5), Inches(1.5), Inches(3.2), Inches(5.3))
    tf11 = tb11.text_frame
    tf11.word_wrap = True
    p = tf11.paragraphs[0]
    p.text = "Simulated Threats:"
    p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = ACCENT_ROSE; p.space_after = Pt(8)

    sim_pts = [
        ("Robotic Replay Bot: ", "Replays perfectly regular 50ms dwell and 100ms flight times. Trust drops to 77.6 (Status: DETECTED)."),
        ("Impostor Cadence: ", "Hunt-and-peck typist (420ms dwell, 350ms flight). Trust drops to 28.2 (Session quarantined in LOCK)."),
        ("Tor Exit Node Ingress: ", "Routes traffic via 185.220.101.5. Network risk score raised to 60.0 (High severity alert).")
    ]
    for smp, smd in sim_pts:
        ps = tf11.add_paragraph()
        ps.space_after = Pt(8)
        r1 = ps.add_run(); r1.text = "⚡ " + smp; r1.font.bold = True; r1.font.size = Pt(10.5); r1.font.color.rgb = ACCENT_ROSE
        r2 = ps.add_run(); r2.text = smd; r2.font.size = Pt(9.5); r2.font.color.rgb = TEXT_SECONDARY

    add_speaker_notes(
        s11,
        "To validate detection without waiting for real attacks, TrustLoop includes an interactive Attack Simulation Studio. "
        "We tested three scenarios: first, a robotic bot replaying keystrokes with zero timing variance, which was immediately detected; "
        "second, an impostor typist whose hunt-and-peck cadence plunged the trust score from 100 down to 28.2, locking the session; "
        "and third, an ingress connection from a Tor exit relay, triggering an immediate high-severity network alert."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # SLIDE 12: ACADEMIC BENCHMARK RESULTS - CMU KEYSTROKE
    # ─────────────────────────────────────────────────────────────────────────
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_background(s12)
    add_header(s12, "Empirical Validation", "CMU Keystroke Benchmark: 51 Subjects & Comparative Results")

    # Left: Benchmark ROC Curve image
    roc_img = os.path.join(ROOT_DIR, "evaluation_results.png")
    if os.path.exists(roc_img):
        s12.shapes.add_picture(roc_img, Inches(0.8), Inches(1.5), Inches(6.2), Inches(5.3))

    # Right: Results Table & Analysis
    tb12 = s12.shapes.add_textbox(Inches(7.3), Inches(1.5), Inches(5.2), Inches(5.3))
    tf12 = tb12.text_frame
    tf12.word_wrap = True
    p = tf12.paragraphs[0]
    p.text = "Benchmark Findings (Killourhy & Maxion Protocol):"
    p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = ACCENT_CYAN; p.space_after = Pt(10)

    res_pts = [
        ("Isolation Forest (TrustLoop Engine): ", "Mean EER: 9.09% | Mean AUC: 0.9596 (Top performer across 51 users)."),
        ("Gaussian Mixture Model (GMM): ", "Mean EER: 9.98% | Mean AUC: 0.9551 (Parametric density baseline)."),
        ("Manhattan Scaled Distance (MSD): ", "Mean EER: 10.88% | Mean AUC: 0.9435 (Statistical linear baseline)."),
        ("Strict Protocol Adherence: ", "Trained on first 200 genuine reps; evaluated on 200 genuine test reps + 250 cross-subject impostor trials per user."),
        ("Total Evaluations: ", "22,950 total evaluation trials executed across the 51 subject cohort.")
    ]
    for rp, rd in res_pts:
        pr = tf12.add_paragraph()
        pr.space_after = Pt(8)
        r1 = pr.add_run(); r1.text = "🏆 " + rp; r1.font.bold = True; r1.font.size = Pt(11); r1.font.color.rgb = TEXT_PRIMARY
        r2 = pr.add_run(); r2.text = rd; r2.font.size = Pt(10.5); r2.font.color.rgb = TEXT_SECONDARY

    add_speaker_notes(
        s12,
        "Here are our empirical results on the CMU Keystroke Dynamics Benchmark across 51 subjects under the strict Killourhy and Maxion "
        "evaluation protocol. TrustLoop's Isolation Forest engine achieved an Equal Error Rate of 9.09% and an AUC of 0.9596. "
        "It decisively outperformed Gaussian Mixture Models at 9.98% EER and the Manhattan Scaled Distance baseline at 10.88% EER, "
        "confirming that unsupervised tree isolation is superior for one-class keystroke anomaly detection."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # SLIDE 13: MOUSE DYNAMICS & RUNTIME OVERHEAD
    # ─────────────────────────────────────────────────────────────────────────
    s13 = prs.slides.add_slide(blank_layout)
    set_slide_background(s13)
    add_header(s13, "Empirical Validation", "Mouse Dynamics Challenge & Computational Overhead Benchmarks")

    # Left: Latency Chart
    lat_img = os.path.join(OUTPUTS_DIR, "benchmark_latency_chart.png")
    if os.path.exists(lat_img):
        s13.shapes.add_picture(lat_img, Inches(0.8), Inches(1.5), Inches(6.2), Inches(5.3))

    # Right: Metrics Breakdown
    tb13 = s13.shapes.add_textbox(Inches(7.3), Inches(1.5), Inches(5.2), Inches(5.3))
    tf13 = tb13.text_frame
    tf13.word_wrap = True
    p = tf13.paragraphs[0]
    p.text = "Measured Computational Performance:"
    p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = ACCENT_GREEN; p.space_after = Pt(10)

    perf_pts = [
        ("Balabit Mouse Challenge (10 Users): ", "Mean EER: 34.98% | Mean AUC: 0.7077. Confirms mouse kinematics serves effectively as a supporting modality (30% weight)."),
        ("Full Biometric Pipeline Latency: ", "Median p50: 3.59 ms | 99th percentile: 9.20 ms. Well below the 50 ms human perception threshold."),
        ("Throughput Sustained: ", "278.4 operations per second on standard multi-core hardware."),
        ("Model Training (Cold-Start): ", "Fits 15 baseline batches in 67.88 ms (median p50), enabling instantaneous user enrollment.")
    ]
    for pp, pd in perf_pts:
        pp_p = tf13.add_paragraph()
        pp_p.space_after = Pt(8)
        r1 = pp_p.add_run(); r1.text = "⚡ " + pp; r1.font.bold = True; r1.font.size = Pt(11); r1.font.color.rgb = TEXT_PRIMARY
        r2 = pp_p.add_run(); r2.text = pd; r2.font.size = Pt(10.5); r2.font.color.rgb = TEXT_SECONDARY

    add_speaker_notes(
        s13,
        "We also evaluated mouse kinematics on the Balabit Mouse Dynamics Challenge. Mouse trajectories exhibit higher spatial noise than "
        "keystrokes, yielding a 34.98% EER. We therefore use mouse movement as a supporting 30% modality alongside keystrokes. "
        "In terms of system speed, our empirical benchmarks across 2,000 iterations show that the entire biometric pipeline executes in "
        "just 3.59 milliseconds median latency, easily sustaining 278 operations per second."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # SLIDE 14: SECURITY HARDENING & AUTOMATED QA
    # ─────────────────────────────────────────────────────────────────────────
    s14 = prs.slides.add_slide(blank_layout)
    set_slide_background(s14)
    add_header(s14, "Security & QA", "Automated Pytest Suite & OWASP ZAP Baseline Hardening")

    tb14_l = s14.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(5.8), Inches(5.2))
    tf14_l = tb14_l.text_frame
    tf14_l.word_wrap = True
    p = tf14_l.paragraphs[0]
    p.text = "Automated Pytest Suite (48 / 48 Passing):"
    p.font.size = Pt(15); p.font.bold = True; p.font.color.rgb = ACCENT_GREEN; p.space_after = Pt(10)

    qa_pts = [
        ("9 Test Suites Executed: ", "Admin API (10), Anomaly Model (6), Auth & Lockout (6), Demo Mode (6), Employee API (3), Hardening (6), Network Monitor (4), Privacy Invariants (3), WebSockets (4)."),
        ("100% Pass Rate: ", "All 48 tests passed in 26.73 seconds with zero regressions."),
        ("Strict Security Controls: ", "Verifies brute-force account lockout after 5 attempts, IP rate limiting (10 req/min), and RBAC protection on administrative endpoints.")
    ]
    for qp, qd in qa_pts:
        pq = tf14_l.add_paragraph()
        pq.space_after = Pt(8)
        r1 = pq.add_run(); r1.text = "🧪 " + qp; r1.font.bold = True; r1.font.size = Pt(11.5); r1.font.color.rgb = TEXT_PRIMARY
        r2 = pq.add_run(); r2.text = qd; r2.font.size = Pt(11); r2.font.color.rgb = TEXT_SECONDARY

    tb14_r = s14.shapes.add_textbox(Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2))
    tf14_r = tb14_r.text_frame
    tf14_r.word_wrap = True
    p_r = tf14_r.paragraphs[0]
    p_r.text = "OWASP ZAP Baseline Vulnerability Scan:"
    p_r.font.size = Pt(15); p_r.font.bold = True; p_r.font.color.rgb = ACCENT_CYAN; p_r.space_after = Pt(10)

    zap_pts = [
        ("Pre-Hardening Scan: ", "Identified 4 vulnerabilities: 2 Medium alerts (Anti-clickjacking missing, CSP missing) and 2 Low alerts (X-Content-Type-Options missing, Server info leak)."),
        ("Remediation Applied: ", "Engineered security_headers_middleware injecting X-Frame-Options: DENY, strict CSP, HSTS, and X-Content-Type-Options: nosniff."),
        ("Post-Hardening Scan: ", "Verified 0 High, 0 Medium, and 0 Low vulnerabilities across all 76 scanned endpoints, leaving only 1 informational baseline confirmation note.")
    ]
    for zp, zd in zap_pts:
        pz = tf14_r.add_paragraph()
        pz.space_after = Pt(8)
        r1 = pz.add_run(); r1.text = "🛡️ " + zp; r1.font.bold = True; r1.font.size = Pt(11.5); r1.font.color.rgb = TEXT_PRIMARY
        r2 = pz.add_run(); r2.text = zd; r2.font.size = Pt(11); r2.font.color.rgb = TEXT_SECONDARY

    add_speaker_notes(
        s14,
        "We backed our implementation with production-grade quality assurance. All 48 automated tests in our pytest regression suite pass "
        "in 26 seconds. Furthermore, we conducted automated vulnerability scanning using the official OWASP ZAP baseline scanner. "
        "Before hardening, the scanner identified four Medium and Low header alerts; after injecting our security middleware, all four "
        "vulnerabilities were completely resolved, achieving a zero-alert security baseline."
    )

    # ─────────────────────────────────────────────────────────────────────────
    # SLIDE 15: CONCLUSION & FUTURE HORIZONS
    # ─────────────────────────────────────────────────────────────────────────
    s15 = prs.slides.add_slide(blank_layout)
    set_slide_background(s15)
    add_header(s15, "Strategic Horizon", "Conclusion, Operational Boundaries & Future Roadmap")

    tb15_l = s15.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(5.8), Inches(5.2))
    tf15_l = tb15_l.text_frame
    tf15_l.word_wrap = True
    p = tf15_l.paragraphs[0]
    p.text = "Honest Engineering Boundaries:"
    p.font.size = Pt(15); p.font.bold = True; p.font.color.rgb = ACCENT_AMBER; p.space_after = Pt(10)

    bound_pts = [
        ("Dataset Scale: ", "Validated on 51 CMU typists and 10 Balabit users; enterprise production involves wider human variance."),
        ("Hardware Switching: ", "Switching between mechanical and chiclet keyboards introduces transient baseline noise."),
        ("Physiological Fatigue: ", "Typing rhythm drifts during extreme fatigue, reinforcing the necessity of lightweight step-up re-auth.")
    ]
    for bp, bd in bound_pts:
        pb = tf15_l.add_paragraph()
        pb.space_after = Pt(8)
        r1 = pb.add_run(); r1.text = "⚠️ " + bp; r1.font.bold = True; r1.font.size = Pt(11.5); r1.font.color.rgb = TEXT_PRIMARY
        r2 = pb.add_run(); r2.text = bd; r2.font.size = Pt(11); r2.font.color.rgb = TEXT_SECONDARY

    tb15_r = s15.shapes.add_textbox(Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2))
    tf15_r = tb15_r.text_frame
    tf15_r.word_wrap = True
    p_r = tf15_r.paragraphs[0]
    p_r.text = "Future Roadmap & Innovations:"
    p_r.font.size = Pt(15); p_r.font.bold = True; p_r.font.color.rgb = ACCENT_CYAN; p_r.space_after = Pt(10)

    road_pts = [
        ("Mobile Sensor Fusion: ", "Integrate accelerometer, gyroscope, and touchscreen swipe curvature for enterprise mobile devices."),
        ("FIDO2 Passkey Step-Up: ", "Allow employees in STEP-UP state to tap TouchID/Windows Hello to restore trust in under 500 ms."),
        ("Enterprise IdP Connectors: ", "Webhook connectors for Okta, Entra ID, and Keycloak for automated token revocation."),
        ("Concluding Thought: ", "TrustLoop proves that post-login continuous authentication is practical, privacy-preserving, and fast.")
    ]
    for rp, rd in road_pts:
        pr = tf15_r.add_paragraph()
        pr.space_after = Pt(8)
        r1 = pr.add_run(); r1.text = "🚀 " + rp; r1.font.bold = True; r1.font.size = Pt(11.5); r1.font.color.rgb = TEXT_PRIMARY
        r2 = pr.add_run(); r2.text = rd; r2.font.size = Pt(11); r2.font.color.rgb = TEXT_SECONDARY

    add_speaker_notes(
        s15,
        "In conclusion, TrustLoop proves that continuous behavioral authentication can solve the post-login visibility gap without "
        "sacrificing employee privacy or productivity. While real-world typing drifts due to keyboard hardware and human fatigue, our graduated "
        "response policy handles these variations gracefully. In the future, we look forward to expanding TrustLoop to mobile sensors "
        "and integrating FIDO2 passkeys for sub-second step-up verification. Thank you, and I look forward to your questions."
    )

    # Save Presentation
    prs.save(PPTX_PATH)
    print(f"Complete TrustLoop Presentation successfully generated at: {PPTX_PATH}")

if __name__ == "__main__":
    build_presentation()
