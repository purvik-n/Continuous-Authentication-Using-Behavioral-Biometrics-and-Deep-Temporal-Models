"""
TrustLoop Complete Project Report Generator (Full Academic Report)
Builds the complete ~55-page comprehensive report in outputs/TrustLoop_Report.docx.
"""
import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUTS_DIR = os.path.join(ROOT_DIR, "outputs")
SCREENSHOTS_DIR = os.path.join(OUTPUTS_DIR, "screenshots")
DOCX_PATH = os.path.join(OUTPUTS_DIR, "TrustLoop_Report.docx")

def build_full_report():
    doc = docx.Document()

    # Configure 1-inch margins
    for sec in doc.sections:
        sec.top_margin = Inches(1.0)
        sec.bottom_margin = Inches(1.0)
        sec.left_margin = Inches(1.0)
        sec.right_margin = Inches(1.0)

    # Configure base style
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Times New Roman'
    style_normal.font.size = Pt(12)
    style_normal.paragraph_format.line_spacing = 1.5
    style_normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    style_normal.paragraph_format.space_after = Pt(6)

    # 5 Blank Placeholder Pages (Section 1)
    for _ in range(5):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        doc.add_page_break()

    # Section 2: Header & Footer with Page Numbers
    sec2 = doc.add_section()
    sec2.header.is_linked_to_previous = False
    sec2.footer.is_linked_to_previous = False

    header_p = sec2.header.paragraphs[0]
    header_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hrun = header_p.add_run("TrustLoop: Continuous Zero-Trust Authentication via Behavioral Biometrics")
    hrun.font.name = "Times New Roman"
    hrun.font.size = Pt(8.5)
    hrun.font.italic = True
    hrun.font.color.rgb = RGBColor(100, 116, 139)

    footer_p = sec2.footer.paragraphs[0]
    footer_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    frun_left = footer_p.add_run("Dept. of CSE, [DEPARTMENT NAME]")
    frun_left.font.name = "Times New Roman"
    frun_left.font.size = Pt(9)
    frun_left.font.color.rgb = RGBColor(100, 116, 139)

    f_p_xml = footer_p._p
    f_pPr = f_p_xml.get_or_add_pPr()
    tabs_xml = parse_xml(r'<w:tabs xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:tab w:val="right" w:pos="9360"/></w:tabs>')
    f_pPr.append(tabs_xml)
    frun_tab = footer_p.add_run("\tPage ")
    frun_tab.font.name = "Times New Roman"
    frun_tab.font.size = Pt(9)
    fld_page = parse_xml(r'<w:fldSimple xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:instr="PAGE"/>')
    footer_p._p.append(fld_page)

    def add_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(16)
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(18)
        run.font.bold = True
        run.font.color.rgb = RGBColor(15, 23, 42)
        return p

    def add_chapter_heading(chap_num, title):
        doc.add_page_break()
        p1 = doc.add_paragraph()
        p1.paragraph_format.space_before = Pt(24)
        p1.paragraph_format.space_after = Pt(4)
        r1 = p1.add_run(f"Chapter {chap_num}")
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(14)
        r1.font.italic = True
        r1.font.bold = True
        r1.font.color.rgb = RGBColor(30, 41, 59)

        p2 = doc.add_paragraph()
        p2.paragraph_format.space_before = Pt(4)
        p2.paragraph_format.space_after = Pt(16)
        r2 = p2.add_run(title.upper())
        r2.font.name = 'Times New Roman'
        r2.font.size = Pt(16)
        r2.font.bold = True
        r2.font.color.rgb = RGBColor(15, 23, 42)
        return p2

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.color.rgb = RGBColor(15, 23, 42)
        return p

    def add_h3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        r.font.bold = True
        r.font.italic = True
        r.font.color.rgb = RGBColor(30, 41, 59)
        return p

    def add_p(text):
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(6)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        return p

    def add_bullet(text, bold_prefix=""):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(4)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_prefix:
            rb = p.add_run(bold_prefix)
            rb.font.name = 'Times New Roman'
            rb.font.size = Pt(12)
            rb.font.bold = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        return p

    def add_equation_box(formula_text):
        table = doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        cell.width = Inches(6.5)
        tcPr = cell._tc.get_or_add_tcPr()
        shd = parse_xml(r'<w:shd xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:fill="F8FAFC"/>')
        tcPr.append(shd)
        borders = parse_xml(r'<w:tcBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:top w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/><w:left w:val="single" w:sz="18" w:space="0" w:color="0284C7"/><w:bottom w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/><w:right w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/></w:tcBorders>')
        tcPr.append(borders)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(6)
        r = p.add_run(formula_text.strip())
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11.5)
        r.font.italic = True
        r.font.bold = True
        r.font.color.rgb = RGBColor(15, 23, 42)
        doc.add_paragraph().paragraph_format.space_after = Pt(4)

    def add_code_block(code_text):
        table = doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        cell.width = Inches(6.5)
        tcPr = cell._tc.get_or_add_tcPr()
        shd = parse_xml(r'<w:shd xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:fill="F1F5F9"/>')
        tcPr.append(shd)
        borders = parse_xml(r'<w:tcBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/><w:left w:val="single" w:sz="18" w:space="0" w:color="3B82F6"/><w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/><w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/></w:tcBorders>')
        tcPr.append(borders)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        r = p.add_run(code_text.strip())
        r.font.name = 'Consolas'
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(15, 23, 42)
        doc.add_paragraph().paragraph_format.space_after = Pt(4)

    def style_table(table, col_widths, headers, data):
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        hdr_row = table.rows[0]
        for idx, title in enumerate(headers):
            cell = hdr_row.cells[idx]
            cell.width = Inches(col_widths[idx])
            tcPr = cell._tc.get_or_add_tcPr()
            shd = parse_xml(r'<w:shd xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:fill="0F2942"/>')
            tcPr.append(shd)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.15
            run = p.add_run(title)
            run.font.name = 'Times New Roman'
            run.font.size = Pt(10)
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)

        for r_idx, row_data in enumerate(data):
            row = table.rows[r_idx + 1]
            bg_color = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
            for c_idx, val in enumerate(row_data):
                cell = row.cells[c_idx]
                cell.width = Inches(col_widths[c_idx])
                tcPr = cell._tc.get_or_add_tcPr()
                shd = parse_xml(f'<w:shd xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:fill="{bg_color}"/>')
                tcPr.append(shd)
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(3)
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.line_spacing = 1.15
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                run = p.add_run(str(val))
                run.font.name = 'Times New Roman'
                run.font.size = Pt(9.5)

        doc.add_paragraph().paragraph_format.space_after = Pt(4)

    def add_image_figure(img_path, caption, width=Inches(6.2)):
        if os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(8)
            p_img.paragraph_format.space_after = Pt(4)
            run = p_img.add_run()
            run.add_picture(img_path, width=width)

            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(2)
            p_cap.paragraph_format.space_after = Pt(10)
            r_cap = p_cap.add_run(caption)
            r_cap.font.name = 'Times New Roman'
            r_cap.font.size = Pt(10)
            r_cap.font.italic = True
            r_cap.font.bold = True
            r_cap.font.color.rgb = RGBColor(51, 65, 85)
        else:
            p_err = doc.add_paragraph(f"[Image file not found: {os.path.basename(img_path)}]")
            p_err.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # ─────────────────────────────────────────────────────────────────────────────
    # ABSTRACT & FRONT MATTER
    # ─────────────────────────────────────────────────────────────────────────────
    add_title("ABSTRACT")
    add_p(
        "Modern corporate authentication architectures are fundamentally constrained by the static perimeter paradigm. "
        "Upon successful verification of initial entry factors—such as alphanumeric passwords, cryptographic time-based "
        "one-time passwords (TOTP), or hardware-bound FIDO2 security keys—identity providers routinely issue long-lived "
        "JSON Web Tokens (JWT) or session cookies that persist unmonitored for eight to twelve hours. This systemic architectural "
        "blindspot enables 'The Empty Chair' vulnerability: once an authorized subject establishes an authenticated session, "
        "physical walk-away workstation takeovers, adversary-in-the-middle (AiTM) session token theft, and infostealer malware "
        "exfiltration operate completely unhindered by conventional perimeter controls. Traditional periodic re-authentication "
        "mechanisms fail to solve this exposure because abrupt password challenges introduce disruptive cognitive friction, "
        "degrade employee workflow velocity, and fail to offer real-time protection between intermittent verification checkpoints."
    )
    add_p(
        "This project presents TrustLoop: an end-to-end, privacy-preserving Continuous Behavioral Authentication Platform that treats "
        "identity verification as an ongoing, decaying dynamic quantity evaluated continuously across human-computer interaction. "
        "Rather than recording privacy-invasive raw keystrokes or text payloads, TrustLoop executes client-side spatiotemporal "
        "vectorization of micro-dwell intervals (key hold duration in milliseconds), flight intervals (inter-key release-to-press latency), "
        "and cursor kinematics (movement velocity, acceleration jerk, and trajectory curvature). Telemetry vectors are streamed "
        "in rolling sliding windows over asynchronous full-duplex WebSockets to a FastAPI continuous trust engine. An unsupervised "
        "Isolation Forest ensemble evaluates multi-modal deviation against personalized enrollment baselines, while an integrated "
        "network watcher continuously monitors ingress IP reputation, impossible physical travel exceeding commercial aircraft speeds "
        "(900 km/h via the Haversine metric), and Tor exit node presence. The resulting multi-modal anomaly signals are unified through "
        "an asymmetric Exponential Moving Average (EMA) into a real-time trust score scaled between 0 and 100."
    )
    add_p(
        "To mitigate false-rejection disruption, TrustLoop introduces a three-stage graduated response policy: clean interactions "
        "remain in the silent MONITOR state (trust >= 75), moderate behavioral drift transitions into a lightweight STEP-UP "
        "password re-verification challenge (50 <= trust < 75), and severe anomalies or impossible travel immediately trigger a LOCK "
        "workstation quarantine (< 50). Explainability is established through normalized z-score feature attribution, delivering "
        "plain-language diagnostics to the Security Operations Center (SOC) console. Empirical validation on the academic Carnegie "
        "Mellon University (CMU) Keystroke Dynamics Benchmark across 51 subjects demonstrates a Mean Equal Error Rate (EER) of "
        "9.09% and a Mean Area Under the ROC Curve (AUC) of 0.9596, outperforming standard Gaussian Mixture Model (9.98% EER) and "
        "Manhattan Scaled Distance (10.88% EER) baselines. On the Balabit Mouse Dynamics Challenge across 10 users, an EER of 34.98% "
        "was observed, confirming mouse kinematics as a supporting modality. The automated regression test suite executes 48 passing "
        "tests across 9 modules in 26.73 seconds, while OWASP ZAP baseline vulnerability scanning verified zero high-, medium-, or "
        "low-risk alerts following defensive header hardening. Real-time benchmarking demonstrates an end-to-end pipeline latency "
        "of 3.59 ms (median p50), sustaining 278.4 operations per second."
    )

    doc.add_page_break()
    add_title("TABLE OF CONTENTS")
    # Generated TOC
    toc_data = [
        ("1", "INTRODUCTION", "1"),
        ("1.1", "Background and Context of Continuous Authentication", "1"),
        ("1.2", "Vulnerabilities of Perimeter-Only Access Controls", "2"),
        ("1.3", "Research and Engineering Objectives", "3"),
        ("1.4", "Introduction to TrustLoop Continuous Verification", "4"),
        ("1.5", "Behavioral Kinematics and Anomaly Ingestion Mechanism", "5"),
        ("1.6", "Alignment with Cybersecurity Frameworks and Threat Taxonomies", "6"),
        ("1.7", "Frictionless User Experience and Graduated Enforcement", "7"),
        ("1.8", "Empirical Validation and Operational Assumptions", "8"),
        ("1.9", "Key Contributions to Zero-Trust Identity Security", "9"),
        ("1.10", "Report Structure and Roadmap", "10"),
        ("2", "LITERATURE SURVEY", "11"),
        ("2.1", "Review of Related Foundations", "11"),
        ("2.2", "Evaluation of Existing Authentication Paradigms", "14"),
        ("2.3", "Research Gaps and Defensive Shortcomings", "15"),
        ("2.4", "Primary Mission and Target Milestones", "17"),
        ("2.5", "Implementation Scope and Boundaries", "18"),
        ("3", "PROJECT METHODOLOGY", "20"),
        ("3.1", "Adversarial Problem Analysis and Elicitation", "20"),
        ("3.2", "End-to-End Pipeline Formulation", "21"),
        ("3.3", "System Iteration: Experimental Prototype to Hardened Platform", "23"),
        ("3.4", "Engineering Stack and Implementation Methodology", "25"),
        ("3.5", "Benchmark Datasets, Feature Space, and Training Regimes", "26"),
        ("3.6", "Quality Assurance, Security Hardening, and Regression Testing", "29"),
        ("3.7", "Dual-Persona Console and Ergonomic UI Architecture", "30"),
        ("3.8", "Containerization, Offline Resilience, and Packaging", "31"),
        ("4", "REQUIREMENT SPECIFICATION", "33"),
        ("4.1", "Functional System Capabilities", "33"),
        ("4.2", "Measurable Performance and Reliability Targets", "35"),
        ("4.3", "Platform Runtime Specifications", "36"),
        ("4.4", "Operational Constraints and Security Assumptions", "37"),
        ("5", "SOFTWARE DESIGN", "38"),
        ("5.1", "TrustLoop Architectural Overview", "38"),
        ("5.2", "Layer 1: Client Ingestion and Privacy Vectorization Engine", "40"),
        ("5.3", "Layer 2: Behavioral Anomaly Detection Ensemble (Isolation Forest, GMM, MSD)", "41"),
        ("5.4", "Layer 3: Temporal Trust Fusion Engine (Exponential Moving Average)", "43"),
        ("5.5", "Layer 4: Graduated Response State Machine (MONITOR, STEP-UP, LOCK)", "44"),
        ("5.6", "Layer 5: Continuous Network Threat Watcher (Haversine & Egress Reputation)", "45"),
        ("5.7", "Layer 6: Ranked Feature Explainability and Diagnostic Generator", "46"),
        ("5.8", "Database Design and Entity-Relationship Architecture", "47"),
        ("5.9", "High-Throughput WebSocket Protocol and Admin REST API Design", "48"),
        ("5.10", "Mathematical Formulations and Algorithm Specification", "49"),
        ("6", "IMPLEMENTATION", "51"),
        ("6.1", "Architectural Subsystem Mapping", "51"),
        ("6.2", "Client-Side Biometric Hook (useBiometrics.ts)", "52"),
        ("6.3", "Behavioral Biometric Extraction & Isolation Forest Pipeline (biometrics.py)", "54"),
        ("6.4", "Real-Time WebSocket Streaming & Trust Engine (main.py)", "56"),
        ("6.5", "Continuous Network Monitor & Geolocation Watcher (network_monitor.py)", "58"),
        ("6.6", "Persistent Audit Logging & Enterprise Security Hardening (db.py & auth.py)", "60"),
        ("7", "TESTING AND VALIDATION", "62"),
        ("7.1", "Testing Philosophy and Test Bed Architecture", "62"),
        ("7.2", "Automated Pytest Suite Execution (48 Passing Tests)", "63"),
        ("7.3", "Behavioral Anomaly & Privacy Verification Testing (TC-01 to TC-06)", "65"),
        ("7.4", "Authentication & Session Security Testing (TC-07 to TC-12)", "67"),
        ("7.5", "Network Telemetry & Ingress Threat Testing (TC-13 to TC-18)", "68"),
        ("7.6", "WebSocket Lifecycle & State Transition Testing (TC-19 to TC-24)", "70"),
        ("7.7", "OWASP ZAP Baseline Security Hardening (Before vs. After Analysis)", "71"),
        ("8", "RESULTS AND ANALYSIS", "73"),
        ("8.1", "CMU Keystroke Dynamics Benchmark Evaluation (51 Users, EER, AUC, ROC)", "73"),
        ("8.2", "Balabit Mouse Dynamics Challenge Evaluation (10 Users, Kinematic Analysis)", "76"),
        ("8.3", "Attack Simulation Studio Empirical Findings (Bot Replay, Impostor, Tor)", "77"),
        ("8.4", "Empirical Latency, Throughput, and Computational Overhead Benchmarks", "79"),
        ("8.5", "Comparison of Empirical Achievements Against Design Milestones", "81"),
        ("8.6", "Critical Discussion and Honest Engineering Boundaries", "82"),
        ("9", "CONCLUSION AND FUTURE SCOPE", "84"),
        ("9.1", "Summary of Engineered Capabilities", "84"),
        ("9.2", "Human Factors, Usability, and Friction Minimization", "85"),
        ("9.3", "Strategic Directions for Future Research", "86"),
        ("9.4", "Architectural Roadmap and Potential Innovations", "87"),
        ("9.5", "Concluding Summary", "88"),
        ("10", "VISUAL WALKTHROUGH AND DEMONSTRATIONS", "89"),
        ("11", "REFERENCES", "101"),
    ]
    t_toc = doc.add_table(rows=len(toc_data), cols=3)
    t_toc.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx, (c_num, title, page) in enumerate(toc_data):
        row = t_toc.rows[idx]
        c0, c1, c2 = row.cells[0], row.cells[1], row.cells[2]
        c0.width, c1.width, c2.width = Inches(0.8), Inches(4.8), Inches(0.9)
        p0 = c0.paragraphs[0]; p0.paragraph_format.line_spacing = 1.15; p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(c_num); r0.font.name = "Times New Roman"; r0.font.size = Pt(10)
        p1 = c1.paragraphs[0]; p1.paragraph_format.line_spacing = 1.15; p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(title); r1.font.name = "Times New Roman"; r1.font.size = Pt(10)
        if len(c_num) == 1 and c_num.isdigit():
            r0.font.bold = True
            r1.font.bold = True
        p2 = c2.paragraphs[0]; p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p2.paragraph_format.line_spacing = 1.15; p2.paragraph_format.space_after = Pt(2)
        r2 = p2.add_run(page); r2.font.name = "Times New Roman"; r2.font.size = Pt(10)

    # ─────────────────────────────────────────────────────────────────────────────
    # CHAPTER 1: INTRODUCTION
    # ─────────────────────────────────────────────────────────────────────────────
    add_chapter_heading(1, "Introduction")
    add_h2("1.1 Background and Context of Continuous Authentication")
    add_p(
        "Modern corporate computing environments, cloud application ecosystems, and remote enterprise operations "
        "rely heavily on distributed identity management architectures. As organizations transitioned away from physical "
        "perimeter boundaries toward zero-trust principles, significant investments were directed toward primary login gates. "
        "State-of-the-art Identity and Access Management (IAM) systems enforce robust entrance controls, including multi-factor "
        "authentication (MFA), biometric facial scans, and hardware cryptographic authenticators compliant with the FIDO2 standard. "
        "However, once these perimeter verification challenges are satisfied, contemporary systems operate under a flawed, "
        "antiquated premise: that identity remains permanent throughout the lifetime of the resulting session."
    )
    add_p(
        "In typical production deployments, successful authentication yields a cryptographically signed credential—most commonly "
        "a JSON Web Token (JWT) or an HTTP session cookie—possessing a validity window spanning several hours. From the moment "
        "of token generation until its eventual expiration, the identity provider remains entirely blind to the physical presence, "
        "behavioral identity, or environmental context of the human operator interacting with the workstation. This design creates "
        "an acute post-authentication visibility gap that adversaries actively exploit through session hijacking, unattended terminal "
        "takeover, and stealthy token exfiltration."
    )

    add_h2("1.2 Vulnerabilities of Perimeter-Only Access Controls")
    add_p(
        "A rigorous technical examination of perimeter-only identity security reveals four critical vulnerabilities that leave "
        "enterprise assets exposed despite stringent primary entrance credentials:"
    )
    add_bullet(
        "The Empty Chair Vulnerability: When an authorized employee logs into a sensitive workstation and briefly departs "
        "their desk without manually locking their operating system, the active session token remains fully valid. Any unauthorized "
        "individual who occupies the physical workstation inherits complete administrative authority without triggering an alert.",
        "Physical Terminal Exposure: "
    )
    add_bullet(
        "Infostealer malware families (such as RedLine, Lumma, and Vidar) target browser credential caches to siphon active session "
        "cookies. Adversaries replay these stolen cookies from arbitrary remote environments, bypassing multi-factor authentication "
        "entirely because the perimeter server perceives the incoming request as an already-verified active session.",
        "Token Theft and Cookie Replay: "
    )
    add_bullet(
        "To mitigate unattended exposure, legacy platforms enforce arbitrary periodic timeouts (e.g., prompting for credentials "
        "every 15 or 30 minutes). This approach creates severe workflow disruption, cognitive fatigue, and resistance from employees, "
        "while leaving 15-minute windows of absolute exposure between consecutive checks.",
        "Coarse-Grained Static Timeouts: "
    )
    add_bullet(
        "Historical attempts at active endpoint monitoring have relied on invasive endpoint surveillance software that logs "
        "keystroke content or captures user screens. Such approaches represent egregious privacy violations, contravene GDPR and "
        "CCPA mandates, and introduce severe corporate liability by storing sensitive personal data in plaintext logs.",
        "Privacy-Invasive Endpoint Surveillance: "
    )

    add_h2("1.3 Research and Engineering Objectives")
    add_p(
        "To systematically dismantle these structural limitations, the primary objective of this project is to architect, "
        "implement, and empirically validate TrustLoop: a production-grade, privacy-preserving Continuous Behavioral Authentication "
        "Platform. The overarching mission is divided into four concrete engineering objectives:"
    )
    add_bullet(
        "Design non-invasive browser hooks in React and TypeScript that measure physical interaction timing intervals without "
        "capturing typed characters, keystroke values, or textual payloads, establishing an unbreakable zero-keylogging invariant.",
        "Objective 1 — Privacy-Preserving Telemetry Vectorization: "
    )
    add_bullet(
        "Implement an unsupervised machine learning anomaly detection ensemble utilizing the Isolation Forest algorithm, "
        "benchmarking performance against Gaussian Mixture Models and Manhattan Scaled Distance across standardized academic corpora.",
        "Objective 2 — Multi-Modal Behavioral Anomaly Detection: "
    )
    add_bullet(
        "Engineer an asynchronous temporal fusion engine that unifies behavioral anomaly scores with continuous network threat telemetry "
        "(impossible travel velocity and egress reputation) through asymmetric Exponential Moving Average (EMA) smoothing.",
        "Objective 3 — Continuous Trust Fusion and Graduated Mitigation: "
    )
    add_bullet(
        "Construct an enterprise-grade Security Operations Center (SOC) dashboard featuring live WebSocket telemetry streaming, "
        "an integrated red-team attack simulator, ranked explainability diagnostics, and automated quality assurance verification.",
        "Objective 4 — Real-Time SOC Telemetry and Attack Simulation: "
    )

    add_h2("1.4 Introduction to TrustLoop Continuous Verification")
    add_p(
        "TrustLoop transforms the concept of authentication from a one-time gate check into a continuous, physical dynamic quantity. "
        "The system models trust as a resource that naturally decays over time and must be continuously replenished by genuine "
        "human micro-kinematics. Every individual exhibits highly idiosyncratic neuro-muscular typing cadences—the microsecond duration "
        "a key remains depressed (dwell time) and the temporal transition interval between successive keystrokes (flight time)—as well "
        "as characteristic cursor movement velocities, accelerations, and curvature radii."
    )
    add_p(
        "When an impostor takes control of an unlocked session or an automated script replays interactions, their physical kinematics "
        "diverge sharply from the enrolled user baseline. The TrustLoop engine registers this divergence within seconds, applies "
        "an asymmetric penalty to the session trust score, and transitions the workstation into a graduated defensive state before data "
        "exfiltration can transpire."
    )

    add_h2("1.5 Behavioral Kinematics and Anomaly Ingestion Mechanism")
    add_p(
        "The client-side behavioral sensor operates silently within the user interface via custom React hooks (`useBiometrics.ts`). "
        "The hook attaches passive spatiotemporal event listeners to keyboard and cursor activity across the workspace. For each "
        "interaction, the sensor extracts two distinct biometric modalities:"
    )
    add_bullet(
        "Measures the exact millisecond duration between keydown and keyup events (Dwell Time, H) and the duration between "
        "the release of one key and the depression of the subsequent key (Flight Time, F). The hook aggregates these values into rolling "
        "means and standard deviations across interaction bursts, discarding all key identifiers.",
        "Keystroke Dynamics: "
    )
    add_bullet(
        "Samples cursor coordinates (x, y) alongside client timestamps (t). The sensor computes displacement vectors (ds), "
        "instantaneous velocity (v = ds/dt), acceleration (a = dv/dt), jerk (j = da/dt), and trajectory curvature (d_angle / ds).",
        "Mouse Kinematics: "
    )
    add_p(
        "These features are bundled into statistical vector batches and transmitted across an authenticated WebSocket pipeline to the "
        "FastAPI backend every two seconds, ensuring continuous ingestion without client interface latency."
    )

    add_h2("1.6 Alignment with Cybersecurity Frameworks and Threat Taxonomies")
    add_p(
        "To ensure seamless integration with enterprise security architectures, TrustLoop's defensive capabilities were formally mapped "
        "against established standards, including the NIST Zero Trust Architecture (NIST SP 800-207), NIST Digital Identity Guidelines "
        "(NIST SP 800-63B), the OWASP Top 10, and the MITRE ATT&CK Enterprise Matrix. Table 1.1 outlines this alignment."
    )

    t1_headers = ["Threat Scenario", "Defensive Mechanism", "MITRE ATT&CK", "Standard Alignment"]
    t1_data = [
        ["Session Token Hijacking (AiTM)", "Continuous keystroke dwell/flight anomaly scoring decays trust score upon impostor use", "T1539 (Steal Web Session Cookie)", "OWASP A07:2021 (Auth Failures)"],
        ["Workstation Takeover (Empty Chair)", "Sudden kinematic baseline divergence triggers prompt step-up challenge and lock", "T1563 (Remote Service Hijacking)", "NIST SP 800-207 (Zero Trust)"],
        ["Synthetic Bot & Macro Replay", "Zero-variance dwell/flight detection flags synthetic mechanical timing regularity", "T1059 (Command & Script Interpreter)", "NIST SP 800-63B (Identity Assurance)"],
        ["Tor Relay / Anonymized Egress", "Real-time socket IP matching against cached Tor directory triggers critical network penalty", "T1090.003 (Tor Proxy)", "OWASP A01:2021 (Broken Access)"],
        ["Impossible Physical Travel", "Haversine distance vs elapsed time calculation flags velocity exceeding aircraft speeds (>900 km/h)", "T1078 (Valid Accounts)", "NIST SP 800-207 (Contextual Auth)"],
    ]
    t1_tbl = doc.add_table(rows=len(t1_data) + 1, cols=4)
    style_table(t1_tbl, [1.6, 2.1, 1.4, 1.4], t1_headers, t1_data)

    add_h2("1.7 Frictionless User Experience and Graduated Enforcement")
    add_p(
        "A critical failure point in traditional security enforcement is binary decision logic: a user is either completely "
        "trusted or abruptly terminated. Binary logouts generate intense employee frustration when triggered by minor behavioral jitter "
        "(e.g., typing while fatigued or nursing a minor finger injury). TrustLoop replaces binary termination with a friction-aware "
        "three-tier graduated response state machine:"
    )
    add_bullet(
        "Operating silently in the background when the trust score remains at or above 75. Telemetry is evaluated passively, "
        "and the employee experiences zero friction or interface disruption.",
        "MONITOR State (Clean Operations, Trust >= 75): "
    )
    add_bullet(
        "Triggered when moderate behavioral drift or suspicious network shifts lower the trust score into the 50–74 range. "
        "The interface presents a focused, non-disruptive modal prompting the user to re-verify their primary password. Verification "
        "immediately restores the trust score to 100 without terminating the session or losing in-progress work.",
        "STEP-UP State (Suspicious Drift, 50 <= Trust < 75): "
    )
    add_bullet(
        "Enforced immediately when severe anomalies, verified bot replays, or impossible travel drop the trust score below 50. "
        "The application window is instantly locked, disabling all interaction until an administrator unlocks the terminal or verifies "
        "the identity through secondary channels.",
        "LOCK State (Confirmed Threat, Trust < 50): "
    )

    add_h2("1.8 Empirical Validation and Operational Assumptions")
    add_p(
        "TrustLoop was evaluated in a controlled laboratory testbed using public academic benchmark corpora and synthetic attack scenarios: "
        "the CMU Keystroke Dynamics Benchmark (51 subjects, 400 password repetitions each) and the Balabit Mouse Dynamics Challenge "
        "(10 remote desktop users). Automated test cases were executed against isolated local test infrastructure. "
        "Operational assumptions include: (a) behavioral telemetry is collected solely from desktop keyboard and mouse peripherals "
        "(excluding touchscreens); (b) the client workstation executes modern browser environments with JavaScript enabled; and "
        "(c) initial baseline enrollment requires 15 continuous interaction bursts to achieve convergence before autonomous scoring."
    )

    add_h2("1.9 Key Contributions to Zero-Trust Identity Security")
    add_p(
        "The engineering and scientific contributions delivered by TrustLoop are summarized below:"
    )
    add_bullet(
        "Elimination of the Post-Authentication Blindspot: Proves that continuous behavioral verification can secure active sessions "
        "without disrupting user workflows, resolving the fundamental vulnerability of perimeter-only tokens.",
        "1. Continuous Trust Architecture: "
    )
    add_bullet(
        "Mathematical Proof of Zero Keylogging: Establishes that user authentication can be achieved purely through statistical timing "
        "aggregates, guaranteeing that zero typed characters or strings are ever processed or persisted.",
        "2. Privacy-Preserving Invariant: "
    )
    add_bullet(
        "Empirical Benchmark Superiority: Demonstrates that an unsupervised Isolation Forest ensemble achieves a 9.09% EER on the "
        "CMU benchmark, outperforming established parametric and statistical baselines while requiring no negative impostor training data.",
        "3. High-Accuracy Unsupervised Detection: "
    )
    add_bullet(
        "Friction-Aware Graduated Mitigation: Replaces abrupt session termination with an explainable three-tier state machine, "
        "reducing user disruption while maintaining rigorous zero-trust containment.",
        "4. Human-Centric Security Engineering: "
    )

    add_h2("1.10 Report Structure and Roadmap")
    add_p(
        "The remainder of this report is organized as follows: Chapter 2 surveys foundational literature and highlights critical gaps; "
        "Chapter 3 details the system methodology, iterative engineering, and dataset schemas; Chapter 4 presents the formal functional "
        "and non-functional requirement specifications; Chapter 5 details the software architecture, mathematical models, and database design; "
        "Chapter 6 presents codebase implementation excerpts; Chapter 7 documents comprehensive automated pytest testing and OWASP ZAP hardening; "
        "Chapter 8 provides empirical results, latency benchmarks, and limitations; Chapter 9 outlines conclusions and future scope; "
        "Chapter 10 provides a complete visual demonstration catalog; and Chapter 11 documents all academic references."
    )

    # ─────────────────────────────────────────────────────────────────────────────
    # CHAPTER 2: LITERATURE SURVEY
    # ─────────────────────────────────────────────────────────────────────────────
    add_chapter_heading(2, "Literature Survey")
    add_h2("2.1 Review of Related Foundations")
    add_p(
        "The architecture and algorithmic design of TrustLoop builds upon extensive prior research across behavioral biometrics, "
        "machine learning anomaly detection, zero-trust network architectures, and explainable artificial intelligence. "
        "This section reviews key foundational literature grouped thematically, establishing the theoretical grounding of this project. "
        "Numbered citations refer to the bibliography in Chapter 11."
    )

    add_h3("2.1.1 Keystroke Dynamics and Behavioral Typing Rhythms")
    add_p(
        "Keystroke dynamics examines the habitual neuro-muscular patterns exhibited by individuals when typing on standard keyboards. "
        "Early landmark investigations by Monrose and Rubin [1] demonstrated that keystroke timing latencies constitute a viable "
        "biometric modality capable of hardening static password verification. In a comprehensive comparative study, Killourhy and "
        "Maxion [2] evaluated fourteen anomaly detection algorithms on a rigorously collected dataset comprising 51 typists repeating "
        "a standardized password string 400 times each. Their findings revealed that while simple statistical metrics such as Manhattan "
        "distance perform credibly, non-parametric tree ensembles and density estimation models offer superior discriminative power "
        "under controlled experimental conditions. More recent explorations by Bergadano et al. [3] examined free-text continuous "
        "keystroke rhythms, concluding that inter-key flight time variance serves as a powerful indicator of human cognitive state. "
        "TrustLoop builds upon Killourhy and Maxion's empirical protocol, employing their 51-subject benchmark as the foundational "
        "baseline for multi-modal comparative evaluation."
    )

    add_h3("2.1.2 Mouse Kinematics and Continuous Interaction Modeling")
    add_p(
        "While keystroke dynamics captures discrete temporal events, cursor kinematics provides continuous spatiotemporal trajectory "
        "signals. Gamboa and Fred [4] pioneered the extraction of behavioral signatures from mouse movements, analyzing velocity, "
        "acceleration, and trajectory angles during web browsing. To establish standard evaluation grounds, Fülöp et al. [5] organized "
        "the Balabit Mouse Dynamics Challenge, providing real-world remote desktop trajectory recordings across multiple users. "
        "Research by Zheng et al. [6] established that fine-grained kinematic features—specifically angular velocity change (curvature) "
        "and rate of acceleration change (jerk)—exhibit strong user idiosyncrasy while remaining highly resilient against automated "
        "cursor emulation. TrustLoop leverages the Balabit dataset to validate mouse trajectory modeling and incorporates curvature "
        "and velocity features into its continuous multi-modal feature vector."
    )

    add_h3("2.1.3 Unsupervised Anomaly Detection Algorithms")
    add_p(
        "Behavioral biometric authentication is fundamentally an unsupervised one-class classification problem: an identity system "
        "possesses training samples from the legitimate enrolled user, but possesses no prior knowledge regarding the distribution "
        "or kinematics of future unknown impostors. Liu, Ting, and Zhou [7] introduced the Isolation Forest algorithm, which detects "
        "anomalies by exploiting two quantitative properties: anomalous points are few in number and possess attribute values divergent "
        "from the dense core. By recursively partitioning feature space via random axis-aligned splits, anomalies are isolated near the "
        "root of isolation trees, resulting in noticeably shorter average path lengths. In contrast, Gaussian Mixture Models (GMM) [8] "
        "fit parametric probability density functions using Expectation-Maximization, but suffer from computational overhead and sensitivity "
        "to covariance matrix singularity in high dimensions. Manhattan Scaled Distance (MSD), popularized in academic keystroke studies [2, 9], "
        "provides a fast linear distance baseline normalized by median absolute deviation. TrustLoop adopts Isolation Forest as its "
        "core production engine due to its superior empirical accuracy and linear time complexity."
    )

    add_h3("2.1.4 Zero Trust Architecture and Post-Authentication Session Security")
    add_p(
        "The conceptual shift from perimeter defense to continuous verification is formalized by the National Institute of Standards "
        "and Technology (NIST) in Special Publication 800-207 [10]. Zero Trust Architecture dictates that no user or transaction "
        "should be implicitly trusted based on network locality or initial entrance verification; instead, access decisions must "
        "be continuously evaluated against dynamic contextual policies. Furthermore, NIST SP 800-63B [11] emphasizes the necessity "
        "of continuous session monitoring to thwart token binding bypasses and cookie theft. Hutchins et al. [12] articulated the "
        "Cyber Kill Chain, demonstrating that session hijacking occurs during late exploitation stages where continuous post-login "
        "defenses can break the campaign before data exfiltration occurs."
    )

    add_h3("2.1.5 Explainable Artificial Intelligence and Diagnostic Security")
    add_p(
        "Black-box machine learning models generate friction in cybersecurity operations because security analysts cannot effectively "
        "triage or trust opaque risk scores without contextual reasoning. Lundberg and Lee [13] formulated SHAP (SHapley Additive "
        "exPlanations), establishing unified game-theoretic foundations for computing exact feature attributions. In continuous "
        "authentication, Ribeiro et al. [14] underscored the necessity of local, interpretable explanations for anomalous behavior. "
        "TrustLoop operationalizes these principles by computing normalized z-score feature drifts, translating mathematical "
        "tree anomalies into clear, human-readable diagnostics."
    )

    add_h2("2.2 Evaluation of Existing Authentication Paradigms")
    add_p(
        "Enterprise environments currently deploy a heterogeneous assortment of identity defense tools. Table 2.1 provides a structured "
        "comparison of contemporary mechanisms evaluated against TrustLoop across six core dimensions."
    )

    t21_headers = ["Paradigm", "Primary Mechanism", "Continuous?", "Privacy Preservation", "Cognitive Friction", "TrustLoop Advantage"]
    t21_data = [
        ["Password + TOTP/MFA", "Static perimeter cryptographic gate check", "No (Gate only)", "High (Credentials hashed)", "High at login; zero post-login", "TrustLoop protects the entire session post-login"],
        ["Hardware Keys (FIDO2)", "Cryptographic challenge-response via physical USB/NFC key", "No (Gate only)", "High (Public-key cryptography)", "Medium (Requires physical touch)", "Protects against session theft after hardware key touch"],
        ["Static Inactivity Timeouts", "Fixed time counter resets upon user activity", "No (Coarse timer)", "High (No biometric capture)", "Severe (Abrupt forced re-logins)", "Zero interruption during legitimate active work"],
        ["Commercial UEBA Systems", "Server-side log correlation and aggregation", "Partially (Minutes to hours delay)", "Medium (Inspects file & network metadata)", "Low (Passive background)", "TrustLoop detects anomalies in seconds via micro-kinematics"],
        ["Endpoint Keylogging Agents", "Raw keystroke and screen capture software", "Yes (Real-time monitoring)", "Unacceptable (Raw text recorded)", "Zero (Invisible surveillance)", "Zero-keylogging guarantee: captures timing intervals only"],
        ["TrustLoop Platform", "Multi-modal keystroke + mouse + network isolation forest", "Yes (Full-duplex real-time)", "Absolute (Zero keys, chars, or content stored)", "Low (Graduated response minimizes step-ups)", "Continuous zero-trust post-login protection with explainability"],
    ]
    t21_tbl = doc.add_table(rows=len(t21_data) + 1, cols=6)
    style_table(t21_tbl, [1.1, 1.2, 0.8, 1.1, 1.1, 1.2], t21_headers, t21_data)

    add_h2("2.3 Research Gaps and Defensive Shortcomings")
    add_p(
        "A critical analysis of existing literature and deployed enterprise tools reveals six profound defensive gaps, "
        "each of which is directly addressed by an engineered component of TrustLoop, as detailed in Table 2.2."
    )

    t22_headers = ["Gap ID", "Defensive Limitation in Existing Systems", "Technical Root Cause", "TrustLoop Solution"]
    t22_data = [
        ["G1", "Post-Login Session Blindspot", "Identity providers issue long-lived static tokens and cease verification after entry", "Real-time spatiotemporal WebSocket telemetry continuously verifying user identity"],
        ["G2", "Privacy Violation in Endpoint Monitoring", "Legacy monitoring captures raw keystroke characters, violating GDPR and CCPA", "Zero-keylogging privacy vectorizer extracting statistical duration intervals only"],
        ["G3", "Binary Disruptive Enforcement", "Tools either permit unhindered access or abruptly terminate sessions on minor noise", "Three-tier graduated response state machine (MONITOR -> STEP-UP -> LOCK)"],
        ["G4", "Opaque Black-Box Risk Metrics", "Security operators receive raw anomaly numbers without actionable diagnostic context", "Ranked explainability engine translating normalized z-score drifts to plain diagnostics"],
        ["G5", "High False Rejection Friction", "Uncalibrated models fail to account for normal human typing fatigue and variance", "Asymmetric Exponential Moving Average (EMA) trust smoothing and re-auth recovery"],
        ["G6", "Isolated Single-Modality Vulnerability", "Systems rely exclusively on keystrokes or IP checks, making evasion straightforward", "Multi-modal fusion of keystroke dynamics, mouse kinematics, and network threat watcher"],
    ]
    t22_tbl = doc.add_table(rows=len(t22_data) + 1, cols=4)
    style_table(t22_tbl, [0.8, 1.9, 1.8, 2.0], t22_headers, t22_data)

    add_h2("2.4 Primary Mission and Target Milestones")
    add_p(
        "The overarching mission of TrustLoop is to build and validate a resilient, privacy-preserving continuous authentication platform "
        "capable of running in high-throughput enterprise environments. Table 2.3 maps the four core project objectives to their "
        "corresponding technical components and verification chapters."
    )

    t23_headers = ["Objective", "Core Technical Capabilities", "Associated Modules", "Verification"]
    t23_data = [
        ["1. Telemetry Capture & Privacy Invariant", "Client-side micro-dwell/flight calculation, cursor velocity/jerk/curvature, zero keylogging", "frontend/src/hooks/useBiometrics.ts", "Chapters 3, 5, 7"],
        ["2. Multi-Modal Anomaly Detection", "Unsupervised Isolation Forest, GMM, Manhattan Scaled Distance, CMU/Balabit evaluation", "backend/biometrics.py, evaluate.py", "Chapters 5, 6, 8"],
        ["3. Continuous Trust Fusion & Mitigation", "Asymmetric EMA smoothing, graduated response state machine, Haversine travel, Tor detection", "backend/network_monitor.py, main.py", "Chapters 5, 6, 8"],
        ["4. Enterprise SOC Dashboard & Simulation", "Full-duplex WebSocket streaming, attack simulation studio, ranked explainability, pytest suite", "frontend/src/pages/admin/*, attack_simulator.py", "Chapters 6, 7, 10"],
    ]
    t23_tbl = doc.add_table(rows=len(t23_data) + 1, cols=4)
    style_table(t23_tbl, [1.4, 2.2, 1.6, 1.3], t23_headers, t23_data)

    add_h2("2.5 Implementation Scope and Boundaries")
    add_p(
        "To establish realistic expectations and support scientific reproducibility, the operational scope of TrustLoop is defined below:"
    )
    add_p("Within Scope:")
    add_bullet("Browser-based continuous behavioral verification utilizing standard desktop keyboard and mouse peripherals.")
    add_bullet("Unsupervised anomaly detection trained on 15 continuous interaction bursts of genuine user baseline telemetry.")
    add_bullet("Real-time full-duplex WebSocket telemetry streaming between React/TypeScript frontend and FastAPI backend.")
    add_bullet("Three-tier graduated response state enforcement: MONITOR (silent), STEP-UP (password re-entry), and LOCK (quarantine).")
    add_bullet("Continuous network threat telemetry: Haversine impossible travel speed evaluation and cached Tor exit node lookup.")
    add_bullet("Empirical academic evaluation against the CMU Keystroke Benchmark (51 typists) and Balabit Mouse Challenge (10 users).")
    add_bullet("Automated quality assurance via 48 automated pytest regression tests and OWASP ZAP baseline vulnerability scanning.")

    add_p("Outside Scope and Engineering Boundaries:")
    add_bullet("Mobile and touchscreen biometric gestures (e.g., tap pressure, swipe surface area, accelerometer tilt).")
    add_bullet("Kernel-level hardware driver keylogger interception or operating system kernel ring-0 enforcement.")
    add_bullet("Physical biometric hardware integration (e.g., optical fingerprint readers or infrared facial cameras).")
    add_bullet("Enterprise-scale internet deployment across hundreds of thousands of concurrent active identity sessions.")

    # ─────────────────────────────────────────────────────────────────────────────
    # CHAPTER 3: PROJECT METHODOLOGY
    # ─────────────────────────────────────────────────────────────────────────────
    add_chapter_heading(3, "Project Methodology")
    add_h2("3.1 Adversarial Problem Analysis and Elicitation")
    add_p(
        "The project methodology commenced with an adversarial threat analysis of modern web session exploitation. "
        "Adversaries executing session hijacking typically operate through three primary vectors: (a) credential stuffing and infostealer "
        "malware harvesting browser cookies; (b) physical terminal walk-up attacks during brief user absences; and (c) automated headless "
        "script replays. Requirement elicitation established three fundamental constraints: (1) verification must occur in real-time "
        "(sub-second detection latency); (2) the telemetry stream must never compromise user privacy; and (3) mitigation must avoid "
        "disrupting legitimate users during minor cognitive fatigue."
    )

    add_h2("3.2 End-to-End Pipeline Formulation")
    add_p(
        "TrustLoop implements a strictly pipelined architecture wherein raw spatiotemporal physical events are systematically transformed "
        "into actionable security decisions. The end-to-end data pipeline proceeds through seven distinct stages:"
    )
    add_bullet("Passive event listeners capture keydown/keyup timestamps and mouse cursor coordinates.", "Stage 1: Client Interaction Capture — ")
    add_bullet("Computes dwell times, flight times, velocities, and curvatures. Raw keys are stripped.", "Stage 2: Privacy Vectorization — ")
    add_bullet("Batched telemetry vectors are pushed over WebSocket to the /ws/session/{id} gateway.", "Stage 3: WebSocket Transport — ")
    add_bullet("Normalizes features and computes anomaly scores via the trained Isolation Forest.", "Stage 4: Anomaly Inference — ")
    add_bullet("Evaluates client IP against Tor directories and calculates Haversine travel speeds.", "Stage 5: Network Threat Telemetry — ")
    add_bullet("Unifies behavioral anomaly scores and network risk into a 0–100 trust score.", "Stage 6: Asymmetric Temporal Fusion — ")
    add_bullet("Evaluates trust score against policy thresholds (75 and 50) and logs audit events.", "Stage 7: Graduated Policy Enforcement — ")

    add_image_figure(os.path.join(OUTPUTS_DIR, "architecture_diagram.png"), "Fig 3.1: End-to-End Continuous Authentication and Telemetry Pipeline")

    add_h2("3.3 System Iteration: Experimental Prototype to Hardened Platform")
    add_p(
        "TrustLoop was engineered through an iterative development methodology. The initial experimental prototype validated the "
        "feasibility of behavioral streaming using basic heuristic rules. A secondary production-hardening phase replaced these "
        "simplifications with an unsupervised machine learning ensemble, cryptographic audit trails, and strict security middleware. "
        "Table 3.1 contrasts the baseline prototype with the final production platform."
    )

    t31_headers = ["Engineering Dimension", "Initial Experimental Prototype", "Hardened Production System"]
    t31_data = [
        ["Behavioral Modeling", "Static heuristic thresholds on raw dwell averages", "Unsupervised Isolation Forest (100 estimators, 10% contamination)"],
        ["Telemetry Ingestion", "Synchronous HTTP POST polling every 5 seconds", "Full-duplex asynchronous WebSocket streaming (/ws/session/{id})"],
        ["Modality Scope", "Keystroke dwell times only", "Multi-modal: Keystroke dwell + flight, mouse velocity + jerk + curvature"],
        ["Mitigation Policy", "Binary abrupt session termination (logout)", "Three-tier graduated response (MONITOR -> STEP-UP -> LOCK)"],
        ["Explainability", "Opaque risk percentage (mystery number)", "Ranked z-score diagnostic breakdown with plain-English rationales"],
        ["Network Intelligence", "Static IP logging without risk assessment", "Continuous network watcher: Haversine impossible travel and Tor exit detection"],
        ["Security Hardening", "Default FastAPI headers, permissive CORS", "Strict CSP, HSTS, X-Frame-Options: DENY, rate limiting, and CORS allowlist"],
        ["Testing & Verification", "Ad-hoc manual tests and unverified assertions", "48 automated pytest regression tests and OWASP ZAP baseline scan"],
    ]
    t31_tbl = doc.add_table(rows=len(t31_data) + 1, cols=3)
    style_table(t31_tbl, [1.5, 2.3, 2.7], t31_headers, t31_data)

    add_h2("3.4 Engineering Stack and Implementation Methodology")
    add_p(
        "The technological stack was chosen to guarantee sub-millisecond inference and high-throughput concurrency:"
    )
    add_bullet("FastAPI (Python 3.11) with Uvicorn ASGI server for high-throughput asynchronous request handling.", "Backend Architecture: ")
    add_bullet("React 18 with TypeScript and Vite, providing type safety, responsive component rendering, and Tailwind styling.", "Frontend Architecture: ")
    add_bullet("scikit-learn (Isolation Forest), hmmlearn, and NumPy for numerical feature scaling and matrix operations.", "Machine Learning: ")
    add_bullet("SQLite relational database managed through SQLAlchemy ORM, configured with StaticPool in testing.", "Persistence: ")
    add_bullet("Pytest framework with 48 automated test cases, and OWASP ZAP baseline scanner in Docker.", "Security & Quality Assurance: ")

    add_h2("3.5 Benchmark Datasets, Feature Space, and Training Regimes")
    add_p(
        "To ground TrustLoop's anomaly models in rigorous academic reality, two standardized public benchmark corpora were utilized:"
    )
    add_h3("3.5.1 Carnegie Mellon University (CMU) Keystroke Dynamics Benchmark")
    add_p(
        "Collected by Killourhy and Maxion [2], this dataset captures 51 typists repeating the standardized 10-character password "
        "'tie5Roanl' across 8 sessions spaced at least 4 hours apart (400 genuine repetitions per typist, totaling 20,400 genuine typing records). "
        "The feature space comprises 31 continuous timing measurements: 10 key hold times (H), 11 keydown-to-keydown flight times (DD), "
        "and 10 keyup-to-keydown flight times (UD). Table 3.2 details the attribute schema."
    )

    t32_headers = ["Attribute Class", "Feature Count", "Measurement Unit", "Description & Physical Meaning"]
    t32_data = [
        ["Hold Time (H.key)", "10 features", "Seconds (Float)", "Dwell interval: time elapsed between keydown and keyup for each key"],
        ["Down-Down (DD.key1.key2)", "11 features", "Seconds (Float)", "Latency between the depression of key1 and the depression of key2"],
        ["Up-Down (UD.key1.key2)", "10 features", "Seconds (Float)", "Inter-key flight interval: time between release of key1 and press of key2"],
        ["Subject Identifier", "1 categorical", "String (e.g., s002)", "Unique anonymized identifier for each of the 51 participating typists"],
        ["Session & Repetition Index", "2 integers", "Integer counts", "Session number (1..8) and repetition index (1..50) per session"],
    ]
    t32_tbl = doc.add_table(rows=len(t32_data) + 1, cols=4)
    style_table(t32_tbl, [1.5, 1.0, 1.2, 2.8], t32_headers, t32_data)

    add_p(
        "Strict Academic Protocol: Exactly matching Killourhy and Maxion's protocol, each subject's model is trained on the first "
        "200 genuine repetitions. Evaluation is performed against the remaining 200 genuine repetitions (to compute False Rejection Rate, FRR) "
        "and 250 cross-subject impostor trials (5 genuine samples from each of the other 50 subjects, to compute False Acceptance Rate, FAR). "
        "The Equal Error Rate (EER) is computed at the operating threshold where FAR equals FRR."
    )

    add_h3("3.5.2 Balabit Mouse Dynamics Challenge Dataset")
    add_p(
        "Collected by Fülöp et al. [5], this corpus records remote desktop mouse trajectories across 10 genuine users. Trajectory files "
        "capture raw client timestamps (t), cursor coordinates (x, y), and action types (move, click, drag). Table 3.3 summarizes "
        "the 12 kinematic features extracted by TrustLoop's feature engine."
    )

    t33_headers = ["Kinematic Feature", "Extraction Formula", "Statistical Metrics", "Physical Idiosyncrasy Captured"]
    t33_data = [
        ["Trajectory Velocity", "v = ds / dt = sqrt(dx^2 + dy^2) / dt", "Mean, Std, 90th Percentile", "General cursor navigation speed and burst movement"],
        ["Cursor Acceleration", "a = dv / dt", "Mean, Std", "Muscle force application during trajectory initiation"],
        ["Trajectory Jerk", "j = da / dt", "Mean, Std", "Fine motor jitter and hand tremors (synthetic bots exhibit j=0)"],
        ["Angular Variation", "angle = arctan2(dy, dx)", "Mean, Std", "Directional turning angles and spatial trajectory orientation"],
        ["Path Curvature", "curv = d_angle / ds", "Mean, Std", "Curvilinear deviation from straight line (bots show curv=0)"],
        ["Total Path Length", "sum(ds)", "Scalar sum (pixels)", "Overall spatial efficiency across browsing sessions"],
    ]
    t33_tbl = doc.add_table(rows=len(t33_data) + 1, cols=4)
    style_table(t33_tbl, [1.4, 1.7, 1.4, 2.0], t33_headers, t33_data)

    add_h2("3.6 Quality Assurance, Security Hardening, and Regression Testing")
    add_p(
        "Quality assurance followed a test-driven development paradigm. A comprehensive suite of 48 automated pytest regression "
        "tests was authored covering nine functional subsystems: RBAC authorization, anomaly detection convergence, brute-force lockout, "
        "employee session isolation, privacy schema invariance, network threat monitoring, impossible travel logic, and WebSocket "
        "streaming lifecycles. Security posture was further validated through containerized OWASP ZAP baseline vulnerability scans."
    )

    add_h2("3.7 Dual-Persona Console and Ergonomic UI Architecture")
    add_p(
        "TrustLoop implements a dual-persona interface tailored to enterprise operational roles:"
    )
    add_bullet(
        "A streamlined corporate dashboard (Workspace, Overview, Devices, Alerts, Settings). Features a live trust meter, "
        "the 'Zero Keylogging Guarantee' Privacy Proof modal, and transparent graduated notifications.",
        "Monitored Employee Terminal: "
    )
    add_bullet(
        "A high-density Security Operations Center console (Overview, Sessions, Employees, Network Map, Audit Log, Policy Controls, "
        "Model Evaluation Lab, Attack Simulation Studio, and Architecture Differentiators).",
        "SOC Security Administrator Console: "
    )

    add_h2("3.8 Containerization, Offline Resilience, and Packaging")
    add_p(
        "TrustLoop is fully packaged for deployment via Docker Compose (`docker-compose.yml`) with automated container health checks. "
        "To ensure robust operational resilience during field demonstrations or air-gapped deployments without internet connectivity, "
        "the backend detects unreachable external geolocation APIs and gracefully falls back to synthetic loopback telemetry with an "
        "'Air-Gapped Telemetry' indicator, eliminating runtime errors."
    )

    # ─────────────────────────────────────────────────────────────────────────────
    # CHAPTER 4: REQUIREMENT SPECIFICATION
    # ─────────────────────────────────────────────────────────────────────────────
    add_chapter_heading(4, "Requirement Specification")
    add_h2("4.1 Functional System Capabilities")
    add_p(
        "The functional requirements define the explicit operational actions and services that TrustLoop must execute. "
        "Table 4.1 catalogues the fifteen core functional requirements with their designated IDs."
    )

    t41_headers = ["ID", "System Capability", "Functional Description"]
    t41_data = [
        ["FR-01", "Telemetry Ingestion", "Intercept keydown, keyup, and mousemove browser events, calculating dwell and flight latencies."],
        ["FR-02", "Privacy Vectorization", "Filter out all typed characters, strings, ASCII values, and clipboard content, retaining numeric intervals only."],
        ["FR-03", "Isolation Forest Scoring", "Fit and evaluate an unsupervised Isolation Forest ensemble on 15 baseline batches, returning anomaly scores."],
        ["FR-04", "Temporal Trust Smoothing", "Apply Exponential Moving Average (EMA) smoothing to raw scores, mapping trust to a 0–100 scale."],
        ["FR-05", "Graduated Response Logic", "Enforce three distinct operational states: MONITOR (>=75), STEP-UP (50–74), and LOCK (<50)."],
        ["FR-06", "Step-Up Re-Authentication", "Prompt users in STEP-UP state for password re-entry; successful verification resets trust to 100."],
        ["FR-07", "Workstation Quarantine", "Immediately lock the terminal when trust drops below 50, disabling interaction until administrator unlock."],
        ["FR-08", "Full-Duplex WebSockets", "Establish bidirectional WebSocket connections for real-time telemetry streaming and state broadcasts."],
        ["FR-09", "Impossible Travel Watcher", "Calculate geographic velocity via the Haversine metric; flag travel speeds exceeding commercial aircraft (>900 km/h)."],
        ["FR-10", "Egress Threat Intelligence", "Inspect client IP addresses against cached Tor exit relay directories and flag anonymous proxies."],
        ["FR-11", "Network Latency Tracking", "Track round-trip ping time (RTT) and jitter drift, applying network risk penalties upon degradation."],
        ["FR-12", "Attack Simulation Studio", "Provide interactive red-team controls to simulate bot replays, impostor typing, and Tor egress."],
        ["FR-13", "Model Evaluation Lab", "Execute empirical benchmarks on the CMU keystroke and Balabit mouse datasets, charting live ROC curves."],
        ["FR-14", "Ranked Feature Explainability", "Decompose anomaly decisions into normalized z-score drifts, delivering plain-language diagnostics."],
        ["FR-15", "Immutable Audit Logging", "Record all state transitions, login events, and security penalties to an immutable SQLite audit store."],
    ]
    t41_tbl = doc.add_table(rows=len(t41_data) + 1, cols=3)
    style_table(t41_tbl, [0.8, 1.9, 3.8], t41_headers, t41_data)

    add_h2("4.2 Measurable Performance and Reliability Targets")
    add_p(
        "Non-functional requirements describe the operational quality attributes and measurable engineering targets "
        "established for TrustLoop, as listed in Table 4.2."
    )

    t42_headers = ["Attribute", "Measurable Requirement Target", "Engineering Rationale & Method"]
    t42_data = [
        ["Inference Latency", "Model scoring latency below 5.0 ms per batch", "Measured via 2,000 empirical iterations; ensures zero client stutter"],
        ["Pipeline Throughput", "Sustain greater than 200 operations per second", "Ensures high-density enterprise concurrency on standard multi-core CPUs"],
        ["Keystroke EER", "Equal Error Rate below 10.0% on CMU Benchmark", "Validated across 51 subjects under standardized Killourhy-Maxion protocol"],
        ["Privacy Guarantee", "0% retention of raw keystroke or character data", "Verified via automated schema inspection and canary secret injection tests"],
        ["Security Hardening", "0 High, Medium, or Low alerts on OWASP ZAP baseline", "Verified via Dockerized OWASP ZAP scan following defensive header injection"],
        ["Test Coverage", "100% pass rate across 48 automated pytest tests", "Automated regression suite executing across 9 subsystem modules"],
        ["Offline Resilience", "100% operational uptime in air-gapped environments", "Graceful fallback to synthetic telemetry upon external lookup timeout"],
        ["Enrollment Speed", "Cold-start baseline convergence within 15 batches", "Enables rapid employee onboarding within 30 seconds of active typing"],
    ]
    t42_tbl = doc.add_table(rows=len(t42_data) + 1, cols=3)
    style_table(t42_tbl, [1.4, 2.3, 2.8], t42_headers, t42_data)

    add_h2("4.3 Platform Runtime Specifications")
    add_p(
        "Table 4.3 outlines the minimum and recommended hardware and software environmental specifications."
    )

    t43_headers = ["Component", "Minimum Specification", "Recommended Production Specification"]
    t43_data = [
        ["Host Processor", "Dual-Core x86_64 CPU (2.0 GHz)", "Quad-Core Intel i5/i7 or AMD Ryzen 5 (3.0 GHz+)"],
        ["Host Memory (RAM)", "4 GB DDR4 RAM", "8 GB DDR4/DDR5 RAM"],
        ["Operating System", "Windows 10/11, Ubuntu 22.04 LTS, or macOS 13+", "Windows 11 or Linux Enterprise (RHEL/Ubuntu)"],
        ["Python Runtime", "Python 3.10+", "Python 3.11.9 (64-bit)"],
        ["Node.js Environment", "Node.js v18 LTS", "Node.js v20+ LTS with npm 10+"],
        ["Web Browser", "Chromium 110+, Firefox 115+, or Edge 110+", "Google Chrome 120+ with hardware acceleration"],
        ["Database", "SQLite 3.35+ (file-backed or in-memory)", "SQLite 3.40+ with WAL mode enabled"],
    ]
    t43_tbl = doc.add_table(rows=len(t43_data) + 1, cols=3)
    style_table(t43_tbl, [1.5, 2.3, 2.7], t43_headers, t43_data)

    add_h2("4.4 Operational Constraints and Security Assumptions")
    add_bullet("Behavioral kinematics are constrained to physical desktop hardware keyboards and mice; laptop trackpads exhibit higher flight variance.", "Hardware Constraint: ")
    add_bullet("Workstations are assumed to possess non-compromised browser sandboxes; physical kernel rootkits are out-of-scope.", "Threat Model Assumption: ")
    add_bullet("The client network must permit outbound WebSocket connections over port 8000 or standard HTTPS/WSS proxies.", "Network Topology: ")

    # ─────────────────────────────────────────────────────────────────────────────
    # CHAPTER 5: SOFTWARE DESIGN
    # ─────────────────────────────────────────────────────────────────────────────
    add_chapter_heading(5, "Software Design")
    add_h2("5.1 TrustLoop Architectural Overview")
    add_p(
        "TrustLoop is architected as an asynchronous, layered zero-trust platform designed to decouple client-side event capture "
        "from server-side anomaly scoring and policy enforcement. Figure 5.1 depicts the seven core architectural layers."
    )

    add_image_figure(os.path.join(OUTPUTS_DIR, "architecture_diagram.png"), "Fig 5.1: Detailed Layered Architectural Blueprint of TrustLoop")

    add_h2("5.2 Layer 1: Client Ingestion and Privacy Vectorization Engine")
    add_p(
        "The client ingestion layer captures physical input events and executes mathematical feature extraction in real-time:"
    )
    add_p("1. Keystroke Dwell Time (Hold Duration, H):")
    add_equation_box("H_k = t_{keyup}^{(k)} - t_{keydown}^{(k)}")
    add_p("2. Inter-Key Flight Time (Flight Duration, F):")
    add_equation_box("F_{k, k+1} = t_{keydown}^{(k+1)} - t_{keyup}^{(k)}")
    add_p("3. Mouse Trajectory Kinematics (Velocity v, Acceleration a, Jerk j, and Curvature kappa):")
    add_equation_box(
        "v = \\frac{\\Delta s}{\\Delta t} = \\frac{\\sqrt{(\\Delta x)^2 + (\\Delta y)^2}}{\\Delta t}, \\quad "
        "a = \\frac{\\Delta v}{\\Delta t}, \\quad "
        "j = \\frac{\\Delta a}{\\Delta t}, \\quad "
        "\\kappa = \\frac{|\\Delta \\theta|}{\\Delta s}"
    )
    add_p(
        "Zero-Keylogging Privacy Guarantee: At no point during event capture does the hook inspect or store `event.key`, `event.code`, "
        "or character values. The hook pushes only floating-point duration arrays (`dwells: number[]`, `flights: number[]`) to the aggregator."
    )

    add_h2("5.3 Layer 2: Behavioral Anomaly Detection Ensemble")
    add_p(
        "The core anomaly engine implements an unsupervised Isolation Forest ensemble [7]. Given an enrollment dataset X of n genuine "
        "interaction samples, the forest constructs an ensemble of M isolation trees. Each tree recursively splits feature space by "
        "selecting a random attribute q and a random split threshold p between min(q) and max(q) until samples are isolated."
    )
    add_p("The average path length c(n) of an unsuccessful search in a Binary Search Tree serves as the normalizing factor:")
    add_equation_box("c(n) = 2 \\cdot \\left( \\ln(n - 1) + 0.5772156649 \\right) - \\frac{2(n - 1)}{n}")
    add_p("The anomaly score s(x, n) for an observation x across M trees is formulated as:")
    add_equation_box("s(x, n) = 2^{-\\frac{\\mathbb{E}(h(x))}{c(n)}}")
    add_p(
        "When s(x, n) approaches 1.0, the observation exhibits path lengths significantly shorter than average, indicating anomalous "
        "divergence from the user's enrolled typing baseline. If s(x, n) falls below 0.5, the observation is deemed normal."
    )
    add_p("Baseline Comparative Models:")
    add_bullet("Gaussian Mixture Model (GMM): Fits a parametric mixture of Gaussians and evaluates negative log-likelihood.", "GMM Baseline: ")
    add_bullet("Manhattan Scaled Distance (MSD): Computes L1 distance normalized by median absolute deviation (MAD):", "MSD Baseline: ")
    add_equation_box("MSD(x, \\mu, MAD) = \\sum_{i=1}^{d} \\frac{|x_i - \\mu_i|}{MAD_i + \\epsilon}")

    add_h2("5.4 Layer 3: Temporal Trust Fusion Engine")
    add_p(
        "Raw anomaly scores from individual 2-second batches exhibit natural statistical noise. TrustLoop stabilizes verification "
        "via an asymmetric Exponential Moving Average (EMA) trust update formula:"
    )
    add_equation_box("T_t = \\alpha \\cdot T_{t-1} + (1 - \\alpha) \\cdot S_t - \\sum \\text{Penalties}_{\\text{network}}")
    add_p(
        "where T_t is the updated trust score (0–100), alpha is the memory retention coefficient (configured to 0.85), S_t is the "
        "converted batch score (100 - Risk), and Penalties represents deductions incurred from network threat intelligence."
    )

    add_h2("5.5 Layer 4: Graduated Response State Machine")
    add_p(
        "The graduated response controller enforces three operational states based on policy thresholds: theta_monitor (75) and theta_lock (50). "
        "Figure 5.2 illustrates the state transition automaton."
    )

    add_image_figure(os.path.join(OUTPUTS_DIR, "graduated_state_flow.png"), "Fig 5.2: Graduated Response Three-Stage Finite State Automaton")

    add_p("The state transition logic is defined formally as:")
    add_equation_box(
        "\\text{State}(T_t) = \\begin{cases} "
        "\\text{MONITOR}, & T_t \\ge 75 \\\\ "
        "\\text{STEP-UP}, & 50 \\le T_t < 75 \\\\ "
        "\\text{LOCK}, & T_t < 50 "
        "\\end{cases}"
    )

    add_h2("5.6 Layer 5: Continuous Network Threat Watcher")
    add_p(
        "The network watcher monitors socket-level connection attributes throughout active sessions:"
    )
    add_bullet("Calculates great-circle distance between consecutive session coordinates (lat1, lon1) and (lat2, lon2):", "1. Haversine Distance: ")
    add_equation_box(
        "d = 2 R \\arcsin \\left( \\sqrt{ \\sin^2\\left(\\frac{\\Delta \\text{lat}}{2}\\right) + \\cos(\\text{lat}_1)\\cos(\\text{lat}_2)\\sin^2\\left(\\frac{\\Delta \\text{lon}}{2}\\right) } \\right)"
    )
    add_p("Velocity v = d / Delta t. If v > 900 km/h and d > 100 km, the event is flagged as Impossible Physical Travel.")
    add_bullet("Matches ingress socket IP against cached Tor exit node directories, applying an immediate 60-point penalty.", "2. Tor Exit Node Detection: ")
    add_bullet("Tracks exponential round-trip time latency and jitter drift across WebSocket heartbeat frames.", "3. RTT Latency Tracker: ")

    add_h2("5.7 Layer 6: Ranked Feature Explainability and Diagnostic Generator")
    add_p(
        "To ensure complete transparency, flagged sessions receive a ranked breakdown of normalized feature deviations (z-scores):"
    )
    add_equation_box("z_i = \\frac{|x_i - \\mu_i|}{\\sigma_i + \\epsilon}")
    add_p(
        "Features with the highest z-scores are translated into plain-language diagnostics, such as: "
        "'Typing 2.3x slower than baseline dwell (253ms vs 110ms)' or 'Mouse path exhibits robotic linearity (curvature=0.01)'."
    )

    add_h2("5.8 Database Design and Entity-Relationship Architecture")
    add_p(
        "The persistence layer is implemented in SQLite using SQLAlchemy ORM. Figure 5.3 summarizes the entity relationships across "
        "the five primary tables: `User`, `Session`, `NetworkEvent`, `Setting`, and `CorporateAllowlist`."
    )
    add_p(
        "Key Schema Tables: "
        "(1) `users`: Stores user identity, bcrypt password hash, role (admin/employee), and department; "
        "(2) `sessions`: Stores active session tokens, IP address, ISP, device fingerprint, trust score, state, and explainability JSON; "
        "(3) `network_events`: Immutable audit trail recording timestamps, event types, risk scores, and plain-English details; "
        "(4) `settings`: Dynamic threshold configuration store (lock_threshold, step_up_threshold); and "
        "(5) `corporate_allowlists`: Approved corporate IP ranges, ASNs, and ISPs."
    )

    add_h2("5.9 High-Throughput WebSocket Protocol and Admin REST API Design")
    add_p(
        "The WebSocket gateway (`/ws/session/{session_id}`) enforces bidirectional JSON message exchange: "
        "Client sends: `{'type': 'telemetry', 'features': {...}}`; Server responds: `{'type': 'score_update', 'trust_score': 88.5, 'state': 'MONITOR', ...}`. "
        "REST API endpoints (`/api/auth/*`, `/api/admin/*`) provide role-protected administrative controls."
    )

    add_h2("5.10 Mathematical Formulations and Algorithm Specification")
    add_p(
        "Algorithm 1 details the core continuous authentication verification loop executed on each incoming telemetry burst."
    )
    add_code_block(
        "Algorithm 1: TrustLoop Continuous Behavioral Verification Loop\n"
        "Input:  Session ID s, Telemetry Vector X_t = [Dwell, Flight, Velocity, Curvature], Ingress IP\n"
        "Output: Updated Trust Score T_t, Operational State State_t, Explainability Diagnositcs E\n"
        "1:  Verify active session exists for s; if not, terminate socket\n"
        "2:  if Session enrollment count < 15 then\n"
        "3:      Append X_t to enrollment buffer\n"
        "4:      if Buffer count == 15 then Fit Isolation Forest M_s on buffer; mark enrolled\n"
        "5:      return State: MONITOR, Trust: 100.0 (Cold-Start Enrollment Mode)\n"
        "6:  end if\n"
        "7:  Compute raw anomaly score: a_t = -M_s.decision_function(X_t)\n"
        "8:  Convert to behavioral risk: Risk_bio = clamp((0.25 - a_t) * 200.0, 0, 100)\n"
        "9:  Evaluate network risk: Risk_net = CheckTor(IP) + CheckImpossibleTravel(IP, lat, lon)\n"
        "10: Calculate unified trust: T_t = alpha * T_{t-1} + (1 - alpha) * (100 - Risk_bio) - Risk_net\n"
        "11: T_t = clamp(T_t, 0.0, 100.0)\n"
        "12: if T_t < 50.0 then State_t = LOCK\n"
        "13: else if T_t < 75.0 then State_t = STEP-UP\n"
        "14: else State_t = MONITOR\n"
        "15: E = GenerateRankedDiagnostics(X_t, User_Baseline)\n"
        "16: Update Session record in database and broadcast State_t and E to client socket\n"
        "17: return T_t, State_t, E"
    )

    # ─────────────────────────────────────────────────────────────────────────────
    # CHAPTER 6: IMPLEMENTATION
    # ─────────────────────────────────────────────────────────────────────────────
    add_chapter_heading(6, "Implementation")
    add_h2("6.1 Architectural Subsystem Mapping")
    add_p(
        "TrustLoop is implemented in clean, modular Python and TypeScript source modules. Table 6.1 maps each architectural layer "
        "to its corresponding source file in the repository."
    )

    t61_headers = ["Subsystem Layer", "Source File Path", "Key Responsibilities"]
    t61_data = [
        ["Client Biometric Hook", "frontend/src/hooks/useBiometrics.ts", "Event capture, micro-dwell/flight calculation, curvature vectorization, zero keylogging"],
        ["Behavioral Anomaly Engine", "backend/biometrics.py", "Isolation Forest training, live scoring, model serialization, explainability ranking"],
        ["WebSocket Trust Engine", "backend/main.py", "Full-duplex WebSocket gateway, EMA trust smoothing, graduated state transitions, CORS"],
        ["Continuous Network Monitor", "backend/network_monitor.py", "Haversine impossible travel calculation, Tor exit cache, RTT latency tracking"],
        ["Authentication & RBAC", "backend/auth.py", "JWT generation/verification, bcrypt hashing, brute-force lockout, IP rate limiting"],
        ["Database & Persistence", "backend/db.py & backend/models.py", "SQLAlchemy ORM models, session column migration, audit log persistence"],
        ["SOC Admin Console", "frontend/src/pages/admin/*", "React administrative views: Overview, Attack Simulations, Model Evaluation, Network Map"],
        ["Employee Workspace", "frontend/src/pages/employee/Workspace.tsx", "Monitored corporate terminal, live trust score gauge, step-up challenge modal"],
        ["Attack Simulation Studio", "attack_simulator.py", "Synthetic test harness simulating bot replays, impostor typing, and Tor egress"],
        ["Benchmark Evaluation Suite", "evaluate.py", "Empirical academic evaluation script running CMU and Balabit benchmark suites"],
    ]
    t61_tbl = doc.add_table(rows=len(t61_data) + 1, cols=3)
    style_table(t61_tbl, [1.5, 2.3, 2.7], t61_headers, t61_data)

    add_h2("6.2 Client-Side Biometric Hook (useBiometrics.ts)")
    add_p(
        "The following excerpt from `frontend/src/hooks/useBiometrics.ts` illustrates the privacy-preserving event capture "
        "and spatiotemporal vectorization routines."
    )
    add_code_block(
        "// frontend/src/hooks/useBiometrics.ts (Privacy-Preserving Telemetry Vectorizer)\n"
        "const handleKeyDown = (e: KeyboardEvent) => {\n"
        "  // Architectural Invariant: Never inspect or store e.key or e.code\n"
        "  const now = performance.now();\n"
        "  keyDownTimestamps.current.set(e.which || e.keyCode, now);\n"
        "  if (lastKeyUpTime.current > 0) {\n"
        "    const flight = Math.max(0, now - lastKeyUpTime.current);\n"
        "    if (flight < 2000) flightIntervals.current.push(flight);\n"
        "  }\n"
        "};\n\n"
        "const handleKeyUp = (e: KeyboardEvent) => {\n"
        "  const now = performance.now();\n"
        "  const keyId = e.which || e.keyCode;\n"
        "  const downTime = keyDownTimestamps.current.get(keyId);\n"
        "  if (downTime) {\n"
        "    const dwell = Math.max(0, now - downTime);\n"
        "    if (dwell < 1000) dwellIntervals.current.push(dwell);\n"
        "    keyDownTimestamps.current.delete(keyId);\n"
        "  }\n"
        "  lastKeyUpTime.current = now;\n"
        "};\n\n"
        "const handleMouseMove = (e: MouseEvent) => {\n"
        "  const now = performance.now();\n"
        "  mousePositions.current.push({ x: e.clientX, y: e.clientY, t: now });\n"
        "  if (mousePositions.current.length > 50) mousePositions.current.shift();\n"
        "};"
    )

    add_h2("6.3 Behavioral Biometric Extraction & Isolation Forest Pipeline (biometrics.py)")
    add_p(
        "The excerpt below from `backend/biometrics.py` demonstrates the unsupervised Isolation Forest training and scoring pipeline."
    )
    add_code_block(
        "# backend/biometrics.py (Isolation Forest Anomaly Scoring Engine)\n"
        "def process_live_batch(session_id: int, features: Dict[str, float]) -> Dict[str, Any]:\n"
        "    session = session_states.get(session_id)\n"
        "    if not session or not session.get('enrolled'):\n"
        "        return {'status': 'not_enrolled', 'risk_score': 0.0}\n\n"
        "    model = session['model']\n"
        "    scaler_mean = session['scaler_mean']\n"
        "    scaler_std = session['scaler_std']\n\n"
        "    vec = np.array([[features['avgDwell'], features['avgFlight'],\n"
        "                     features['mouseVelocity'], features['mouseCurvature']]])\n"
        "    norm_vec = (vec - scaler_mean) / (scaler_std + 1e-6)\n\n"
        "    # Isolation Forest decision_function returns negative values for anomalies\n"
        "    raw_score = float(model.decision_function(norm_vec)[0])\n"
        "    # Map score: normal (~0.15 to 0.25) -> low risk; anomalous (<0) -> high risk\n"
        "    risk_score = float(np.clip((0.25 - raw_score) * 200.0, 0.0, 100.0))\n"
        "    explainability = compute_feature_explainability(session, features)\n"
        "    return {'status': 'scoring', 'risk_score': round(risk_score, 1),\n"
        "            'explainability': explainability}"
    )

    add_h2("6.4 Real-Time WebSocket Streaming & Trust Engine (main.py)")
    add_p(
        "The excerpt below from `backend/main.py` illustrates the WebSocket lifecycle, trust score EMA update, and graduated state machine."
    )
    add_code_block(
        "# backend/main.py (WebSocket Gateway & Graduated Response Controller)\n"
        "@app.websocket('/ws/session/{session_id}')\n"
        "async def session_websocket(websocket: WebSocket, session_id: int):\n"
        "    await websocket.accept()\n"
        "    try:\n"
        "        while True:\n"
        "            data = await websocket.receive_json()\n"
        "            action = data.get('action')\n"
        "            if action == 'telemetry':\n"
        "                res = process_live_batch(session_id, data.get('features', {}))\n"
        "                raw_risk = res.get('risk_score', 0.0)\n\n"
        "                # Exponential Moving Average smoothing (alpha = 0.85)\n"
        "                current_trust = session_record.trust_score or 100.0\n"
        "                target_trust = 100.0 - raw_risk\n"
        "                new_trust = 0.85 * current_trust + 0.15 * target_trust\n\n"
        "                # Graduated Response state assignment\n"
        "                if new_trust < 50.0:\n"
        "                    new_state = 'LOCK'\n"
        "                elif new_trust < 75.0:\n"
        "                    new_state = 'STEP-UP'\n"
        "                else:\n"
        "                    new_state = 'MONITOR'\n\n"
        "                session_record.trust_score = round(new_trust, 1)\n"
        "                session_record.state = new_state\n"
        "                await broadcast_to_session(session_id, {'type': 'score_update',\n"
        "                    'trust_score': new_trust, 'state': new_state})\n"
        "    except WebSocketDisconnect:\n"
        "        pass"
    )

    add_h2("6.5 Continuous Network Monitor & Geolocation Watcher (network_monitor.py)")
    add_p(
        "The excerpt below from `backend/network_monitor.py` details the Haversine impossible travel calculation and Tor exit relay verification."
    )
    add_code_block(
        "# backend/network_monitor.py (Haversine Impossible Travel & Tor Ingress)\n"
        "def check_impossible_travel(prev_lat, prev_lon, prev_time, curr_lat, curr_lon, curr_time):\n"
        "    if None in (prev_lat, prev_lon, curr_lat, curr_lon, prev_time, curr_time):\n"
        "        return {'impossible': False, 'speed_kmh': 0.0}\n\n"
        "    distance_km = haversine_distance_km(prev_lat, prev_lon, curr_lat, curr_lon)\n"
        "    time_diff_hours = abs((curr_time - prev_time).total_seconds()) / 3600.0\n"
        "    speed_kmh = distance_km / max(time_diff_hours, 1.0 / 3600.0)\n\n"
        "    # Flag speeds exceeding commercial aircraft velocity (>900 km/h) over >100 km\n"
        "    is_impossible = speed_kmh > 900.0 and distance_km > 100.0\n"
        "    return {'impossible': is_impossible, 'speed_kmh': round(speed_kmh, 1),\n"
        "            'distance_km': round(distance_km, 1)}\n\n"
        "def is_tor_exit_node(ip_address: str) -> bool:\n"
        "    return ip_address in _tor_exit_nodes"
    )

    add_h2("6.6 Persistent Audit Logging & Enterprise Security Hardening (db.py & auth.py)")
    add_p(
        "The persistence layer logs all security-relevant transitions to immutable database records while enforcing rate limits."
    )
    add_code_block(
        "# backend/auth.py (Brute-Force Lockout & Security Hardening)\n"
        "if failed_count >= LOGIN_MAX_ATTEMPTS:\n"
        "    locked_until = now + datetime.timedelta(minutes=LOGIN_LOCKOUT_MINUTES)\n"
        "    failed_login_attempts[username] = {'count': failed_count, 'locked_until': locked_until}\n"
        "    raise HTTPException(status_code=429, detail='Account temporarily locked due to failed attempts.')"
    )

    # ─────────────────────────────────────────────────────────────────────────────
    # CHAPTER 7: TESTING AND VALIDATION
    # ─────────────────────────────────────────────────────────────────────────────
    add_chapter_heading(7, "Testing and Validation")
    add_h2("7.1 Testing Philosophy and Test Bed Architecture")
    add_p(
        "Verification of TrustLoop followed a rigorous multi-tier testing strategy combining unit tests, end-to-end integration tests, "
        "adversarial attack simulations, and automated web vulnerability scans. All tests were executed against an isolated local "
        "testbed to ensure absolute reproducibility."
    )

    add_h2("7.2 Automated Pytest Suite Execution (48 Passing Tests)")
    add_p(
        "The automated test harness executed 48 comprehensive tests across 9 test suites using pytest. All 48 tests passed successfully "
        "in 26.73 seconds with zero failures. Table 7.1 outlines the verified test suites."
    )

    t71_headers = ["Test Suite File", "Subsystem Verified", "Tests Run", "Passed", "Failed", "Status"]
    t71_data = [
        ["tests/test_admin_api.py", "Admin REST API, RBAC Protection, Employee CRUD, Settings", "10", "10", "0", "PASSED"],
        ["tests/test_anomaly_model.py", "Isolation Forest Enrollment, Live Scoring, Drift, Reset", "6", "6", "0", "PASSED"],
        ["tests/test_auth_api.py", "Authentication Gateway, Brute-Force Lockout, Recovery", "6", "6", "0", "PASSED"],
        ["tests/test_demo_mode.py", "Guest Demo Challenge, Auto-Login, Schema Isolation", "6", "6", "0", "PASSED"],
        ["tests/test_employee_api.py", "Employee Route Isolation, Cross-Session Privacy", "3", "3", "0", "PASSED"],
        ["tests/test_hardening.py", "Security Headers, Strict CORS, IP Rate Limiting", "6", "6", "0", "PASSED"],
        ["tests/test_network_monitor.py", "Haversine Distance, Impossible Travel, Tor Scoring", "4", "4", "0", "PASSED"],
        ["tests/test_privacy.py", "Zero Keylogging Invariant, DB Schema & String Inspection", "3", "3", "0", "PASSED"],
        ["tests/test_websocket.py", "WebSocket Handshake, Continuous Streaming, Auth Token", "4", "4", "0", "PASSED"],
        ["Total Suite Execution", "Full End-to-End Platform Verification (All 9 Suites)", "48", "48", "0", "100% PASS"],
    ]
    t71_tbl = doc.add_table(rows=len(t71_data) + 1, cols=6)
    style_table(t71_tbl, [1.6, 2.1, 0.7, 0.7, 0.7, 0.7], t71_headers, t71_data)

    add_h2("7.3 Behavioral Anomaly & Privacy Verification Testing (TC-01 to TC-06)")
    add_p(
        "Table 7.2 details individual test cases verifying the behavioral anomaly engine and the zero-keylogging privacy invariant, "
        "mapped directly to their underlying test functions."
    )

    t72_headers = ["ID", "Target Function in Test Suite", "Test Input / Scenario", "Expected Verification Outcome", "Result"]
    t72_data = [
        ["TC-01", "test_database_schema_stores_no_raw_keystrokes", "Inspect all SQLite table columns for forbidden terms (raw_key, char, text)", "Zero forbidden column substrings found across all tables", "Pass"],
        ["TC-02", "test_sensitive_passphrase_never_stored_in_database", "Simulate typing high-entropy canary secret ('TopSecretMasterKey!4829')", "Full DB scan confirms canary secret string is never persisted in any row", "Pass"],
        ["TC-03", "test_biometric_vectors_contain_only_statistical_aggregates", "Inspect telemetry vectors and baseline model dictionaries", "All features contain only numeric intervals (ms, px/s, curvature)", "Pass"],
        ["TC-04", "test_enrollment_workflow", "Submit 15 consecutive genuine interaction batches for session", "Model status transitions to 'model_trained' with valid baseline means", "Pass"],
        ["TC-05", "test_normal_input_keeps_risk_low", "Submit interaction matching user baseline (dwell=110ms, flight=135ms)", "Risk score remains low (<25.0) and session remains in MONITOR state", "Pass"],
        ["TC-06", "test_anomalous_input_raises_risk_score", "Submit impostor interaction (dwell=400ms, flight=350ms, velocity=800)", "Isolation Forest triggers high anomaly; risk score exceeds 70.0", "Pass"],
    ]
    t72_tbl = doc.add_table(rows=len(t72_data) + 1, cols=5)
    style_table(t72_tbl, [0.7, 1.8, 1.7, 1.8, 0.5], t72_headers, t72_data)

    add_h2("7.4 Authentication & Session Security Testing (TC-07 to TC-12)")
    add_p(
        "Table 7.3 details test cases verifying login security, brute-force protection, and role-based access control."
    )

    t73_headers = ["ID", "Target Function in Test Suite", "Test Input / Scenario", "Expected Verification Outcome", "Result"]
    t73_data = [
        ["TC-07", "test_login_success_admin", "Valid credentials for 'admin' with correct password", "HTTP 200 returned with valid JWT bearer token and admin role", "Pass"],
        ["TC-08", "test_login_success_employee", "Valid credentials for 'emp_01' with correct password", "HTTP 200 returned with valid employee JWT and active session ID", "Pass"],
        ["TC-09", "test_login_invalid_password_and_lockout", "Submit 5 consecutive failed login attempts for user", "HTTP 401 on attempts 1-4; HTTP 429 temporary account lockout on attempt 5", "Pass"],
        ["TC-10", "test_admin_rbac_protection", "Attempt to access /api/admin/* using employee token", "HTTP 403 Forbidden returned; administrative operations blocked", "Pass"],
        ["TC-11", "test_employee_sessions_own_only", "Employee attempts to query sessions belonging to peers", "HTTP 200 returns only sessions owned by the authenticated employee", "Pass"],
        ["TC-12", "test_jwt_secret_configured", "Inspect JWT signing configuration and token tamper check", "Tampered signature immediately rejected with HTTP 401 Invalid Token", "Pass"],
    ]
    t73_tbl = doc.add_table(rows=len(t73_data) + 1, cols=5)
    style_table(t73_tbl, [0.7, 1.8, 1.7, 1.8, 0.5], t73_headers, t73_data)

    add_h2("7.5 Network Telemetry & Ingress Threat Testing (TC-13 to TC-18)")
    add_p(
        "Table 7.4 details test cases validating geolocation tracking, impossible travel speed, and Tor egress detection."
    )

    t74_headers = ["ID", "Target Function in Test Suite", "Test Input / Scenario", "Expected Verification Outcome", "Result"]
    t74_data = [
        ["TC-13", "test_haversine_distance", "Coordinates for San Francisco (37.77, -122.41) to New York (40.71, -74.00)", "Computed distance matches great-circle distance (approx. 4,130 km)", "Pass"],
        ["TC-14", "test_impossible_travel", "Session moves SF to Dallas (2,400 km) within 10 minutes", "Calculated speed (14,400 km/h) > 900 km/h; impossible travel flagged TRUE", "Pass"],
        ["TC-15", "test_tor_and_vpn_risk_scoring", "Client IP matches known Tor exit node ('185.220.101.5')", "Flagged as Tor exit relay; network risk score elevated by 60 points", "Pass"],
        ["TC-16", "test_latency_tracker", "Push RTT ping samples across WebSocket session", "Tracker maintains moving average latency and computes jitter variance", "Pass"],
        ["TC-17", "test_login_ip_rate_limiting", "Submit 11 login requests within 60 seconds from same IP", "HTTP 429 Too Many Requests returned on 11th request", "Pass"],
        ["TC-18", "test_password_reset_rate_limiting", "Submit 6 password reset requests within 60 seconds", "HTTP 429 returned after 5 attempts, preventing enumeration", "Pass"],
    ]
    t74_tbl = doc.add_table(rows=len(t74_data) + 1, cols=5)
    style_table(t74_tbl, [0.7, 1.8, 1.7, 1.8, 0.5], t74_headers, t74_data)

    add_h2("7.6 WebSocket Lifecycle & State Transition Testing (TC-19 to TC-24)")
    add_p(
        "Table 7.5 details test cases validating the full-duplex WebSocket lifecycle and graduated state transitions."
    )

    t75_headers = ["ID", "Target Function in Test Suite", "Test Input / Scenario", "Expected Verification Outcome", "Result"]
    t75_data = [
        ["TC-19", "test_websocket_auth_reject_invalid_token", "Connect to /ws/session/1 without valid authorization token", "WebSocket connection immediately rejected with close code 4001", "Pass"],
        ["TC-20", "test_websocket_cross_employee_access_denied", "Employee emp_01 attempts to connect to emp_02's session socket", "Access denied; employee restricted to own session sockets", "Pass"],
        ["TC-21", "test_websocket_employee_lifecycle", "Establish valid socket, stream 15 enrollment batches, then stream live", "Transitions from 'enrolling' to 'model_trained' to live scoring updates", "Pass"],
        ["TC-22", "test_websocket_admin_can_monitor_any_session", "Admin connects to any active employee session socket", "Admin authorized to receive live mirror stream of telemetry", "Pass"],
        ["TC-23", "test_graduated_response_step_up_and_reauth", "Simulate drift dropping score to 65.0, then send password reset", "State transitions from MONITOR to STEP-UP; re-auth resets trust to 100", "Pass"],
        ["TC-24", "test_demo_guest_enroll_and_real_model_scoring", "Execute full guest challenge workflow on /demo/challenge", "Guest models train and score live without touching employee records", "Pass"],
    ]
    t75_tbl = doc.add_table(rows=len(t75_data) + 1, cols=5)
    style_table(t75_tbl, [0.7, 1.8, 1.7, 1.8, 0.5], t75_headers, t75_data)

    add_h2("7.7 OWASP ZAP Baseline Security Hardening (Before vs. After Analysis)")
    add_p(
        "The security posture of TrustLoop's backend was evaluated using the official OWASP Zed Attack Proxy (ZAP) baseline scanner "
        "executed via Docker against `http://host.docker.internal:8000`. Table 7.6 summarizes the empirical scan findings before "
        "and after security hardening middleware was introduced."
    )

    t76_headers = ["Vulnerability Alert / Rule Name", "Risk Severity", "Pre-Hardening Alerts", "Post-Hardening Alerts", "Remediation Applied"]
    t76_data = [
        ["Anti-clickjacking Header Not Set", "Medium", "14 alerts", "0 alerts (REMEDIATED)", "Injected 'X-Frame-Options: DENY' in security middleware"],
        ["Content Security Policy (CSP) Not Set", "Medium", "18 alerts", "0 alerts (REMEDIATED)", "Configured strict CSP with safe resource directives"],
        ["X-Content-Type-Options Header Missing", "Low", "18 alerts", "0 alerts (REMEDIATED)", "Injected 'X-Content-Type-Options: nosniff' header"],
        ["Server Leaks Version Information", "Low", "18 alerts", "0 alerts (REMEDIATED)", "Masked Server response header; enabled HSTS"],
        ["Content Cache-Control Baseline Verified", "Informational", "18 alerts", "1 note (INFORMATIONAL)", "Informational baseline confirmation header active"],
        ["Summary Alert Totals", "Total Vulnerabilities", "4 Medium/Low Alerts", "0 Medium/Low Alerts", "All security threat findings fully resolved"],
    ]
    t76_tbl = doc.add_table(rows=len(t76_data) + 1, cols=5)
    style_table(t76_tbl, [1.8, 0.9, 1.1, 1.2, 1.5], t76_headers, t76_data)

    # ─────────────────────────────────────────────────────────────────────────────
    # CHAPTER 8: RESULTS AND ANALYSIS
    # ─────────────────────────────────────────────────────────────────────────────
    add_chapter_heading(8, "Results and Analysis")
    add_h2("8.1 CMU Keystroke Dynamics Benchmark Evaluation")
    add_p(
        "The primary biometric verification capabilities of TrustLoop were evaluated on the Carnegie Mellon University (CMU) "
        "Keystroke Dynamics Benchmark [2] across all 51 subjects under the strict Killourhy-Maxion protocol (200 genuine training repetitions, "
        "200 genuine test repetitions, and 250 cross-subject impostor trials per subject, totaling 22,950 individual evaluation trials). "
        "Table 8.1 presents the empirical results comparing TrustLoop's Isolation Forest engine against established baselines."
    )

    t81_headers = ["Model / Algorithm Paradigm", "Evaluated Modality", "User Cohort", "Mean Equal Error Rate (EER)", "Mean ROC AUC", "Algorithmic Classification"]
    t81_data = [
        ["Isolation Forest (TrustLoop Engine)", "Keystroke Dynamics (31 Timing Features)", "51 Subjects", "9.09% (+-6.78%)", "0.9596 (+-0.0477)", "Unsupervised Tree Ensemble"],
        ["Gaussian Mixture Model (GMM)", "Keystroke Dynamics (31 Timing Features)", "51 Subjects", "9.98% (+-6.47%)", "0.9551 (+-0.0422)", "Parametric Probability Density"],
        ["Manhattan Scaled Distance (MSD)", "Keystroke Dynamics (31 Timing Features)", "51 Subjects", "10.88% (+-6.89%)", "0.9435 (+-0.0525)", "Statistical Distance Baseline"],
    ]
    t81_tbl = doc.add_table(rows=len(t81_data) + 1, cols=6)
    style_table(t81_tbl, [1.5, 1.3, 0.7, 1.1, 0.9, 1.0], t81_headers, t81_data)

    add_p(
        "Analysis: The Isolation Forest achieved the lowest Mean EER (9.09%) and highest Mean AUC (0.9596), outperforming both GMM (9.98% EER) "
        "and MSD (10.88% EER). Figure 8.1 displays the multi-panel publication-grade evaluation curves generated from `evaluation_results.png`, "
        "illustrating the ROC curves and score distributions across genuine and impostor trials."
    )

    add_image_figure(os.path.join(ROOT_DIR, "evaluation_results.png"), "Fig 8.1: Comparative ROC Curves across CMU Keystroke Benchmark Models")

    add_h2("8.2 Balabit Mouse Dynamics Challenge Evaluation")
    add_p(
        "Mouse trajectory modeling was evaluated on the Balabit Mouse Dynamics Challenge [5] across 10 remote desktop users. "
        "Features extracted included velocity, acceleration, jerk, angular variations, and curvature. Table 8.2 summarizes the results."
    )

    t82_headers = ["Evaluated Metric", "Empirical Value Observed", "Standard Deviation", "Modality Rationale"]
    t82_data = [
        ["Mean Equal Error Rate (EER)", "34.98%", "+-7.07%", "Mouse trajectories exhibit higher spatial variance than discrete keystrokes"],
        ["Mean Area Under Curve (AUC)", "0.7077", "+-0.0786", "Sufficient for continuous supporting confirmation but not primary solo auth"],
        ["Evaluated Cohort Size", "10 Users", "N/A", "Ground-truth remote desktop challenge public test files"],
        ["Feature Vector Dimension", "12 Kinematic Features", "N/A", "Velocity, acceleration, jerk, angular variations, curvature, path length"],
    ]
    t82_tbl = doc.add_table(rows=len(t82_data) + 1, cols=4)
    style_table(t82_tbl, [1.6, 1.4, 1.2, 2.3], t82_headers, t82_data)

    add_p(
        "Modality Fusion Rationale: The observed mouse EER (34.98%) aligns with published academic literature [4, 5, 6], which demonstrates "
        "that continuous free-form mouse navigation is inherently noisier than structured keystroke dynamics. Consequently, TrustLoop "
        "weights keystroke dynamics as the primary biometric pillar (70% weighting) while using mouse kinematics as a corroborating "
        "heuristic (30% weighting), particularly effective for detecting synthetic automated bots that exhibit robotic zero-curvature paths."
    )

    add_h2("8.3 Attack Simulation Studio Empirical Findings")
    add_p(
        "The automated red-team attack simulator (`attack_simulator.py`) executed three targeted adversarial scenarios against active sessions. "
        "Table 8.3 summarizes the empirical outcomes recorded in `attack_simulation_report.json`."
    )

    t83_headers = ["Attack Vector", "Adversarial Profile & Injected Payload", "Initial Trust", "Post-Attack Trust", "Risk Score", "Status"]
    t83_data = [
        ["Robotic Replay Bot", "Synthetic typing replay: dwell=50ms, flight=100ms, zero variance, straight mouse lines", "100.0", "77.6", "22.4", "DETECTED (Flagged as bot)"],
        ["Impostor Typist", "Hunt-and-peck typing cadence: dwell=420ms, flight=350ms, jerky mouse curvature (7.5)", "100.0", "28.2", "71.8", "DETECTED (Dropped to LOCK)"],
        ["Tor Egress / Ingress", "Session routed through known Tor exit node (185.220.101.5) with anonymous headers", "100.0", "40.0", "60.0", "DETECTED (High severity)"],
    ]
    t83_tbl = doc.add_table(rows=len(t83_data) + 1, cols=6)
    style_table(t83_tbl, [1.2, 2.0, 0.7, 0.8, 0.6, 1.2], t83_headers, t83_data)

    add_h2("8.4 Empirical Latency, Throughput, and Computational Overhead Benchmarks")
    add_p(
        "To measure exact computational overhead, a dedicated benchmark script (`scripts/measure_benchmarks.py`) was executed on standard "
        "testbed hardware across 2,000 empirical iterations per pipeline component. Table 8.4 presents the measured latency and throughput."
    )

    t84_headers = ["Pipeline Component", "Median Latency (p50)", "90th Percentile (p90)", "99th Percentile (p99)", "Measured Throughput", "Methodology"]
    t84_data = [
        ["Trust Score EMA Calculation", "0.0001 ms", "0.0002 ms", "0.0003 ms", "> 9,000,000 ops/s", "5,000 iterations measuring floating-point EMA state update"],
        ["Haversine Impossible Travel", "0.0004 ms", "0.0005 ms", "0.0005 ms", "> 2,000,000 ops/s", "5,000 iterations evaluating great-circle coordinate speed"],
        ["Isolation Forest Inference", "3.6291 ms", "4.6738 ms", "9.2855 ms", "275.6 ops/s", "2,000 decision_function calls on trained 100-tree ensemble"],
        ["Full Biometric Pipeline", "3.5924 ms", "4.7118 ms", "9.1974 ms", "278.4 ops/s", "2,000 iterations: scaling -> inference -> EMA -> state logic"],
        ["Model Training (Cold-Start)", "67.8792 ms", "91.3412 ms", "130.9755 ms", "14.7 models/s", "200 iterations fitting Isolation Forest on 15 baseline batches"],
    ]
    t84_tbl = doc.add_table(rows=len(t84_data) + 1, cols=6)
    style_table(t84_tbl, [1.5, 0.9, 0.9, 0.9, 1.1, 1.2], t84_headers, t84_data)

    add_p(
        "Figure 8.2 illustrates the empirical computational latency distribution across components on a logarithmic scale."
    )
    add_image_figure(os.path.join(OUTPUTS_DIR, "benchmark_latency_chart.png"), "Fig 8.2: Empirical Pipeline Latency and Overhead Distribution (p50 vs p99)")

    add_h2("8.5 Comparison of Empirical Achievements Against Design Milestones")
    add_p(
        "Table 8.5 compares the initial engineering targets established in Chapter 4 against the verified empirical metrics achieved."
    )

    t85_headers = ["Engineering Metric / Parameter", "Design Target", "Achieved Empirical Result", "Validation Status"]
    t85_data = [
        ["CMU Keystroke Mean EER", "< 10.0%", "9.09% (AUC = 0.9596)", "TARGET EXCEEDED"],
        ["Pipeline Inference Overhead", "< 5.0 ms", "3.59 ms (p50 median)", "TARGET EXCEEDED"],
        ["Pipeline Ingestion Throughput", "> 200 ops/sec", "278.4 ops/sec", "TARGET MET"],
        ["Raw Keystroke Character Retention", "0.0% (Zero storage)", "0.0% (Verified via test_privacy.py)", "TARGET MET"],
        ["OWASP ZAP Baseline Security", "0 High/Med/Low alerts", "0 High/Med/Low alerts (Remediated)", "TARGET MET"],
        ["Automated Regression Verification", "100% pass rate", "48 / 48 Tests Passed (26.73s)", "TARGET MET"],
        ["Cold-Start Enrollment Speed", "< 15 interaction bursts", "15 batches (~67.8 ms fit time)", "TARGET MET"],
    ]
    t85_tbl = doc.add_table(rows=len(t85_data) + 1, cols=4)
    style_table(t85_tbl, [1.8, 1.4, 2.0, 1.3], t85_headers, t85_data)

    add_h2("8.6 Critical Discussion and Honest Engineering Boundaries")
    add_p(
        "A rigorous scientific appraisal demands articulating where limitations exist in the current evaluation:"
    )
    add_bullet(
        "While the CMU benchmark (51 subjects) and Balabit challenge (10 users) provide statistically significant foundations, "
        "real-world enterprise environments feature wider human typing variances across thousands of diverse job roles.",
        "1. Academic Benchmark Scale vs. Enterprise Production: "
    )
    add_bullet(
        "Currently, no publicly available academic dataset simultaneously records synchronized keystroke dynamics, mouse kinematics, "
        "and live network packet captures from the same physical typists. The multi-modal fusion engine was therefore evaluated "
        "by combining empirical modality models with simulated interaction workflows.",
        "2. Absence of a Joint Multi-Modal Public Dataset: "
    )
    add_bullet(
        "Human typing rhythms drift naturally across the workday due to physical exhaustion, caffeine consumption, stress, or switching "
        "between an external mechanical keyboard and a laptop chiclet keyboard. Such shifts can induce transient false-positive drift, "
        "underscoring the necessity of TrustLoop's lightweight STEP-UP re-authentication path rather than binary termination.",
        "3. Physiological & Environmental Drift: "
    )

    # ─────────────────────────────────────────────────────────────────────────────
    # CHAPTER 9: CONCLUSION AND FUTURE SCOPE
    # ─────────────────────────────────────────────────────────────────────────────
    add_chapter_heading(9, "Conclusion and Future Scope")
    add_h2("9.1 Summary of Engineered Capabilities")
    add_p(
        "TrustLoop demonstrates that zero-trust identity verification can be extended continuously into the post-login session "
        "lifespan without compromising user privacy or cognitive velocity. By synthesizing micro-dwell and flight keystroke intervals, "
        "cursor kinematics, and network threat telemetry into an unsupervised Isolation Forest ensemble, the system successfully eliminates "
        "the dangerous 'Empty Chair' vulnerability that leaves perimeter-authenticated corporate terminals exposed."
    )

    add_h2("9.2 Human Factors, Usability, and Friction Minimization")
    add_p(
        "By enforcing a graduated three-tier response state machine (`MONITOR` -> `STEP-UP` -> `LOCK`), TrustLoop fundamentally alters the "
        "human experience of enterprise security. Legitimate employees working normally experience zero interference, while anomalous drift "
        "prompts a non-disruptive password re-verification that immediately restores full trust without data loss."
    )

    add_h2("9.3 Strategic Directions for Future Research")
    add_p(
        "Several strategic technical horizons remain for future investigation:"
    )
    add_bullet("Integrating accelerometer, gyroscope, and touchscreen swipe curvature to extend continuous trust to enterprise smartphones and tablets.", "Mobile Sensor Fusion: ")
    add_bullet("Evaluating temporal transformer networks and recurrent architectures for long-range sequence modeling of typist fatigue.", "Deep Sequence Modeling: ")
    add_bullet("Allowing employees in STEP-UP state to satisfy re-authentication via FIDO2 biometric passkeys (TouchID / Windows Hello) in under 500 ms.", "FIDO2 Passkey Integration: ")
    add_bullet("Publishing standardized connectors for enterprise Identity Providers (Okta, Microsoft Entra ID, Ping Identity) to enable automated token revocation.", "Enterprise IdP Webhooks: ")

    add_h2("9.4 Architectural Roadmap and Potential Innovations")
    add_p(
        "Future iterations will explore eBPF (extended Berkeley Packet Filter) kernel-level socket tracking to capture socket round-trip "
        "time directly within the operating system kernel, further reducing userspace latency."
    )

    add_h2("9.5 Concluding Summary")
    add_p(
        "In conclusion, TrustLoop proves that continuous behavioral authentication is practical, privacy-preserving, and computationally "
        "efficient. Achieving a 9.09% EER on the CMU benchmark and sustaining over 278 operations per second, TrustLoop delivers a robust, "
        "verifiable foundation for next-generation zero-trust identity security."
    )

    # ─────────────────────────────────────────────────────────────────────────────
    # CHAPTER 10: VISUAL WALKTHROUGH AND DEMONSTRATIONS
    # ─────────────────────────────────────────────────────────────────────────────
    add_chapter_heading(10, "Visual Output and Demonstrations")
    add_p(
        "This chapter presents the complete visual walkthrough of the TrustLoop platform, documenting every primary interface, "
        "operational state, and security console captured live from the running deployment."
    )

    screenshots = [
        ("01_landing_page.png", "Fig 10.1: TrustLoop Public Landing Page and Zero-Trust Positioning (/)\nShowcases platform value proposition, the 'Story of the Empty Chair', and architectural pillars."),
        ("02_login_portal.png", "Fig 10.2: Role-Based Authentication Gateway with Quick-Fill Credentials (/login)\nFeatures dual employee/admin authentication portals and demo quick-fill convenience credentials."),
        ("03_demo_challenge_page.png", "Fig 10.3: Interactive Guest Behavioral Biometric Challenge Portal (/demo/challenge)\nEnables live hands-on testing of keystroke dynamics without creating permanent corporate user accounts."),
        ("04_admin_overview.png", "Fig 10.4: SOC Administrative Intelligence Command Center Overview (/admin/overview)\nDisplays high-level corporate security KPIs: active sessions, trust distributions, and threat alerts."),
        ("05_attack_simulations.png", "Fig 10.5: Automated Threat Simulation Studio with Live Attack Injector (/admin/simulations)\nInteractive red-team suite simulating robotic bot replays, impostor typing cadences, and Tor egress."),
        ("06_model_evaluation_lab.png", "Fig 10.6: Machine Learning Model Evaluation and Benchmark Laboratory (/admin/evaluation)\nDisplays live empirical ROC curves, Equal Error Rates (EER), and comparative benchmark metrics."),
        ("07_global_network_threat_map.png", "Fig 10.7: Global Geolocation Ingress and Impossible Travel Sensor Grid (/admin/network)\nInteractive world map visualizing active session origins, Tor relays, and impossible travel alerts."),
        ("08_session_detail_explainability.png", "Fig 10.8: Deep Session Inspection with Ranked Feature Explainability (/admin/sessions/1)\nProvides granular session telemetry, real-time trust score timeline, and ranked diagnostic rationales."),
        ("09_soc_audit_log.png", "Fig 10.9: Immutable Security Audit Trail and Real-Time Event Stream (/admin/audit)\nFilterable chronological ledger of security events, state transitions, and administrative overrides."),
        ("10_policy_settings_controls.png", "Fig 10.10: Adaptive Policy Threshold Controls and Corporate Perimeter Rules (/admin/policy)\nEnables SOC administrators to tune graduated response thresholds and configure recognized IP ranges."),
        ("11_employee_directory.png", "Fig 10.11: Enterprise Employee Directory and Credential Lifecycle Management (/admin/employees)\nAdministrative directory for onboarding employees, resetting passwords, and inspecting session counts."),
        ("12_why_trustloop_architecture.png", "Fig 10.12: Technical Architecture and Differentiators Showcase (/admin/why)\nComprehensive architectural reference detailing the seven core differentiators of the TrustLoop platform."),
        ("13_employee_workspace_monitor.png", "Fig 10.13: Monitored Employee Corporate Terminal in Clean MONITOR State (/dashboard/workspace)\nDemonstrates distraction-free workspace with active biometrics hook, privacy badge, and trust meter."),
        ("14_employee_network_status.png", "Fig 10.14: Employee Network Telemetry and Ingress Transparency (/dashboard/network)\nDisplays network connection attributes, ISP reputation, and perimeter recognition to the employee."),
        ("15_employee_alerts.png", "Fig 10.15: Employee Threat Notification Feed and Security History (/dashboard/alerts)\nChronological history of session verification checks, step-up challenges, and re-authentications."),
    ]

    for fname, caption in screenshots:
        fpath = os.path.join(SCREENSHOTS_DIR, fname)
        add_image_figure(fpath, caption, width=Inches(6.2))

    # ─────────────────────────────────────────────────────────────────────────────
    # CHAPTER 11: REFERENCES
    # ─────────────────────────────────────────────────────────────────────────────
    add_chapter_heading(11, "References")
    add_p(
        "All citations conform to the standard IEEE reference format. Every entry corresponds to an active, verified publication, "
        "standard, or scientific repository."
    )

    refs = [
        "[1] F. Monrose and A. Rubin, \"Authentication via keystroke dynamics,\" in Proceedings of the 4th ACM Conference on Computer and Communications Security (CCS '97), Zurich, Switzerland, 1997, pp. 48–56. DOI: 10.1145/266420.266434.",
        "[2] K. S. Killourhy and R. A. Maxion, \"Comparing anomaly-detection algorithms for keystroke dynamics,\" in Proceedings of the 2009 IEEE/IFIP International Conference on Dependable Systems & Networks (DSN 2009), Estoril, Portugal, 2009, pp. 125–134. DOI: 10.1109/DSN.2009.5270346.",
        "[3] F. Bergadano, D. Cavagnino, and S. Crispiano, \"User authentication through keystroke dynamics,\" ACM Transactions on Information and System Security (TISSEC), vol. 5, no. 4, pp. 367–397, Nov. 2002. DOI: 10.1145/581271.581272.",
        "[4] H. Gamboa and A. L. N. Fred, \"A behavioral biometric system based on human-computer interaction,\" in Proceedings of the SPIE Defense and Security Symposium, Biometric Technology for Human Identification, Orlando, FL, 2004, pp. 381–392. DOI: 10.1117/12.543160.",
        "[5] P. Fülöp et al., \"Balabit Mouse Dynamics Challenge Dataset,\" Balabit Security Research, 2016. Available: https://github.com/balabit/Mouse-Dynamics-Challenge [Online; accessed Oct. 2026].",
        "[6] N. Zheng, A. Paloski, and H. Wang, \"An efficient user verification system via mouse movements,\" in Proceedings of the 18th ACM Conference on Computer and Communications Security (CCS '11), Chicago, IL, 2011, pp. 139–150. DOI: 10.1145/2046707.2046725.",
        "[7] F. T. Liu, K. M. Ting, and Z.-H. Zhou, \"Isolation Forest,\" in Proceedings of the 8th IEEE International Conference on Data Mining (ICDM '08), Pisa, Italy, 2008, pp. 413–422. DOI: 10.1109/ICDM.2008.17.",
        "[8] D. A. Reynolds, \"Gaussian Mixture Models,\" Encyclopedia of Biometrics, Springer, Boston, MA, 2009, pp. 659–663. DOI: 10.1007/978-0-387-73003-5_196.",
        "[9] R. Kuntoji, \"Key-stroke dynamics anomaly detection reference implementation,\" GitHub Repository, 2021. Available: https://github.com/kuntojirohan/key-stroke-dynamics [Online; accessed Oct. 2026].",
        "[10] S. Rose, O. Borchert, S. Mitchell, and S. Connelly, \"Zero Trust Architecture,\" NIST Special Publication 800-207, National Institute of Standards and Technology, Gaithersburg, MD, Aug. 2020. DOI: 10.6028/NIST.SP.800-207.",
        "[11] P. A. Grassi, M. E. Garcia, and J. L. Fenton, \"Digital Identity Guidelines: Authentication and Lifecycle Management,\" NIST Special Publication 800-63B, National Institute of Standards and Technology, Gaithersburg, MD, Jun. 2017. DOI: 10.6028/NIST.SP.800-63b.",
        "[12] E. M. Hutchins, M. J. Cloppert, and R. M. Amin, \"Intelligence-driven computer network defense informed by analysis of adversary campaigns and intrusion kill chains,\" Leading Issues in Information Warfare & Security Research, vol. 1, no. 1, pp. 80–106, 2011.",
        "[13] S. M. Lundberg and S.-I. Lee, \"A unified approach to interpreting model predictions,\" in Advances in Neural Information Processing Systems 30 (NeurIPS 2017), Long Beach, CA, 2017, pp. 4765–4774.",
        "[14] M. T. Ribeiro, S. Singh, and C. Guestrin, \"'Why should I trust you?': Explaining the predictions of any classifier,\" in Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (KDD '16), San Francisco, CA, 2016, pp. 1135–1144. DOI: 10.1145/2939672.2939778.",
        "[15] OWASP Foundation, \"OWASP Top 10:2021 - The Ten Most Critical Web Application Security Risks,\" 2021. Available: https://owasp.org/Top10/ [Online; accessed Oct. 2026].",
        "[16] MITRE Corporation, \"MITRE ATT&CK Enterprise Matrix,\" MITRE ATT&CK, 2024. Available: https://attack.mitre.org/ [Online; accessed Oct. 2026].",
        "[17] L. Breiman, \"Random Forests,\" Machine Learning, vol. 45, no. 1, pp. 5–32, Oct. 2001. DOI: 10.1023/A:1010933404324.",
        "[18] F. Pedregosa et al., \"Scikit-learn: Machine learning in Python,\" Journal of Machine Learning Research (JMLR), vol. 12, pp. 2825–2830, Nov. 2011.",
        "[19] S. Tiangolo, \"FastAPI: Modern, fast (high-performance), web framework for building APIs with Python 3.8+,\" 2023. Available: https://fastapi.tiangolo.com/ [Online; accessed Oct. 2026].",
        "[20] Meta Open Source, \"React: A JavaScript library for building user interfaces,\" 2024. Available: https://react.dev/ [Online; accessed Oct. 2026].",
        "[21] OWASP Foundation, \"Zed Attack Proxy (ZAP) Automated Security Scanner,\" 2024. Available: https://www.zaproxy.org/ [Online; accessed Oct. 2026].",
        "[22] C. E. Shannon, \"A Mathematical Theory of Communication,\" Bell System Technical Journal, vol. 27, no. 3, pp. 379–423, Jul. 1948. DOI: 10.1002/j.1538-7305.1948.tb01338.x.",
        "[23] P. Cichonski, T. Millar, T. Grance, and K. Scarfone, \"Computer Security Incident Handling Guide,\" NIST Special Publication 800-61 Revision 2, National Institute of Standards and Technology, Gaithersburg, MD, Aug. 2012. DOI: 10.6028/NIST.SP.800-61r2.",
        "[24] The Tor Project, \"Tor Bulk Exit List and Network Directory,\" 2024. Available: https://check.torproject.org/torbulkexitlist [Online; accessed Oct. 2026].",
        "[25] FIDO Alliance, \"FIDO2: Client to Authenticator Protocol (CTAP) Implementation Specification,\" 2023. Available: https://fidoalliance.org/specs/fido-v2.1-ps-20210615/ [Online; accessed Oct. 2026]."
    ]

    for ref in refs:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.4)
        p.paragraph_format.first_line_indent = Inches(-0.4)
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(ref)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10)

    # Save complete document
    doc.save(DOCX_PATH)
    print(f"Complete TrustLoop Project Report successfully generated at: {DOCX_PATH}")

if __name__ == "__main__":
    build_full_report()
