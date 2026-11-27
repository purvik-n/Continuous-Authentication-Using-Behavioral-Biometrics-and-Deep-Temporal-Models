import React from 'react';
import { 
  ShieldCheck, AlertTriangle, Cpu, EyeOff, Layers, Activity, 
  Lock, ArrowRight, CheckCircle2, XCircle, Minus, Sparkles, Scale, Server
} from 'lucide-react';

export default function WhyTrustLoop() {
  return (
    <div style={{ maxWidth: '1280px', margin: '0 auto', display: 'flex', flexDirection: 'column', gap: '32px' }}>
      
      {/* Hero Header */}
      <div style={{ 
        background: 'linear-gradient(135deg, rgba(30, 41, 59, 0.7) 0%, rgba(15, 23, 42, 0.9) 100%)',
        border: '1px solid rgba(56, 189, 248, 0.2)',
        borderRadius: '16px',
        padding: '36px',
        position: 'relative',
        overflow: 'hidden'
      }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '12px' }}>
          <span style={{ 
            background: 'rgba(56, 189, 248, 0.15)', 
            color: '#38bdf8', 
            padding: '4px 12px', 
            borderRadius: '999px', 
            fontSize: '12px', 
            fontWeight: '600',
            textTransform: 'uppercase',
            letterSpacing: '0.05em'
          }}>
            Architecture & Philosophy
          </span>
          <span style={{ color: 'var(--text-tertiary)', fontSize: '13px' }}>Continuous Zero-Trust Authentication</span>
        </div>
        <h1 className="display-font" style={{ fontSize: '32px', fontWeight: '700', color: 'var(--text-primary)', marginBottom: '12px' }}>
          Why TrustLoop?
        </h1>
        <p style={{ fontSize: '16px', color: 'var(--text-secondary)', maxWidth: '840px', lineHeight: '1.6' }}>
          Every modern security system verifies who you are at the front door. None of them verify who is sitting in the chair 10 minutes later. TrustLoop bridges this critical security gap by transforming post-login interaction dynamics into an unbroken chain of trust.
        </p>
      </div>

      {/* 1. The Core Problem */}
      <div style={{
        background: 'var(--bg-surface)',
        border: '1px solid var(--border-subtle)',
        borderRadius: '12px',
        padding: '28px'
      }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '16px' }}>
          <AlertTriangle color="#f59e0b" size={24} />
          <h2 style={{ fontSize: '20px', fontWeight: '600', color: 'var(--text-primary)' }}>
            The Fundamental Flaw: Authentication Happens Only at Login
          </h2>
        </div>
        
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', gap: '20px', marginTop: '16px' }}>
          <div style={{ background: 'rgba(15, 23, 42, 0.6)', padding: '20px', borderRadius: '8px', border: '1px solid var(--border-subtle)' }}>
            <h3 style={{ fontSize: '15px', fontWeight: '600', color: '#f87171', marginBottom: '8px' }}>
              The Long-Lived Token Blindspot
            </h3>
            <p style={{ fontSize: '14px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
              After completing password and MFA prompts, the enterprise issues an 8-to-24 hour session token. If infostealer malware, session-hijacking adversaries, or cookie-theft tools hijack this token, traditional IAM is blind until expiration.
            </p>
          </div>

          <div style={{ background: 'rgba(15, 23, 42, 0.6)', padding: '20px', borderRadius: '8px', border: '1px solid var(--border-subtle)' }}>
            <h3 style={{ fontSize: '15px', fontWeight: '600', color: '#f59e0b', marginBottom: '8px' }}>
              Credential Sharing & Insider Farming
            </h3>
            <p style={{ fontSize: '14px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
              Employees frequently share passwords or MFA codes with contractors or colleagues. Static authentication cannot distinguish between the authorized employee and another person using legitimate credentials.
            </p>
          </div>

          <div style={{ background: 'rgba(15, 23, 42, 0.6)', padding: '20px', borderRadius: '8px', border: '1px solid var(--border-subtle)' }}>
            <h3 style={{ fontSize: '15px', fontWeight: '600', color: '#38bdf8', marginBottom: '8px' }}>
              Passive Continuous Defense
            </h3>
            <p style={{ fontSize: '14px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
              Prompting employees for 2FA every 10 minutes destroys productivity. TrustLoop continuously calculates trust in the background with zero user friction, intervening only when behavioral anomalies occur.
            </p>
          </div>
        </div>
      </div>

      {/* 2. How It Works in 4 Steps */}
      <div style={{
        background: 'var(--bg-surface)',
        border: '1px solid var(--border-subtle)',
        borderRadius: '12px',
        padding: '28px'
      }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '20px' }}>
          <Cpu color="var(--accent-primary)" size={24} />
          <h2 style={{ fontSize: '20px', fontWeight: '600', color: 'var(--text-primary)' }}>
            How It Works in 4 Steps
          </h2>
        </div>

        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', gap: '16px' }}>
          <div style={{ background: 'rgba(30, 41, 59, 0.5)', padding: '20px', borderRadius: '8px', borderLeft: '4px solid #38bdf8' }}>
            <div style={{ color: '#38bdf8', fontSize: '12px', fontWeight: '700', marginBottom: '6px' }}>STEP 01</div>
            <h4 style={{ fontSize: '16px', fontWeight: '600', color: 'var(--text-primary)', marginBottom: '8px' }}>Silent Capture</h4>
            <p style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
              High-resolution client hooks measure micro-dwell times (key press to release), flight times (between keys), cursor velocity, and RTT packet latency.
            </p>
          </div>

          <div style={{ background: 'rgba(30, 41, 59, 0.5)', padding: '20px', borderRadius: '8px', borderLeft: '4px solid #818cf8' }}>
            <div style={{ color: '#818cf8', fontSize: '12px', fontWeight: '700', marginBottom: '6px' }}>STEP 02</div>
            <h4 style={{ fontSize: '16px', fontWeight: '600', color: 'var(--text-primary)', marginBottom: '8px' }}>Privacy Vectorization</h4>
            <p style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
              Zero characters or text content are captured. Telemetry converts solely into non-invertible statistical distributions and timing histograms before leaving the browser.
            </p>
          </div>

          <div style={{ background: 'rgba(30, 41, 59, 0.5)', padding: '20px', borderRadius: '8px', borderLeft: '4px solid #c084fc' }}>
            <div style={{ color: '#c084fc', fontSize: '12px', fontWeight: '700', marginBottom: '6px' }}>STEP 03</div>
            <h4 style={{ fontSize: '16px', fontWeight: '600', color: 'var(--text-primary)', marginBottom: '8px' }}>Multi-Modal Scoring</h4>
            <p style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
              An ensemble of Isolation Forest, Manhattan Scaled Distance, and Gaussian Mixture Models evaluates live input against the enrolled user baseline every interaction burst.
            </p>
          </div>

          <div style={{ background: 'rgba(30, 41, 59, 0.5)', padding: '20px', borderRadius: '8px', borderLeft: '4px solid #4ade80' }}>
            <div style={{ color: '#4ade80', fontSize: '12px', fontWeight: '700', marginBottom: '6px' }}>STEP 04</div>
            <h4 style={{ fontSize: '16px', fontWeight: '600', color: 'var(--text-primary)', marginBottom: '8px' }}>Graduated Response</h4>
            <p style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
              Sessions transition seamlessly between MONITOR (healthy), STEP-UP (challenge re-authentication), and LOCK (quarantine) states with full audit logging.
            </p>
          </div>
        </div>
      </div>

      {/* 3. Honest Comparison Table */}
      <div style={{
        background: 'var(--bg-surface)',
        border: '1px solid var(--border-subtle)',
        borderRadius: '12px',
        padding: '28px'
      }}>
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '16px', flexWrap: 'wrap', gap: '8px' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
            <Scale color="#38bdf8" size={24} />
            <h2 style={{ fontSize: '20px', fontWeight: '600', color: 'var(--text-primary)' }}>
              Honest Architecture Comparison
            </h2>
          </div>
          <span style={{ fontSize: '12px', color: 'var(--text-tertiary)', background: 'rgba(255,255,255,0.05)', padding: '4px 10px', borderRadius: '4px' }}>
            Transparent assessment of state-of-the-art tools
          </span>
        </div>

        <div style={{ overflowX: 'auto' }}>
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: '13px' }}>
            <thead>
              <tr style={{ borderBottom: '1px solid var(--border-subtle)', color: 'var(--text-tertiary)' }}>
                <th style={{ padding: '12px 16px' }}>Security & Operational Dimension</th>
                <th style={{ padding: '12px 16px' }}>Password-Only</th>
                <th style={{ padding: '12px 16px' }}>MFA / FIDO2 Only</th>
                <th style={{ padding: '12px 16px' }}>Commercial Suites (BioCatch)</th>
                <th style={{ padding: '12px 16px', background: 'rgba(56, 189, 248, 0.08)', color: '#38bdf8' }}>TrustLoop Open-Core</th>
              </tr>
            </thead>
            <tbody>
              <tr style={{ borderBottom: '1px solid var(--border-subtle)' }}>
                <td style={{ padding: '12px 16px', fontWeight: '600', color: 'var(--text-primary)' }}>Continuous Post-Login Verification</td>
                <td style={{ padding: '12px 16px', color: '#f87171' }}><XCircle size={16} /> No (Only at login)</td>
                <td style={{ padding: '12px 16px', color: '#f87171' }}><XCircle size={16} /> No (Only at login)</td>
                <td style={{ padding: '12px 16px', color: '#4ade80' }}><CheckCircle2 size={16} /> Yes (Proprietary cloud)</td>
                <td style={{ padding: '12px 16px', color: '#4ade80', background: 'rgba(56, 189, 248, 0.04)', fontWeight: '600' }}><CheckCircle2 size={16} /> Yes (Real-time WebSocket)</td>
              </tr>
              <tr style={{ borderBottom: '1px solid var(--border-subtle)' }}>
                <td style={{ padding: '12px 16px', fontWeight: '600', color: 'var(--text-primary)' }}>Session Hijacking / Cookie Theft Defense</td>
                <td style={{ padding: '12px 16px', color: '#f87171' }}><XCircle size={16} /> Vulnerable</td>
                <td style={{ padding: '12px 16px', color: '#f87171' }}><XCircle size={16} /> Vulnerable (Bypassed)</td>
                <td style={{ padding: '12px 16px', color: '#4ade80' }}><CheckCircle2 size={16} /> Strong</td>
                <td style={{ padding: '12px 16px', color: '#4ade80', background: 'rgba(56, 189, 248, 0.04)', fontWeight: '600' }}><CheckCircle2 size={16} /> Strong (Biometric mismatch)</td>
              </tr>
              <tr style={{ borderBottom: '1px solid var(--border-subtle)' }}>
                <td style={{ padding: '12px 16px', fontWeight: '600', color: 'var(--text-primary)' }}>Bot Replay & Macro Detection</td>
                <td style={{ padding: '12px 16px', color: '#f87171' }}><XCircle size={16} /> None</td>
                <td style={{ padding: '12px 16px', color: '#fbbf24' }}><Minus size={16} /> Partial (Captcha required)</td>
                <td style={{ padding: '12px 16px', color: '#4ade80' }}><CheckCircle2 size={16} /> Excellent</td>
                <td style={{ padding: '12px 16px', color: '#4ade80', background: 'rgba(56, 189, 248, 0.04)', fontWeight: '600' }}><CheckCircle2 size={16} /> Excellent (Zero-variance flag)</td>
              </tr>
              <tr style={{ borderBottom: '1px solid var(--border-subtle)' }}>
                <td style={{ padding: '12px 16px', fontWeight: '600', color: 'var(--text-primary)' }}>Travel Velocity & Proxy Egress Checks</td>
                <td style={{ padding: '12px 16px', color: '#f87171' }}><XCircle size={16} /> None</td>
                <td style={{ padding: '12px 16px', color: '#fbbf24' }}><Minus size={16} /> Country check at login</td>
                <td style={{ padding: '12px 16px', color: '#4ade80' }}><CheckCircle2 size={16} /> Global CDN threat feeds</td>
                <td style={{ padding: '12px 16px', color: '#4ade80', background: 'rgba(56, 189, 248, 0.04)', fontWeight: '600' }}><CheckCircle2 size={16} /> Haversine & Tor/VPN scan</td>
              </tr>
              <tr style={{ borderBottom: '1px solid var(--border-subtle)' }}>
                <td style={{ padding: '12px 16px', fontWeight: '600', color: 'var(--text-primary)' }}>Privacy Guarantees (Zero Keylogging)</td>
                <td style={{ padding: '12px 16px', color: '#4ade80' }}><CheckCircle2 size={16} /> N/A</td>
                <td style={{ padding: '12px 16px', color: '#4ade80' }}><CheckCircle2 size={16} /> N/A</td>
                <td style={{ padding: '12px 16px', color: '#fbbf24' }}><Minus size={16} /> Proprietary black-box</td>
                <td style={{ padding: '12px 16px', color: '#4ade80', background: 'rgba(56, 189, 248, 0.04)', fontWeight: '600' }}><CheckCircle2 size={16} /> Mathematically proven test</td>
              </tr>
              <tr style={{ borderBottom: '1px solid var(--border-subtle)' }}>
                <td style={{ padding: '12px 16px', fontWeight: '600', color: 'var(--text-primary)' }}>100% Self-Hostable / Air-Gapped</td>
                <td style={{ padding: '12px 16px', color: '#4ade80' }}><CheckCircle2 size={16} /> Yes</td>
                <td style={{ padding: '12px 16px', color: '#fbbf24' }}><Minus size={16} /> Depends on IdP</td>
                <td style={{ padding: '12px 16px', color: '#f87171' }}><XCircle size={16} /> SaaS vendor lock-in</td>
                <td style={{ padding: '12px 16px', color: '#4ade80', background: 'rgba(56, 189, 248, 0.04)', fontWeight: '600' }}><CheckCircle2 size={16} /> Yes (Zero external calls)</td>
              </tr>
              <tr>
                <td style={{ padding: '12px 16px', fontWeight: '600', color: 'var(--text-primary)' }}>Mobile Touch Sensor Fusion</td>
                <td style={{ padding: '12px 16px', color: '#f87171' }}><XCircle size={16} /> No</td>
                <td style={{ padding: '12px 16px', color: '#f87171' }}><XCircle size={16} /> No</td>
                <td style={{ padding: '12px 16px', color: '#4ade80' }}><CheckCircle2 size={16} /> Yes (Gyro, Pressure)</td>
                <td style={{ padding: '12px 16px', color: '#fbbf24', background: 'rgba(56, 189, 248, 0.04)' }}><Minus size={16} /> Desktop Web Focus*</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div style={{ marginTop: '16px', padding: '14px', borderRadius: '6px', background: 'rgba(245, 158, 11, 0.1)', border: '1px solid rgba(245, 158, 11, 0.3)' }}>
          <p style={{ fontSize: '13px', color: '#fcd34d', margin: 0, lineHeight: '1.5' }}>
            <strong>*Honest Disclosure where TrustLoop is Weaker:</strong> Commercial platforms (such as BioCatch or BehavioSec) possess multi-billion identity threat lakes and native mobile SDKs supporting gyroscope, accelerometer, and touch-surface pressure. TrustLoop is engineered as an open, auditable, self-hostable core specifically optimized for desktop enterprise web workflows (keystroke dynamics + cursor kinematics + network velocity).
          </p>
        </div>
      </div>

      {/* 4. The Seven Differentiators */}
      <div style={{
        background: 'var(--bg-surface)',
        border: '1px solid var(--border-subtle)',
        borderRadius: '12px',
        padding: '28px'
      }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '24px' }}>
          <Sparkles color="#38bdf8" size={24} />
          <h2 style={{ fontSize: '20px', fontWeight: '600', color: 'var(--text-primary)' }}>
            The Seven TrustLoop Differentiators
          </h2>
        </div>

        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(320px, 1fr))', gap: '20px' }}>
          
          <div style={{ background: 'rgba(15, 23, 42, 0.5)', padding: '20px', borderRadius: '8px', border: '1px solid var(--border-subtle)' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '8px' }}>
              <span style={{ background: '#38bdf8', color: '#0f172a', width: '22px', height: '22px', borderRadius: '50%', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '12px', fontWeight: '700' }}>1</span>
              <h3 style={{ fontSize: '16px', fontWeight: '600', color: 'var(--text-primary)' }}>Fused Trust Score</h3>
            </div>
            <p style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
              Unifies keystroke dynamics (dwell/flight), mouse kinematics (velocity, curvature, jerk), and continuous network health into a single unified trust score (0–100) with exponential temporal smoothing.
            </p>
          </div>

          <div style={{ background: 'rgba(15, 23, 42, 0.5)', padding: '20px', borderRadius: '8px', border: '1px solid var(--border-subtle)' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '8px' }}>
              <span style={{ background: '#38bdf8', color: '#0f172a', width: '22px', height: '22px', borderRadius: '50%', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '12px', fontWeight: '700' }}>2</span>
              <h3 style={{ fontSize: '16px', fontWeight: '600', color: 'var(--text-primary)' }}>Explainable Flags</h3>
            </div>
            <p style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
              Replaces black-box risk numbers with human-readable, ranked diagnostic reasons: <em>"Typing 2.3x slower than baseline dwell"</em> or <em>"Mouse path exhibits robotic linearity"</em>.
            </p>
          </div>

          <div style={{ background: 'rgba(15, 23, 42, 0.5)', padding: '20px', borderRadius: '8px', border: '1px solid var(--border-subtle)' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '8px' }}>
              <span style={{ background: '#38bdf8', color: '#0f172a', width: '22px', height: '22px', borderRadius: '50%', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '12px', fontWeight: '700' }}>3</span>
              <h3 style={{ fontSize: '16px', fontWeight: '600', color: 'var(--text-primary)' }}>Graduated Response</h3>
            </div>
            <p style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
              Eliminates binary lockouts. Suspicious drift enters <code>STEP-UP</code> state requiring a password re-entry challenge. Critical violations enter <code>LOCK</code> state, preserving employee flow.
            </p>
          </div>

          <div style={{ background: 'rgba(15, 23, 42, 0.5)', padding: '20px', borderRadius: '8px', border: '1px solid var(--border-subtle)' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '8px' }}>
              <span style={{ background: '#38bdf8', color: '#0f172a', width: '22px', height: '22px', borderRadius: '50%', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '12px', fontWeight: '700' }}>4</span>
              <h3 style={{ fontSize: '16px', fontWeight: '600', color: 'var(--text-primary)' }}>Privacy-First Architecture</h3>
            </div>
            <p style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
              Guaranteed by automated pytest tests: no typed characters, ASCII codes, or text content ever enter the database. Only duration distributions and geometric curvatures are processed.
            </p>
          </div>

          <div style={{ background: 'rgba(15, 23, 42, 0.5)', padding: '20px', borderRadius: '8px', border: '1px solid var(--border-subtle)' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '8px' }}>
              <span style={{ background: '#38bdf8', color: '#0f172a', width: '22px', height: '22px', borderRadius: '50%', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '12px', fontWeight: '700' }}>5</span>
              <h3 style={{ fontSize: '16px', fontWeight: '600', color: 'var(--text-primary)' }}>Transparent Metrics</h3>
            </div>
            <p style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
              Evaluated on the academic 51-subject CMU Keystroke Benchmark (Killourhy & Maxion, 2009) achieving <strong>9.09% EER</strong> and <strong>0.9596 AUC</strong>, and Balabit Mouse Dynamics Challenge (<strong>0.7077 AUC</strong>).
            </p>
          </div>

          <div style={{ background: 'rgba(15, 23, 42, 0.5)', padding: '20px', borderRadius: '8px', border: '1px solid var(--border-subtle)' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '8px' }}>
              <span style={{ background: '#38bdf8', color: '#0f172a', width: '22px', height: '22px', borderRadius: '50%', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '12px', fontWeight: '700' }}>6</span>
              <h3 style={{ fontSize: '16px', fontWeight: '600', color: 'var(--text-primary)' }}>100% Self-Hostable</h3>
            </div>
            <p style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
              Zero external dependencies or SaaS phone-homes. Fully operational in isolated VPCs, air-gapped on-premise datacenters, or sovereign cloud environments.
            </p>
          </div>

          <div style={{ background: 'rgba(15, 23, 42, 0.5)', padding: '20px', borderRadius: '8px', border: '1px solid var(--border-subtle)' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '8px' }}>
              <span style={{ background: '#38bdf8', color: '#0f172a', width: '22px', height: '22px', borderRadius: '50%', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '12px', fontWeight: '700' }}>7</span>
              <h3 style={{ fontSize: '16px', fontWeight: '600', color: 'var(--text-primary)' }}>Tested Like Production Software</h3>
            </div>
            <p style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
              Rigorous test suite (42 automated pytest tests) covering API RBAC, anomaly scoring, brute-force lockout, privacy invariants, and OWASP ZAP baseline security scans.
            </p>
          </div>

        </div>
      </div>

    </div>
  );
}
