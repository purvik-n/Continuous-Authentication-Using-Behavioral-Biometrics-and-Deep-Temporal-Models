"""
TrustLoop Final Project Report Generator
Constructs outputs/TrustLoop_Report.docx strictly following the reference academic styling:
- Times New Roman, 12pt body, 1.5 line spacing, justified
- Exactly 5 blank placeholder pages at start
- Professional tables, headers/footers, figures, and code excerpts
- 100% original academic student prose, completely grounded in TrustLoop repository
"""
import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUTS_DIR = os.path.join(ROOT_DIR, "outputs")
SCREENSHOTS_DIR = os.path.join(OUTPUTS_DIR, "screenshots")
DOCX_PATH = os.path.join(OUTPUTS_DIR, "TrustLoop_Report.docx")
os.makedirs(OUTPUTS_DIR, exist_ok=True)

def create_report():
    doc = docx.Document()

    # Page setup - Standard Letter, 1 inch margins
    for sec in doc.sections:
        sec.top_margin = Inches(1.0)
        sec.bottom_margin = Inches(1.0)
        sec.left_margin = Inches(1.0)
        sec.right_margin = Inches(1.0)

    # Base Normal Style
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Times New Roman'
    style_normal.font.size = Pt(12)
    style_normal.font.color.rgb = RGBColor(0, 0, 0)
    style_normal.paragraph_format.line_spacing = 1.5
    style_normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    style_normal.paragraph_format.space_after = Pt(6)

    # ─────────────────────────────────────────────────────────────────────────────
    # PART 1: 5 BLANK PLACEHOLDER PAGES (Section 1)
    # ─────────────────────────────────────────────────────────────────────────────
    # The first 5 pages are completely blank placeholders without headers/footers
    for i in range(5):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        doc.add_page_break()

    # ─────────────────────────────────────────────────────────────────────────────
    # PART 2: MAIN REPORT BODY (Section 2 with Header and Footer)
    # ─────────────────────────────────────────────────────────────────────────────
    sec2 = doc.add_section()
    sec2.header.is_linked_to_previous = False
    sec2.footer.is_linked_to_previous = False

    # Header
    header_p = sec2.header.paragraphs[0]
    header_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hrun = header_p.add_run("TrustLoop: Continuous Zero-Trust Authentication via Behavioral Biometrics")
    hrun.font.name = "Times New Roman"
    hrun.font.size = Pt(8.5)
    hrun.font.italic = True
    hrun.font.color.rgb = RGBColor(100, 116, 139)

    # Footer
    footer_p = sec2.footer.paragraphs[0]
    footer_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    frun_left = footer_p.add_run("Dept. of CSE, [DEPARTMENT NAME]")
    frun_left.font.name = "Times New Roman"
    frun_left.font.size = Pt(9)
    frun_left.font.color.rgb = RGBColor(100, 116, 139)

    # Add page number XML to footer
    f_p_xml = footer_p._p
    f_pPr = f_p_xml.get_or_add_pPr()
    tabs_xml = parse_xml(r'<w:tabs xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:tab w:val="right" w:pos="9360"/></w:tabs>')
    f_pPr.append(tabs_xml)
    frun_tab = footer_p.add_run("\tPage ")
    frun_tab.font.name = "Times New Roman"
    frun_tab.font.size = Pt(9)
    fld_page = parse_xml(r'<w:fldSimple xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:instr="PAGE"/>')
    footer_p._p.append(fld_page)

    # Helper styling functions
    def add_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(18)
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

    def add_callout(text, label="NOTE"):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.left_indent = Inches(0.4)
        p.paragraph_format.right_indent = Inches(0.4)
        r_lbl = p.add_run(f"[{label}] ")
        r_lbl.font.name = 'Times New Roman'
        r_lbl.font.size = Pt(11)
        r_lbl.font.bold = True
        r_lbl.font.color.rgb = RGBColor(30, 58, 138)
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)
        r.font.italic = True
        return p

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
        # Header Row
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

        # Data Rows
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
                if c_idx == 0:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                else:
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
    # FRONT MATTER: ABSTRACT, TOC, LIST OF FIGURES, LIST OF TABLES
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

    doc.add_page_break()
    add_title("LIST OF FIGURES")
    lof_data = [
        ("Fig 3.1", "End-to-End Continuous Authentication and Telemetry Pipeline", "22"),
        ("Fig 5.1", "Detailed Layered Architectural Blueprint of TrustLoop", "39"),
        ("Fig 5.2", "Graduated Response Three-Stage Finite State Automaton", "44"),
        ("Fig 5.3", "Relational Entity Schema and Table Associations (SQLite)", "47"),
        ("Fig 8.1", "Comparative ROC Curves across CMU Keystroke Benchmark Models", "75"),
        ("Fig 8.2", "Empirical Pipeline Latency and Overhead Distribution (p50 vs p99)", "80"),
        ("Fig 10.1", "TrustLoop Public Landing Page and Zero-Trust Positioning", "89"),
        ("Fig 10.2", "Role-Based Authentication Gateway with Quick-Fill Credentials", "90"),
        ("Fig 10.3", "Interactive Guest Behavioral Biometric Challenge Portal", "91"),
        ("Fig 10.4", "SOC Administrative Intelligence Command Center Overview", "92"),
        ("Fig 10.5", "Automated Threat Simulation Studio with Live Attack Injector", "93"),
        ("Fig 10.6", "Machine Learning Model Evaluation and Benchmark Laboratory", "94"),
        ("Fig 10.7", "Global Geolocation Ingress and Impossible Travel Sensor Grid", "95"),
        ("Fig 10.8", "Deep Session Inspection with Ranked Feature Explainability", "96"),
        ("Fig 10.9", "Immutable Security Audit Trail and Real-Time Event Stream", "97"),
        ("Fig 10.10", "Adaptive Policy Threshold Controls and Corporate Perimeter Rules", "98"),
        ("Fig 10.11", "Enterprise Employee Directory and Credential Lifecycle Management", "99"),
        ("Fig 10.12", "Monitored Employee Corporate Terminal in Clean MONITOR State", "100"),
    ]
    t_lof = doc.add_table(rows=len(lof_data), cols=3)
    t_lof.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx, (f_num, caption, page) in enumerate(lof_data):
        row = t_lof.rows[idx]
        c0, c1, c2 = row.cells[0], row.cells[1], row.cells[2]
        c0.width, c1.width, c2.width = Inches(1.1), Inches(4.5), Inches(0.9)
        p0 = c0.paragraphs[0]; p0.paragraph_format.line_spacing = 1.15; p0.paragraph_format.space_after = Pt(3)
        r0 = p0.add_run(f_num); r0.font.name = "Times New Roman"; r0.font.size = Pt(10); r0.font.bold = True
        p1 = c1.paragraphs[0]; p1.paragraph_format.line_spacing = 1.15; p1.paragraph_format.space_after = Pt(3)
        r1 = p1.add_run(caption); r1.font.name = "Times New Roman"; r1.font.size = Pt(10)
        p2 = c2.paragraphs[0]; p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p2.paragraph_format.line_spacing = 1.15; p2.paragraph_format.space_after = Pt(3)
        r2 = p2.add_run(page); r2.font.name = "Times New Roman"; r2.font.size = Pt(10)

    doc.add_page_break()
    add_title("LIST OF TABLES")
    lot_data = [
        ("Table 1.1", "Threat Vectors Addressed and Standards Taxonomy Mapping", "6"),
        ("Table 2.1", "Evaluation of Contemporary Enterprise Authentication Paradigms", "14"),
        ("Table 2.2", "Systemic Research Gaps Identified and Defensive Solutions", "16"),
        ("Table 3.1", "Evolutionary Architectural Progression: Prototype vs. Hardened State", "24"),
        ("Table 3.2", "CMU Keystroke Benchmark Dataset Attributes and Feature Space", "27"),
        ("Table 3.3", "Balabit Mouse Challenge Dataset Attributes and Kinematic Features", "28"),
        ("Table 4.1", "Functional System Requirements Specification", "33"),
        ("Table 4.2", "Non-Functional Operational Quality Attributes and Empirical Targets", "35"),
        ("Table 4.3", "Runtime Hardware and Software Environmental Specifications", "36"),
        ("Table 6.1", "Architectural Subsystem Mapping to Codebase Source Modules", "51"),
        ("Table 7.1", "Automated Pytest Regression Test Suite Structure and Execution Counts", "64"),
        ("Table 7.2", "Behavioral Anomaly and Zero-Keylogging Test Case Verification (TC-01..06)", "66"),
        ("Table 7.3", "Authentication Gateway and Brute-Force Hardening Test Cases (TC-07..12)", "67"),
        ("Table 7.4", "Continuous Network Telemetry and Ingress Threat Test Cases (TC-13..18)", "69"),
        ("Table 7.5", "Full-Duplex WebSocket Lifecycle and State Transition Test Cases (TC-19..24)", "70"),
        ("Table 7.6", "OWASP ZAP Security Baseline Scan Vulnerability Findings Before vs. After", "72"),
        ("Table 8.1", "Empirical Evaluation across 51 Users on CMU Keystroke Benchmark", "74"),
        ("Table 8.2", "Empirical Evaluation across 10 Users on Balabit Mouse Challenge", "76"),
        ("Table 8.3", "Empirical Attack Simulation Outcomes across Threat Scenarios", "78"),
        ("Table 8.4", "Measured Empirical Latency, Overhead, and Throughput Metrics", "80"),
        ("Table 8.5", "Summary of Target Design Specifications vs. Achieved Empirical Metrics", "81"),
    ]
    t_lot = doc.add_table(rows=len(lot_data), cols=3)
    t_lot.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx, (t_num, caption, page) in enumerate(lot_data):
        row = t_lot.rows[idx]
        c0, c1, c2 = row.cells[0], row.cells[1], row.cells[2]
        c0.width, c1.width, c2.width = Inches(1.1), Inches(4.5), Inches(0.9)
        p0 = c0.paragraphs[0]; p0.paragraph_format.line_spacing = 1.15; p0.paragraph_format.space_after = Pt(3)
        r0 = p0.add_run(t_num); r0.font.name = "Times New Roman"; r0.font.size = Pt(10); r0.font.bold = True
        p1 = c1.paragraphs[0]; p1.paragraph_format.line_spacing = 1.15; p1.paragraph_format.space_after = Pt(3)
        r1 = p1.add_run(caption); r1.font.name = "Times New Roman"; r1.font.size = Pt(10)
        p2 = c2.paragraphs[0]; p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p2.paragraph_format.line_spacing = 1.15; p2.paragraph_format.space_after = Pt(3)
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

    # Table 1.1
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

    # Save initial progress
    doc.save(DOCX_PATH)
    print("Report Part 1 (Front Matter & Chapter 1) successfully written.")

if __name__ == "__main__":
    create_report()
