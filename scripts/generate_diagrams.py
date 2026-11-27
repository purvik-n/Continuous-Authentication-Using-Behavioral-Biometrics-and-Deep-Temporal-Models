"""
Generates clean publication-grade architecture, data-flow, state machine,
and latency benchmark charts for TrustLoop report.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "outputs")
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial"]

def generate_architecture_diagram():
    fig, ax = plt.subplots(figsize=(12, 7), dpi=300)
    ax.set_facecolor("#0a0f1d")
    fig.patch.set_facecolor("#0a0f1d")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.axis("off")

    def draw_box(x, y, w, h, title, subtitle, color, edgecolor):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1,rounding_size=0.15",
                                      facecolor=color, edgecolor=edgecolor, linewidth=1.5)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h*0.65, title, color="white", fontsize=10, fontweight="bold", ha="center", va="center")
        ax.text(x + w/2, y + h*0.32, subtitle, color="#94a3b8", fontsize=7.5, ha="center", va="center")

    # Ingestion Layer
    draw_box(0.6, 4.8, 3.2, 1.6, "1. Client Telemetry Capture", "React Biometric Hooks (useBiometrics)\nZero-Keylogging Privacy Vectorizer", "#131b2e", "#38bdf8")
    
    # WebSocket Gateway
    draw_box(4.4, 4.8, 3.2, 1.6, "2. Full-Duplex Gateway", "FastAPI Asynchronous Gateway\n/ws/session/{id} Protocol", "#131b2e", "#818cf8")

    # Anomaly Ensemble
    draw_box(8.2, 4.8, 3.2, 1.6, "3. Anomaly Ensemble", "Isolation Forest (Unsupervised Trees)\nGMM & Manhattan Scaled Baselines", "#131b2e", "#c084fc")

    # Network Monitor
    draw_box(0.6, 2.2, 3.2, 1.6, "4. Network Watcher", "Haversine Impossible Travel (>900 km/h)\nTor Exit Relay & RTT Jitter Tracker", "#131b2e", "#f43f5e")

    # Trust Fusion Engine
    draw_box(4.4, 2.2, 3.2, 1.6, "5. Temporal Trust Engine", "Exponential Moving Average (EMA)\nAsymmetric Drift Penalty Scaling", "#131b2e", "#10b981")

    # Graduated State Machine
    draw_box(8.2, 2.2, 3.2, 1.6, "6. Graduated Enforcement", "MONITOR (>=75) | STEP-UP (50-74)\nLOCK (<50) Quarantine State", "#131b2e", "#f59e0b")

    # Storage & SOC
    draw_box(2.5, 0.3, 3.2, 1.3, "7. Immutable Persistence", "SQLite Session & NetworkEvent Store\nStrict Cryptographic Audit Trail", "#131b2e", "#64748b")
    draw_box(6.3, 0.3, 3.2, 1.3, "8. Real-Time SOC Console", "Ranked Explainability Diagnostics\nAttack Simulation Studio & Metrics", "#131b2e", "#38bdf8")

    # Draw Arrows
    def draw_arrow(x1, y1, x2, y2, color="#64748b"):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", color=color, lw=1.5, shrinkA=5, shrinkB=5))

    draw_arrow(3.8, 5.6, 4.4, 5.6, "#38bdf8")
    draw_arrow(7.6, 5.6, 8.2, 5.6, "#818cf8")
    draw_arrow(9.8, 4.8, 9.8, 3.8, "#c084fc")
    draw_arrow(8.2, 3.0, 7.6, 3.0, "#10b981")
    draw_arrow(2.2, 3.8, 2.2, 4.8, "#f43f5e")
    draw_arrow(3.8, 3.0, 4.4, 3.0, "#f43f5e")
    draw_arrow(6.0, 2.2, 4.1, 1.6, "#10b981")
    draw_arrow(6.0, 2.2, 7.9, 1.6, "#10b981")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "architecture_diagram.png"), dpi=300, facecolor="#0a0f1d")
    plt.close()
    print("Architecture diagram generated.")

def generate_state_machine_diagram():
    fig, ax = plt.subplots(figsize=(10, 4.5), dpi=300)
    ax.set_facecolor("#0a0f1d")
    fig.patch.set_facecolor("#0a0f1d")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.5)
    ax.axis("off")

    def draw_state(x, y, r, title, subtitle, color, border):
        circle = patches.FancyBboxPatch((x-1.3, y-0.8), 2.6, 1.6, boxstyle="round,pad=0.1,rounding_size=0.2",
                                        facecolor=color, edgecolor=border, linewidth=2.0)
        ax.add_patch(circle)
        ax.text(x, y+0.25, title, color="white", fontsize=11, fontweight="bold", ha="center")
        ax.text(x, y-0.25, subtitle, color="#cbd5e1", fontsize=8.5, ha="center")

    draw_state(2.0, 2.25, 1.0, "STATE: MONITOR", "Trust Score >= 75%\nSilent Continuous Eval", "#064e3b", "#10b981")
    draw_state(5.0, 2.25, 1.0, "STATE: STEP-UP", "50% <= Trust < 75%\nPassword Re-Entry Modal", "#78350f", "#f59e0b")
    draw_state(8.0, 2.25, 1.0, "STATE: LOCK", "Trust Score < 50%\nWorkstation Quarantine", "#881337", "#f43f5e")

    # Forward Transitions
    ax.annotate("", xy=(3.7, 2.6), xytext=(3.3, 2.6),
                arrowprops=dict(arrowstyle="->", color="#f59e0b", lw=2, shrinkA=0, shrinkB=0))
    ax.text(3.5, 2.85, "Anomaly Drift", color="#f59e0b", fontsize=7.5, ha="center")

    ax.annotate("", xy=(6.7, 2.6), xytext=(6.3, 2.6),
                arrowprops=dict(arrowstyle="->", color="#f43f5e", lw=2, shrinkA=0, shrinkB=0))
    ax.text(6.5, 2.85, "Severe Risk / Bot", color="#f43f5e", fontsize=7.5, ha="center")

    # Recovery Transitions
    ax.annotate("", xy=(3.3, 1.9), xytext=(3.7, 1.9),
                arrowprops=dict(arrowstyle="->", color="#10b981", lw=2, shrinkA=0, shrinkB=0))
    ax.text(3.5, 1.55, "Verified Password", color="#10b981", fontsize=7.5, ha="center")

    ax.annotate("", xy=(2.0, 3.2), xytext=(8.0, 3.2),
                arrowprops=dict(arrowstyle="->", color="#38bdf8", lw=1.5, connectionstyle="arc3,rad=-0.25"))
    ax.text(5.0, 4.0, "Admin Security Clearance & Unlock", color="#38bdf8", fontsize=8, ha="center")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "graduated_state_flow.png"), dpi=300, facecolor="#0a0f1d")
    plt.close()
    print("State machine diagram generated.")

def generate_latency_chart():
    fig, ax = plt.subplots(figsize=(9, 4.5), dpi=300)
    ax.set_facecolor("#0a0f1d")
    fig.patch.set_facecolor("#0a0f1d")

    components = [
        "Trust EMA Calculation",
        "Haversine Impossible Travel",
        "Full Biometric Pipeline",
        "Isolation Forest Inference",
        "Model Training (Cold-Start)"
    ]
    p50_times = [0.0001, 0.0004, 3.592, 3.629, 67.879]
    p99_times = [0.0003, 0.0005, 9.197, 9.285, 130.975]

    y_pos = range(len(components))
    width = 0.35

    rects1 = ax.barh([p - width/2 for p in y_pos], p50_times, width, label="Median p50 Latency (ms)", color="#38bdf8")
    rects2 = ax.barh([p + width/2 for p in y_pos], p99_times, width, label="99th Percentile p99 (ms)", color="#f43f5e")

    ax.set_xscale("log")
    ax.set_yticks(y_pos)
    ax.set_yticklabels(components, color="white", fontsize=9)
    ax.set_xlabel("Latency in Milliseconds (Log Scale)", color="#94a3b8", fontsize=10)
    ax.set_title("Empirical Computational Overhead by Pipeline Component (2,000 Iterations)", color="white", fontsize=11, fontweight="bold", pad=12)
    ax.tick_params(colors="#94a3b8")
    for spine in ax.spines.values():
        spine.set_color("#334155")
    ax.legend(facecolor="#1e293b", edgecolor="#334155", labelcolor="white", fontsize=8.5)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "benchmark_latency_chart.png"), dpi=300, facecolor="#0a0f1d")
    plt.close()
    print("Latency chart generated.")

if __name__ == "__main__":
    generate_architecture_diagram()
    generate_state_machine_diagram()
    generate_latency_chart()
