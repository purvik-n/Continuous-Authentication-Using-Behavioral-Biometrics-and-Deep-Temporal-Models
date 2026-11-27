import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { 
  ShieldCheck, Fingerprint, Activity, Lock, Users, Zap, 
  ArrowRight, Sparkles, Eye, HelpCircle, RotateCcw, 
  Bot, AlertTriangle, CheckCircle2, ShieldAlert, Cpu, 
  Network, Code, Play, RefreshCw 
} from 'lucide-react';
import { API_BASE_URL } from '../../config';
import { Button } from '../../components/common';
import GlossaryTooltip from '../../components/GlossaryTooltip';
import PrivacyProofModal from '../../components/PrivacyProofModal';
import ExpoHelpModal from '../../components/ExpoHelpModal';
import KioskBar from '../../components/KioskBar';

export default function DemoLanding() {
  const navigate = useNavigate();

  const [loadingAutoLogin, setLoadingAutoLogin] = useState<boolean>(false);
  const [loadingAdminLogin, setLoadingAdminLogin] = useState<boolean>(false);
  const [showTechDetails, setShowTechDetails] = useState<boolean>(false);
  const [activeExplainerStep, setActiveExplainerStep] = useState<number>(1);
  const [privacyOpen, setPrivacyOpen] = useState<boolean>(false);
  const [helpOpen, setHelpOpen] = useState<boolean>(false);

  // Auto-cycle through the 3-step animated explainer every 3.5 seconds
  useEffect(() => {
    const timer = setInterval(() => {
      setActiveExplainerStep((prev) => (prev % 3) + 1);
    }, 3800);
    return () => clearInterval(timer);
  }, []);

  // One-click Start Demo auto-login (Alice Smith)
  const handleStartDemo = async () => {
    setLoadingAutoLogin(true);
    try {
      const res = await fetch(`${API_BASE_URL}/api/demo/auto-login`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ role: 'employee' }),
      });
      if (!res.ok) throw new Error('Auto-login failed');
      const data = await res.json();
      localStorage.setItem('trustloop_token', data.access_token);
      localStorage.setItem('trustloop_role', data.user.role);
      localStorage.setItem('trustloop_user_id', String(data.user.id));
      localStorage.setItem('trustloop_session_id', String(data.session_id));
      localStorage.setItem('trustloop_full_name', data.user.full_name);
      navigate('/dashboard/workspace');
    } catch (err) {
      navigate('/login');
    } finally {
      setLoadingAutoLogin(false);
    }
  };

  // One-click Guard's View auto-login (Admin)
  const handleAdminView = async () => {
    setLoadingAdminLogin(true);
    try {
      const res = await fetch(`${API_BASE_URL}/api/demo/auto-login`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ role: 'admin' }),
      });
      if (!res.ok) throw new Error('Admin login failed');
      const data = await res.json();
      localStorage.setItem('trustloop_token', data.access_token);
      localStorage.setItem('trustloop_role', data.user.role);
      localStorage.setItem('trustloop_user_id', String(data.user.id));
      localStorage.setItem('trustloop_session_id', String(data.session_id));
      localStorage.setItem('trustloop_full_name', data.user.full_name);
      navigate('/admin/overview');
    } catch (err) {
      navigate('/login');
    } finally {
      setLoadingAdminLogin(false);
    }
  };

  return (
    <div style={{ backgroundColor: 'var(--bg-base)', minHeight: '100vh', color: 'var(--text-primary)', overflowX: 'hidden' }}>
      <KioskBar />

      {/* Main Container */}
      <main style={{ maxWidth: '1280px', margin: '0 auto', padding: '72px 24px 64px' }}>
        
        {/* ── 1. FRIENDLY EXPO HERO ────────────────────────────────────────── */}
        <section style={{ textAlign: 'center', paddingTop: '40px', paddingBottom: '48px' }}>
          
          {/* Expo Badge */}
          <div
            style={{
              display: 'inline-flex',
              alignItems: 'center',
              gap: '8px',
              padding: '8px 20px',
              borderRadius: '24px',
              backgroundColor: 'rgba(56, 189, 248, 0.12)',
              border: '1px solid var(--accent-primary-border)',
              color: 'var(--accent-primary)',
              fontSize: '14px',
              fontWeight: '700',
              marginBottom: '20px',
            }}
          >
            <Sparkles size={16} /> Science & Technology Expo 2026 • Live Interactive Exhibit
          </div>

          {/* Headline idea: "Your typing has a fingerprint." */}
          <h1
            className="display-font"
            style={{
              fontSize: 'clamp(36px, 5.5vw, 68px)',
              fontWeight: '850',
              lineHeight: '1.1',
              letterSpacing: '-0.02em',
              maxWidth: '960px',
              margin: '0 auto 20px',
            }}
          >
            Your typing has a <span style={{ color: 'var(--accent-primary)', textShadow: '0 0 24px rgba(56, 189, 248, 0.4)' }}>fingerprint</span>.
          </h1>

          {/* Large Plain English Body Text (At least 18px body) */}
          <p
            style={{
              fontSize: '20px',
              color: 'var(--text-secondary)',
              maxWidth: '780px',
              margin: '0 auto 36px',
              lineHeight: '1.6',
            }}
          >
            Passwords can be guessed, copied, or stolen. But the way your fingers fly across a keyboard is uniquely yours.
            TrustLoop silently protects accounts by recognizing the rhythm of your hands in real time.
          </p>

          {/* Zero-Setup Start Demo One-Click Action */}
          <div style={{ display: 'flex', gap: '16px', justifyContent: 'center', flexWrap: 'wrap', alignItems: 'center' }}>
            <Button
              variant="primary"
              size="lg"
              loading={loadingAutoLogin}
              onClick={handleStartDemo}
              style={{
                fontSize: '18px',
                padding: '16px 36px',
                borderRadius: '14px',
                boxShadow: '0 0 28px rgba(56, 189, 248, 0.45)',
              }}
            >
              Start Demo (Instant Login)
              <ArrowRight size={20} />
            </Button>

            <Button
              variant="outline"
              size="lg"
              onClick={() => navigate('/demo/challenge')}
              style={{
                fontSize: '18px',
                padding: '16px 28px',
                borderRadius: '14px',
              }}
            >
              Take the Challenge
            </Button>

            <Button
              variant="secondary"
              size="lg"
              onClick={() => setPrivacyOpen(true)}
              style={{
                fontSize: '16px',
                padding: '16px 20px',
                borderRadius: '14px',
                color: 'var(--text-secondary)',
              }}
            >
              <Eye size={18} color="var(--accent-trust)" style={{ marginRight: '6px' }} />
              What Did It Save?
            </Button>
          </div>
        </section>

        {/* ── 2. THREE BIG PROJECTOR CARDS ─────────────────────────────────── */}
        <section
          style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(auto-fit, minmax(350px, 1fr))',
            gap: '24px',
            marginBottom: '48px',
          }}
        >
          {/* CARD A: "How it works" with Animated 3-Step Explainer */}
          <div
            className="card"
            style={{
              padding: '30px',
              display: 'flex',
              flexDirection: 'column',
              justifyContent: 'space-between',
              border: '1px solid var(--border-subtle)',
              backgroundColor: 'var(--bg-surface)',
              position: 'relative',
              overflow: 'hidden',
            }}
          >
            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '16px' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                  <div style={{ padding: '8px', borderRadius: '8px', backgroundColor: 'var(--accent-primary-subtle)', color: 'var(--accent-primary)' }}>
                    <Activity size={22} />
                  </div>
                  <h2 className="display-font" style={{ fontSize: '22px', fontWeight: '700' }}>
                    How it works
                  </h2>
                </div>
                <span className="mono-font" style={{ fontSize: '12px', color: 'var(--text-tertiary)' }}>
                  Auto-Cycle: Step {activeExplainerStep}/3
                </span>
              </div>

              {/* Step Navigation Pill Buttons */}
              <div style={{ display: 'flex', gap: '8px', marginBottom: '20px' }}>
                {[1, 2, 3].map((stepNum) => (
                  <button
                    key={stepNum}
                    onClick={() => setActiveExplainerStep(stepNum)}
                    style={{
                      flex: 1,
                      padding: '8px 10px',
                      borderRadius: '8px',
                      border: 'none',
                      cursor: 'pointer',
                      fontSize: '13px',
                      fontWeight: '700',
                      backgroundColor: activeExplainerStep === stepNum ? 'var(--accent-primary)' : 'var(--bg-elevated)',
                      color: activeExplainerStep === stepNum ? '#000' : 'var(--text-secondary)',
                      transition: 'all 0.2s ease',
                    }}
                  >
                    Step {stepNum}
                  </button>
                ))}
              </div>

              {/* Animated Interactive Step Display */}
              <div
                style={{
                  minHeight: '190px',
                  padding: '20px',
                  borderRadius: 'var(--radius-sm)',
                  backgroundColor: 'var(--bg-elevated)',
                  border: '1px solid var(--border-subtle)',
                  display: 'flex',
                  flexDirection: 'column',
                  justifyContent: 'center',
                }}
              >
                {activeExplainerStep === 1 && (
                  <div>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '8px', color: 'var(--accent-trust)', fontWeight: '700', fontSize: '16px', marginBottom: '6px' }}>
                      <CheckCircle2 size={18} /> 1. You log in normally
                    </div>
                    <p style={{ fontSize: '16px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
                      Alice Smith signs into her workstation. As she types her morning emails, TrustLoop passively records her timing intervals (<GlossaryTooltip term="Dwell Time" /> and <GlossaryTooltip term="Flight Time" />) and maps her baseline rhythm.
                    </p>
                    <div style={{ marginTop: '12px', display: 'flex', alignItems: 'center', gap: '8px', fontSize: '12px', color: 'var(--accent-trust)' }}>
                      <span className="mono-font" style={{ fontWeight: '800' }}>TRUST: 98%</span> • Identity Verified
                    </div>
                  </div>
                )}

                {activeExplainerStep === 2 && (
                  <div>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '8px', color: 'var(--accent-warn)', fontWeight: '700', fontSize: '16px', marginBottom: '6px' }}>
                      <Users size={18} /> 2. Someone else takes over
                    </div>
                    <p style={{ fontSize: '16px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
                      Alice walks away for coffee. A coworker or intruder sits down at the unlocked desk and starts typing. Their finger habits, hold times, and gaps are immediately different.
                    </p>
                    <div style={{ marginTop: '12px', display: 'flex', alignItems: 'center', gap: '8px', fontSize: '12px', color: 'var(--accent-warn)' }}>
                      <span className="mono-font" style={{ fontWeight: '800' }}>TRUST: 64%</span> • Rhythm Mismatch Warning
                    </div>
                  </div>
                )}

                {activeExplainerStep === 3 && (
                  <div>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '8px', color: 'var(--accent-danger)', fontWeight: '700', fontSize: '16px', marginBottom: '6px' }}>
                      <ShieldAlert size={18} /> 3. TrustLoop notices & locks
                    </div>
                    <p style={{ fontSize: '16px', color: 'var(--text-secondary)', lineHeight: '1.5' }}>
                      Within 2 seconds, TrustLoop's <GlossaryTooltip term="Isolation Forest" /> engine detects the anomaly. The trust meter plummets, access is blocked, and the screen is quarantined.
                    </p>
                    <div style={{ marginTop: '12px', display: 'flex', alignItems: 'center', gap: '8px', fontSize: '12px', color: 'var(--accent-danger)' }}>
                      <span className="mono-font" style={{ fontWeight: '800' }}>TRUST: 24%</span> • Quarantined & Tokens Revoked
                    </div>
                  </div>
                )}
              </div>
            </div>

            <div style={{ marginTop: '20px', fontSize: '13px', color: 'var(--text-tertiary)' }}>
              Continuous protection running every second with zero biometric cameras or hardware.
            </div>
          </div>

          {/* CARD B: "Try it yourself" (Challenge Arena) */}
          <div
            className="card"
            style={{
              padding: '30px',
              display: 'flex',
              flexDirection: 'column',
              justifyContent: 'space-between',
              border: '1px solid var(--accent-primary-border)',
              backgroundColor: 'var(--bg-surface)',
              boxShadow: '0 8px 30px rgba(56, 189, 248, 0.08)',
            }}
          >
            <div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '16px' }}>
                <div style={{ padding: '8px', borderRadius: '8px', backgroundColor: 'rgba(56, 189, 248, 0.15)', color: 'var(--accent-primary)' }}>
                  <Fingerprint size={22} />
                </div>
                <h2 className="display-font" style={{ fontSize: '22px', fontWeight: '700' }}>
                  Try it yourself
                </h2>
              </div>

              <p style={{ fontSize: '17px', color: 'var(--text-secondary)', lineHeight: '1.6', marginBottom: '20px' }}>
                Step into the <strong>"Can you fool TrustLoop?"</strong> arena. Teach it your rhythm in 5 sentences, have your friend try to forge it, and test our automated robot defense.
              </p>

              <div
                style={{
                  padding: '16px',
                  borderRadius: 'var(--radius-sm)',
                  backgroundColor: 'var(--bg-elevated)',
                  border: '1px solid var(--border-subtle)',
                  marginBottom: '20px',
                }}
              >
                <div style={{ fontSize: '13px', fontWeight: '700', color: 'var(--accent-primary)', marginBottom: '6px' }}>
                  Guided Expo Challenge:
                </div>
                <ul style={{ paddingLeft: '20px', fontSize: '14px', color: 'var(--text-secondary)', lineHeight: '1.6' }}>
                  <li><strong>Round 1:</strong> Type 5 sentences to build your guest profile.</li>
                  <li><strong>Round 2:</strong> Let your friend test the real model trust meter.</li>
                  <li><strong>Round 3:</strong> Launch a synthetic bot attack and see it caught.</li>
                </ul>
              </div>
            </div>

            <div>
              <Button
                variant="primary"
                size="lg"
                onClick={() => navigate('/demo/challenge')}
                style={{ width: '100%', fontSize: '17px', padding: '14px' }}
              >
                Launch Challenge Arena
                <ArrowRight size={18} />
              </Button>
            </div>
          </div>

          {/* CARD C: "See the guard's view" (Admin SOC Dashboard) */}
          <div
            className="card"
            style={{
              padding: '30px',
              display: 'flex',
              flexDirection: 'column',
              justifyContent: 'space-between',
              border: '1px solid var(--border-subtle)',
              backgroundColor: 'var(--bg-surface)',
            }}
          >
            <div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '16px' }}>
                <div style={{ padding: '8px', borderRadius: '8px', backgroundColor: 'rgba(239, 68, 68, 0.15)', color: 'var(--accent-danger)' }}>
                  <ShieldCheck size={22} />
                </div>
                <h2 className="display-font" style={{ fontSize: '22px', fontWeight: '700' }}>
                  See the guard’s view
                </h2>
              </div>

              <p style={{ fontSize: '17px', color: 'var(--text-secondary)', lineHeight: '1.6', marginBottom: '20px' }}>
                Look behind the curtain at what an Enterprise Security Operations Center (SOC) sees. Real-time trust meters, IP geolocation, and threat mitigation.
              </p>

              <div
                style={{
                  padding: '16px',
                  borderRadius: 'var(--radius-sm)',
                  backgroundColor: 'var(--bg-elevated)',
                  border: '1px solid var(--border-subtle)',
                  marginBottom: '20px',
                }}
              >
                <div style={{ fontSize: '13px', fontWeight: '700', color: 'var(--text-primary)', marginBottom: '8px' }}>
                  Live Telemetry Streams:
                </div>
                <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', fontSize: '13px' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                    <span style={{ color: 'var(--text-secondary)' }}>Alice Smith (Engineering):</span>
                    <span className="mono-font" style={{ color: 'var(--accent-trust)', fontWeight: '700' }}>98.4% MONITOR</span>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                    <span style={{ color: 'var(--text-secondary)' }}>Bob Jones (Finance):</span>
                    <span className="mono-font" style={{ color: 'var(--accent-warn)', fontWeight: '700' }}>71.5% STEP-UP</span>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                    <span style={{ color: 'var(--text-secondary)' }}>Clara Vance (Tor Attack):</span>
                    <span className="mono-font" style={{ color: 'var(--accent-danger)', fontWeight: '700' }}>32.8% LOCK</span>
                  </div>
                </div>
              </div>
            </div>

            <div>
              <Button
                variant="outline"
                size="lg"
                loading={loadingAdminLogin}
                onClick={handleAdminView}
                style={{ width: '100%', fontSize: '17px', padding: '14px' }}
              >
                Open Admin Security Dashboard
                <ArrowRight size={18} />
              </Button>
            </div>
          </div>
        </section>

        {/* ── 3. "SHOW TECHNICAL DETAILS" TOGGLE ──────────────────────────── */}
        <section
          style={{
            padding: '24px',
            borderRadius: 'var(--radius-md)',
            backgroundColor: 'var(--bg-surface)',
            border: '1px solid var(--border-subtle)',
            marginBottom: '32px',
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '16px' }}>
            <div>
              <h3 className="display-font" style={{ fontSize: '18px', fontWeight: '700', color: 'var(--text-primary)' }}>
                Interested in the algorithms behind the magic?
              </h3>
              <p style={{ fontSize: '14px', color: 'var(--text-secondary)', marginTop: '2px' }}>
                Toggle below to explore machine learning concepts tailored for high school and college computing students.
              </p>
            </div>

            <button
              onClick={() => setShowTechDetails(!showTechDetails)}
              style={{
                display: 'inline-flex',
                alignItems: 'center',
                gap: '8px',
                padding: '10px 20px',
                borderRadius: '24px',
                backgroundColor: showTechDetails ? 'var(--accent-primary)' : 'var(--bg-elevated)',
                color: showTechDetails ? '#000' : 'var(--text-primary)',
                border: '1px solid var(--border-strong)',
                fontSize: '14px',
                fontWeight: '700',
                cursor: 'pointer',
                transition: 'all 0.2s ease',
              }}
            >
              <Cpu size={16} />
              {showTechDetails ? 'Hide Technical Details' : 'Show Technical Details'}
            </button>
          </div>

          {/* Technical Cards Revealed When Toggled */}
          {showTechDetails && (
            <div
              style={{
                display: 'grid',
                gridTemplateColumns: 'repeat(auto-fit, minmax(260px, 1fr))',
                gap: '16px',
                marginTop: '24px',
                paddingTop: '20px',
                borderTop: '1px solid var(--border-subtle)',
              }}
            >
              <div style={{ padding: '16px', borderRadius: 'var(--radius-sm)', backgroundColor: 'var(--bg-elevated)', border: '1px solid var(--border-subtle)' }}>
                <div style={{ fontWeight: '700', fontSize: '15px', color: 'var(--accent-primary)', marginBottom: '4px' }}>
                  <GlossaryTooltip term="Isolation Forest" />
                </div>
                <div style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.4' }}>
                  An unsupervised decision-tree ensemble that isolates anomalies by partitioning numerical timing features until unusual typing cadences quickly stand out.
                </div>
              </div>

              <div style={{ padding: '16px', borderRadius: 'var(--radius-sm)', backgroundColor: 'var(--bg-elevated)', border: '1px solid var(--border-subtle)' }}>
                <div style={{ fontWeight: '700', fontSize: '15px', color: 'var(--accent-primary)', marginBottom: '4px' }}>
                  <GlossaryTooltip term="EER" /> (Equal Error Rate)
                </div>
                <div style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.4' }}>
                  The metric threshold where False Acceptance Rate equals False Rejection Rate, establishing the optimal balance between security and user convenience.
                </div>
              </div>

              <div style={{ padding: '16px', borderRadius: 'var(--radius-sm)', backgroundColor: 'var(--bg-elevated)', border: '1px solid var(--border-subtle)' }}>
                <div style={{ fontWeight: '700', fontSize: '15px', color: 'var(--accent-primary)', marginBottom: '4px' }}>
                  <GlossaryTooltip term="WebSockets" />
                </div>
                <div style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.4' }}>
                  A persistent bidirectional TCP pipe that streams micro-timing feature vectors between the browser and backend server every 2 seconds with sub-10ms latency.
                </div>
              </div>

              <div style={{ padding: '16px', borderRadius: 'var(--radius-sm)', backgroundColor: 'var(--bg-elevated)', border: '1px solid var(--border-subtle)' }}>
                <div style={{ fontWeight: '700', fontSize: '15px', color: 'var(--accent-primary)', marginBottom: '4px' }}>
                  <GlossaryTooltip term="Zero Trust" /> Architecture
                </div>
                <div style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.4' }}>
                  A security model operating on "never trust, always verify" — ensuring session authentication continues dynamically rather than checking credentials only once at login.
                </div>
              </div>
            </div>
          )}
        </section>

      </main>

      {/* Modals */}
      <PrivacyProofModal isOpen={privacyOpen} onClose={() => setPrivacyOpen(false)} />
      <ExpoHelpModal isOpen={helpOpen} onClose={() => setHelpOpen(false)} />
    </div>
  );
}
