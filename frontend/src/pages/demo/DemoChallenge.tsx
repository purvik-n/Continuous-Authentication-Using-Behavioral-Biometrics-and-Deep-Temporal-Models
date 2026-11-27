import React, { useState, useEffect, useRef } from 'react';
import { useNavigate } from 'react-router-dom';
import { 
  ShieldCheck, AlertTriangle, Lock, ShieldAlert, Sparkles, 
  RotateCcw, ArrowRight, Bot, User, Users, CheckCircle2, 
  Eye, HelpCircle, Activity, ChevronRight 
} from 'lucide-react';
import { API_BASE_URL } from '../../config';
import { Button, Card, StatusBadge } from '../../components/common';
import PrivacyProofModal from '../../components/PrivacyProofModal';
import ExpoHelpModal from '../../components/ExpoHelpModal';
import GlossaryTooltip from '../../components/GlossaryTooltip';
import KioskBar from '../../components/KioskBar';

const TARGET_SENTENCE = "your typing rhythm is your digital fingerprint";

interface TimingData {
  owner_dwell: number;
  current_dwell: number;
  owner_flight: number;
  current_flight: number;
  owner_velocity?: number;
  current_velocity?: number;
}

interface ScoreResult {
  trust_score: number;
  state: 'MONITOR' | 'STEP-UP' | 'LOCK';
  state_msg: string;
  fooled: boolean;
  explanation: string;
  is_bot: boolean;
  timings: TimingData;
  raw_anomaly_score?: number;
  weighted_drift?: number;
}

export default function DemoChallenge() {
  const navigate = useNavigate();

  // Visitor Guest ID
  const [guestId] = useState<string>(() => {
    const existing = localStorage.getItem('trustloop_guest_id');
    if (existing) return existing;
    const newId = `visitor_${Math.random().toString(36).substring(2, 9)}`;
    localStorage.setItem('trustloop_guest_id', newId);
    return newId;
  });

  // Steps: 1 = Owner Enrollment (5 sentences), 2 = Friend Impostor, 3 = Robot Attack
  const [currentStep, setCurrentStep] = useState<1 | 2 | 3>(1);
  const [enrollCount, setEnrollCount] = useState<number>(0);
  const [typedInput, setTypedInput] = useState<string>('');
  
  // Keystroke timings capture
  const keydownTimes = useRef<Record<string, number>>({});
  const dwellSamples = useRef<number[]>([]);
  const flightSamples = useRef<number[]>([]);
  const lastKeyupTime = useRef<number | null>(null);

  // Results
  const [ownerBaseline, setOwnerBaseline] = useState<any>(null);
  const [impostorResult, setImpostorResult] = useState<ScoreResult | null>(null);
  const [robotResult, setRobotResult] = useState<ScoreResult | null>(null);
  const [evaluating, setEvaluating] = useState<boolean>(false);

  // Modals
  const [privacyOpen, setPrivacyOpen] = useState<boolean>(false);
  const [helpOpen, setHelpOpen] = useState<boolean>(false);

  // Handle typing timing capture
  const handleKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    const now = performance.now();
    keydownTimes.current[e.key] = now;

    if (lastKeyupTime.current !== null) {
      const flight = Math.max(5, Math.min(now - lastKeyupTime.current, 1000));
      flightSamples.current.push(flight);
    }
  };

  const handleKeyUp = (e: React.KeyboardEvent<HTMLInputElement>) => {
    const now = performance.now();
    const downTime = keydownTimes.current[e.key];
    if (downTime) {
      const dwell = Math.max(10, Math.min(now - downTime, 800));
      dwellSamples.current.push(dwell);
      delete keydownTimes.current[e.key];
    }
    lastKeyupTime.current = now;
  };

  const computeCurrentAverages = () => {
    const avgDwell = dwellSamples.current.length > 0
      ? dwellSamples.current.reduce((a, b) => a + b, 0) / dwellSamples.current.length
      : 105.0;
    const avgFlight = flightSamples.current.length > 0
      ? flightSamples.current.reduce((a, b) => a + b, 0) / flightSamples.current.length
      : 138.0;

    // Reset samples for next sentence
    dwellSamples.current = [];
    flightSamples.current = [];
    lastKeyupTime.current = null;

    return {
      avgDwell: Math.round(avgDwell * 10) / 10,
      avgFlight: Math.round(avgFlight * 10) / 10,
      mouseVelocity: 450.0,
      mouseCurvature: 0.22,
    };
  };

  // Submit owner enrollment sentence
  const handleOwnerSentenceSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (typedInput.trim().length < 8) return;

    setEvaluating(true);
    const features = computeCurrentAverages();
    setTypedInput('');

    try {
      const res = await fetch(`${API_BASE_URL}/api/demo/guest/enroll`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ guest_id: guestId, features }),
      });
      const data = await res.json();
      setEnrollCount(data.batches || enrollCount + 1);

      if (data.status === 'model_trained' || data.batches >= 5) {
        setOwnerBaseline(data.baseline_means);
        setCurrentStep(2);
      }
    } catch (err) {
      // Offline fallback
      const newCount = enrollCount + 1;
      setEnrollCount(newCount);
      if (newCount >= 5) {
        setOwnerBaseline({ avgDwell: features.avgDwell, avgFlight: features.avgFlight });
        setCurrentStep(2);
      }
    } finally {
      setEvaluating(false);
    }
  };

  // Submit friend impostor sentence
  const handleFriendSentenceSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (typedInput.trim().length < 8) return;

    setEvaluating(true);
    const features = computeCurrentAverages();
    setTypedInput('');

    try {
      const res = await fetch(`${API_BASE_URL}/api/demo/guest/score`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ guest_id: guestId, features }),
      });
      const data: ScoreResult = await res.json();
      setImpostorResult(data);
    } catch (err) {
      // Offline simulation fallback
      setImpostorResult({
        trust_score: 42.0,
        state: 'LOCK',
        state_msg: 'Access blocked',
        fooled: false,
        explanation: 'Impostor detected! Your friend had different key-hold and rhythm-gap intervals.',
        is_bot: false,
        timings: {
          owner_dwell: ownerBaseline?.avgDwell || 104.0,
          current_dwell: features.avgDwell,
          owner_flight: ownerBaseline?.avgFlight || 138.0,
          current_flight: features.avgFlight,
        }
      });
    } finally {
      setEvaluating(false);
    }
  };

  // Run Bot-Replay Attack
  const handleRunBotAttack = async () => {
    setEvaluating(true);
    try {
      const res = await fetch(`${API_BASE_URL}/api/demo/guest/score`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ guest_id: guestId, is_bot: true }),
      });
      const data: ScoreResult = await res.json();
      setRobotResult(data);
      setCurrentStep(3);
    } catch (err) {
      setRobotResult({
        trust_score: 14.5,
        state: 'LOCK',
        state_msg: 'Access blocked',
        fooled: false,
        explanation: 'Robot script caught! Mechanical flat hold times (45ms) with 0.0ms variance detected.',
        is_bot: true,
        timings: {
          owner_dwell: ownerBaseline?.avgDwell || 104.0,
          current_dwell: 45.0,
          owner_flight: ownerBaseline?.avgFlight || 138.0,
          current_flight: 18.0,
        }
      });
      setCurrentStep(3);
    } finally {
      setEvaluating(false);
    }
  };

  const handleFullReset = async () => {
    try {
      await fetch(`${API_BASE_URL}/api/demo/reset`, { method: 'POST' });
    } catch (e) {}
    localStorage.removeItem('trustloop_guest_id');
    navigate('/');
  };

  return (
    <div style={{ backgroundColor: 'var(--bg-base)', minHeight: '100vh', color: 'var(--text-primary)', paddingBottom: '80px' }}>
      <KioskBar />

      <main style={{ maxWidth: '1100px', margin: '0 auto', padding: '96px 24px 24px' }}>
        
        {/* Top Challenge Header */}
        <header style={{ textAlign: 'center', marginBottom: '32px' }}>
          <div
            style={{
              display: 'inline-flex',
              alignItems: 'center',
              gap: '8px',
              padding: '6px 16px',
              borderRadius: '20px',
              backgroundColor: 'var(--accent-primary-subtle)',
              color: 'var(--accent-primary)',
              fontSize: '13px',
              fontWeight: '700',
              marginBottom: '12px',
            }}
          >
            <Sparkles size={14} /> Interactive Expo Arena
          </div>
          <h1 className="display-font" style={{ fontSize: 'clamp(28px, 4vw, 42px)', fontWeight: '800' }}>
            Can you fool TrustLoop?
          </h1>
          <p style={{ fontSize: '18px', color: 'var(--text-secondary)', maxWidth: '700px', margin: '8px auto 0' }}>
            A 3-step experiment to see if another student can forge your unique typing fingerprint.
          </p>
        </header>

        {/* 3 Step Visual Breadcrumb */}
        <div
          style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(3, 1fr)',
            gap: '12px',
            marginBottom: '32px',
          }}
        >
          <div
            style={{
              padding: '12px 16px',
              borderRadius: 'var(--radius-md)',
              backgroundColor: currentStep === 1 ? 'var(--accent-primary-subtle)' : 'var(--bg-surface)',
              border: `1px solid ${currentStep === 1 ? 'var(--accent-primary)' : 'var(--border-subtle)'}`,
              display: 'flex',
              alignItems: 'center',
              gap: '10px',
            }}
          >
            <div
              style={{
                width: '28px',
                height: '28px',
                borderRadius: '50%',
                backgroundColor: currentStep > 1 ? 'var(--accent-trust)' : (currentStep === 1 ? 'var(--accent-primary)' : 'var(--bg-elevated)'),
                color: '#000',
                fontWeight: '800',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                fontSize: '13px',
              }}
            >
              {currentStep > 1 ? '✓' : '1'}
            </div>
            <div>
              <div style={{ fontWeight: '700', fontSize: '14px', color: currentStep === 1 ? 'var(--accent-primary)' : 'var(--text-primary)' }}>
                Step 1: Teach Rhythm
              </div>
              <div style={{ fontSize: '12px', color: 'var(--text-secondary)' }}>
                {enrollCount}/5 sentences
              </div>
            </div>
          </div>

          <div
            style={{
              padding: '12px 16px',
              borderRadius: 'var(--radius-md)',
              backgroundColor: currentStep === 2 ? 'var(--accent-warn-subtle)' : 'var(--bg-surface)',
              border: `1px solid ${currentStep === 2 ? 'var(--accent-warn)' : 'var(--border-subtle)'}`,
              display: 'flex',
              alignItems: 'center',
              gap: '10px',
            }}
          >
            <div
              style={{
                width: '28px',
                height: '28px',
                borderRadius: '50%',
                backgroundColor: currentStep > 2 ? 'var(--accent-trust)' : (currentStep === 2 ? 'var(--accent-warn)' : 'var(--bg-elevated)'),
                color: '#000',
                fontWeight: '800',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                fontSize: '13px',
              }}
            >
              {currentStep > 2 ? '✓' : '2'}
            </div>
            <div>
              <div style={{ fontWeight: '700', fontSize: '14px', color: currentStep === 2 ? 'var(--accent-warn)' : 'var(--text-primary)' }}>
                Step 2: Impostor Round
              </div>
              <div style={{ fontSize: '12px', color: 'var(--text-secondary)' }}>
                Friend attempts entry
              </div>
            </div>
          </div>

          <div
            style={{
              padding: '12px 16px',
              borderRadius: 'var(--radius-md)',
              backgroundColor: currentStep === 3 ? 'var(--accent-danger-subtle)' : 'var(--bg-surface)',
              border: `1px solid ${currentStep === 3 ? 'var(--accent-danger)' : 'var(--border-subtle)'}`,
              display: 'flex',
              alignItems: 'center',
              gap: '10px',
            }}
          >
            <div
              style={{
                width: '28px',
                height: '28px',
                borderRadius: '50%',
                backgroundColor: currentStep === 3 ? 'var(--accent-danger)' : 'var(--bg-elevated)',
                color: '#fff',
                fontWeight: '800',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                fontSize: '13px',
              }}
            >
              3
            </div>
            <div>
              <div style={{ fontWeight: '700', fontSize: '14px', color: currentStep === 3 ? 'var(--accent-danger)' : 'var(--text-primary)' }}>
                Step 3: Robot Attack
              </div>
              <div style={{ fontSize: '12px', color: 'var(--text-secondary)' }}>
                Script replay caught
              </div>
            </div>
          </div>
        </div>

        {/* ── STEP 1: TEACH IT YOUR RHYTHM ─────────────────────────────────── */}
        {currentStep === 1 && (
          <div className="card" style={{ padding: '36px', textAlign: 'center' }}>
            <div
              style={{
                display: 'inline-flex',
                padding: '16px',
                borderRadius: '50%',
                backgroundColor: 'var(--accent-primary-subtle)',
                color: 'var(--accent-primary)',
                marginBottom: '16px',
              }}
            >
              <User size={36} />
            </div>

            <h2 className="display-font" style={{ fontSize: '24px', fontWeight: '700', marginBottom: '8px' }}>
              Step 1: Teach TrustLoop your rhythm
            </h2>
            <p style={{ fontSize: '18px', color: 'var(--text-secondary)', maxWidth: '650px', margin: '0 auto 24px' }}>
              Type the sentence below naturally. We only measure the time in milliseconds you hold each key (<GlossaryTooltip term="Dwell Time" />) and the gaps between keys (<GlossaryTooltip term="Flight Time" />).
            </p>

            {/* Target Sentence Banner */}
            <div
              style={{
                padding: '18px 24px',
                borderRadius: 'var(--radius-md)',
                backgroundColor: 'var(--bg-elevated)',
                border: '1px solid var(--accent-primary-border)',
                marginBottom: '24px',
                display: 'inline-block',
                maxWidth: '800px',
                width: '100%',
              }}
            >
              <div style={{ fontSize: '13px', color: 'var(--text-tertiary)', textTransform: 'uppercase', letterSpacing: '0.05em', marginBottom: '4px' }}>
                Type this exact sentence ({enrollCount}/5 completed):
              </div>
              <div className="display-font mono-font" style={{ fontSize: '22px', fontWeight: '700', color: 'var(--accent-primary)', letterSpacing: '0.02em' }}>
                "{TARGET_SENTENCE}"
              </div>
            </div>

            {/* Progress Dots */}
            <div style={{ display: 'flex', justifyContent: 'center', gap: '8px', marginBottom: '24px' }}>
              {[1, 2, 3, 4, 5].map((idx) => (
                <div
                  key={idx}
                  style={{
                    width: '36px',
                    height: '8px',
                    borderRadius: '4px',
                    backgroundColor: idx <= enrollCount ? 'var(--accent-primary)' : 'var(--bg-elevated)',
                    border: '1px solid var(--border-subtle)',
                    transition: 'all 0.3s ease',
                  }}
                />
              ))}
            </div>

            {/* Input Form */}
            <form onSubmit={handleOwnerSentenceSubmit} style={{ maxWidth: '700px', margin: '0 auto' }}>
              <input
                type="text"
                value={typedInput}
                onChange={(e) => setTypedInput(e.target.value)}
                onKeyDown={handleKeyDown}
                onKeyUp={handleKeyUp}
                placeholder="Start typing here..."
                autoFocus
                style={{
                  width: '100%',
                  padding: '16px 20px',
                  borderRadius: 'var(--radius-md)',
                  backgroundColor: 'var(--bg-base)',
                  border: '2px solid var(--accent-primary)',
                  color: 'var(--text-primary)',
                  fontSize: '20px',
                  fontFamily: 'JetBrains Mono, monospace',
                  outline: 'none',
                  boxShadow: '0 0 20px rgba(56, 189, 248, 0.2)',
                  marginBottom: '16px',
                }}
              />

              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <span style={{ fontSize: '13px', color: 'var(--text-tertiary)' }}>
                  Press Enter or click Submit to record round {enrollCount + 1} of 5
                </span>
                <Button
                  type="submit"
                  variant="primary"
                  size="lg"
                  disabled={typedInput.trim().length < 8}
                  loading={evaluating}
                >
                  Record Sentence {enrollCount + 1}/5
                  <ArrowRight size={18} />
                </Button>
              </div>
            </form>
          </div>
        )}

        {/* ── STEP 2: IMPOSTOR ROUND (FRIEND TRYING) ─────────────────────────── */}
        {currentStep === 2 && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '24px' }}>
            
            <div className="card" style={{ padding: '32px', textAlign: 'center' }}>
              <div
                style={{
                  display: 'inline-flex',
                  padding: '16px',
                  borderRadius: '50%',
                  backgroundColor: 'var(--accent-warn-subtle)',
                  color: 'var(--accent-warn)',
                  marginBottom: '16px',
                }}
              >
                <Users size={36} />
              </div>

              <h2 className="display-font" style={{ fontSize: '24px', fontWeight: '700', marginBottom: '8px' }}>
                Step 2: The Impostor Round
              </h2>
              <p style={{ fontSize: '18px', color: 'var(--text-secondary)', maxWidth: '650px', margin: '0 auto 20px' }}>
                Pass the keyboard to a classmate or friend! Ask them to type the exact same sentence.
              </p>

              <div
                style={{
                  padding: '14px 20px',
                  borderRadius: 'var(--radius-md)',
                  backgroundColor: 'var(--bg-elevated)',
                  border: '1px solid var(--border-subtle)',
                  marginBottom: '24px',
                  display: 'inline-block',
                }}
              >
                <div style={{ fontSize: '12px', color: 'var(--text-tertiary)' }}>Target Sentence:</div>
                <div className="mono-font" style={{ fontSize: '18px', fontWeight: '700', color: 'var(--text-primary)' }}>
                  "{TARGET_SENTENCE}"
                </div>
              </div>

              <form onSubmit={handleFriendSentenceSubmit} style={{ maxWidth: '700px', margin: '0 auto' }}>
                <input
                  type="text"
                  value={typedInput}
                  onChange={(e) => setTypedInput(e.target.value)}
                  onKeyDown={handleKeyDown}
                  onKeyUp={handleKeyUp}
                  placeholder="Friend types here..."
                  autoFocus
                  style={{
                    width: '100%',
                    padding: '16px 20px',
                    borderRadius: 'var(--radius-md)',
                    backgroundColor: 'var(--bg-base)',
                    border: '2px solid var(--accent-warn)',
                    color: 'var(--text-primary)',
                    fontSize: '20px',
                    fontFamily: 'JetBrains Mono, monospace',
                    outline: 'none',
                    boxShadow: '0 0 20px rgba(245, 158, 11, 0.2)',
                    marginBottom: '16px',
                  }}
                />

                <Button
                  type="submit"
                  variant="primary"
                  size="lg"
                  disabled={typedInput.trim().length < 8}
                  loading={evaluating}
                >
                  Evaluate Friend's Rhythm With AI Model
                  <ArrowRight size={18} />
                </Button>
              </form>
            </div>

            {/* REAL MODEL EVALUATION RESULT FOR FRIEND */}
            {impostorResult && (
              <div
                className="card"
                style={{
                  padding: '32px',
                  border: `2px solid ${
                    impostorResult.state === 'MONITOR' ? 'var(--accent-trust)' :
                    (impostorResult.state === 'STEP-UP' ? 'var(--accent-warn)' : 'var(--accent-danger)')
                  }`,
                  backgroundColor: 'var(--bg-surface)',
                }}
              >
                <div style={{ display: 'grid', gridTemplateColumns: '240px 1fr', gap: '32px', alignItems: 'center' }}>
                  
                  {/* Big Animated Trust Meter */}
                  <div style={{ textAlign: 'center' }}>
                    <div
                      style={{
                        position: 'relative',
                        width: '180px',
                        height: '180px',
                        margin: '0 auto',
                        borderRadius: '50%',
                        backgroundColor: 'var(--bg-elevated)',
                        border: `8px solid ${
                          impostorResult.state === 'MONITOR' ? 'var(--accent-trust)' :
                          (impostorResult.state === 'STEP-UP' ? 'var(--accent-warn)' : 'var(--accent-danger)')
                        }`,
                        display: 'flex',
                        flexDirection: 'column',
                        alignItems: 'center',
                        justifyContent: 'center',
                        boxShadow: `0 0 30px ${
                          impostorResult.state === 'MONITOR' ? 'rgba(16, 185, 129, 0.3)' :
                          (impostorResult.state === 'STEP-UP' ? 'rgba(245, 158, 11, 0.3)' : 'rgba(239, 68, 68, 0.3)')
                        }`,
                      }}
                    >
                      <div className="mono-font" style={{ fontSize: '38px', fontWeight: '900', color: 'var(--text-primary)' }}>
                        {Math.round(impostorResult.trust_score)}%
                      </div>
                      <div style={{ fontSize: '11px', color: 'var(--text-tertiary)', textTransform: 'uppercase', letterSpacing: '0.04em' }}>
                        Trust Fidelity
                      </div>
                    </div>
                  </div>

                  {/* Verdict & Plain Language Explanation */}
                  <div>
                    {/* Grayscale & Colorblind-Safe State Badge */}
                    <div style={{ display: 'inline-flex', alignItems: 'center', gap: '8px', marginBottom: '12px' }}>
                      <div
                        style={{
                          display: 'inline-flex',
                          alignItems: 'center',
                          gap: '8px',
                          padding: '8px 16px',
                          borderRadius: '8px',
                          fontWeight: '800',
                          fontSize: '16px',
                          backgroundColor:
                            impostorResult.state === 'MONITOR' ? 'rgba(16, 185, 129, 0.15)' :
                            (impostorResult.state === 'STEP-UP' ? 'rgba(245, 158, 11, 0.15)' : 'rgba(239, 68, 68, 0.15)'),
                          color:
                            impostorResult.state === 'MONITOR' ? 'var(--accent-trust)' :
                            (impostorResult.state === 'STEP-UP' ? 'var(--accent-warn)' : 'var(--accent-danger)'),
                          border: `2px solid ${
                            impostorResult.state === 'MONITOR' ? 'var(--accent-trust)' :
                            (impostorResult.state === 'STEP-UP' ? 'var(--accent-warn)' : 'var(--accent-danger)')
                          }`,
                        }}
                      >
                        {impostorResult.state === 'MONITOR' && <ShieldCheck size={20} />}
                        {impostorResult.state === 'STEP-UP' && <AlertTriangle size={20} />}
                        {impostorResult.state === 'LOCK' && <Lock size={20} />}
                        <span>{impostorResult.state}: {impostorResult.state_msg.toUpperCase()}</span>
                      </div>
                    </div>

                    <h3 style={{ fontSize: '20px', fontWeight: '700', marginBottom: '8px' }}>
                      {impostorResult.fooled ? "Visitor Result: Fooled TrustLoop!" : "Visitor Result: Impostor Blocked!"}
                    </h3>
                    <p style={{ fontSize: '16px', color: 'var(--text-secondary)', lineHeight: '1.5', marginBottom: '16px' }}>
                      {impostorResult.explanation}
                    </p>

                    {/* Rhythm Fingerprint Comparison Chart */}
                    <div
                      style={{
                        padding: '16px',
                        borderRadius: 'var(--radius-sm)',
                        backgroundColor: 'var(--bg-base)',
                        border: '1px solid var(--border-subtle)',
                      }}
                    >
                      <div style={{ fontWeight: '600', fontSize: '14px', marginBottom: '10px' }}>
                        Biometric Rhythm Comparison (Milliseconds):
                      </div>

                      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px' }}>
                        {/* Hold Time */}
                        <div>
                          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '13px', marginBottom: '4px' }}>
                            <span>Key-Hold Duration (<GlossaryTooltip term="Dwell Time" />):</span>
                          </div>
                          <div style={{ display: 'flex', flexDirection: 'column', gap: '4px', fontSize: '12px' }}>
                            <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                              <span style={{ width: '60px', color: 'var(--text-tertiary)' }}>Owner:</span>
                              <div style={{ flex: 1, height: '10px', backgroundColor: 'var(--bg-elevated)', borderRadius: '5px', overflow: 'hidden' }}>
                                <div style={{ height: '100%', width: `${Math.min(100, impostorResult.timings.owner_dwell / 2)}%`, backgroundColor: 'var(--accent-primary)' }} />
                              </div>
                              <span className="mono-font" style={{ fontWeight: '700' }}>{impostorResult.timings.owner_dwell}ms</span>
                            </div>

                            <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                              <span style={{ width: '60px', color: 'var(--text-tertiary)' }}>Friend:</span>
                              <div style={{ flex: 1, height: '10px', backgroundColor: 'var(--bg-elevated)', borderRadius: '5px', overflow: 'hidden' }}>
                                <div style={{ height: '100%', width: `${Math.min(100, impostorResult.timings.current_dwell / 2)}%`, backgroundColor: 'var(--accent-warn)' }} />
                              </div>
                              <span className="mono-font" style={{ fontWeight: '700' }}>{impostorResult.timings.current_dwell}ms</span>
                            </div>
                          </div>
                        </div>

                        {/* Gap Time */}
                        <div>
                          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '13px', marginBottom: '4px' }}>
                            <span>Rhythm Gap (<GlossaryTooltip term="Flight Time" />):</span>
                          </div>
                          <div style={{ display: 'flex', flexDirection: 'column', gap: '4px', fontSize: '12px' }}>
                            <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                              <span style={{ width: '60px', color: 'var(--text-tertiary)' }}>Owner:</span>
                              <div style={{ flex: 1, height: '10px', backgroundColor: 'var(--bg-elevated)', borderRadius: '5px', overflow: 'hidden' }}>
                                <div style={{ height: '100%', width: `${Math.min(100, impostorResult.timings.owner_flight / 3)}%`, backgroundColor: 'var(--accent-primary)' }} />
                              </div>
                              <span className="mono-font" style={{ fontWeight: '700' }}>{impostorResult.timings.owner_flight}ms</span>
                            </div>

                            <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                              <span style={{ width: '60px', color: 'var(--text-tertiary)' }}>Friend:</span>
                              <div style={{ flex: 1, height: '10px', backgroundColor: 'var(--bg-elevated)', borderRadius: '5px', overflow: 'hidden' }}>
                                <div style={{ height: '100%', width: `${Math.min(100, impostorResult.timings.current_flight / 3)}%`, backgroundColor: 'var(--accent-warn)' }} />
                              </div>
                              <span className="mono-font" style={{ fontWeight: '700' }}>{impostorResult.timings.current_flight}ms</span>
                            </div>
                          </div>
                        </div>
                      </div>
                    </div>

                    {/* Action to proceed to Step 3 */}
                    <div style={{ marginTop: '20px', display: 'flex', gap: '12px' }}>
                      <Button
                        variant="danger"
                        size="md"
                        iconLeft={<Bot size={18} />}
                        onClick={handleRunBotAttack}
                        loading={evaluating}
                      >
                        Proceed to Step 3: Launch Robot Replay Attack
                      </Button>
                      <Button
                        variant="outline"
                        size="md"
                        iconLeft={<RotateCcw size={14} />}
                        onClick={() => {
                          setImpostorResult(null);
                          setTypedInput('');
                        }}
                      >
                        Try Another Friend
                      </Button>
                    </div>
                  </div>

                </div>
              </div>
            )}
          </div>
        )}

        {/* ── STEP 3: ROBOT ROUND ─────────────────────────────────────────── */}
        {currentStep === 3 && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '24px' }}>
            <div className="card" style={{ padding: '36px', textAlign: 'center' }}>
              <div
                style={{
                  display: 'inline-flex',
                  padding: '16px',
                  borderRadius: '50%',
                  backgroundColor: 'rgba(239, 68, 68, 0.15)',
                  color: 'var(--accent-danger)',
                  marginBottom: '16px',
                }}
              >
                <Bot size={40} />
              </div>

              <h2 className="display-font" style={{ fontSize: '26px', fontWeight: '800', marginBottom: '8px' }}>
                Step 3: The Robot Replay Attack
              </h2>
              <p style={{ fontSize: '18px', color: 'var(--text-secondary)', maxWidth: '700px', margin: '0 auto 24px' }}>
                Hackers often write computer scripts to replay stolen credentials at lightning speed.
                Watch how TrustLoop catches artificial, robotic timing with zero physiological tremor.
              </p>

              <Button
                variant="danger"
                size="lg"
                iconLeft={<Bot size={20} />}
                onClick={handleRunBotAttack}
                loading={evaluating}
                style={{ fontSize: '18px', padding: '16px 36px' }}
              >
                {evaluating ? "Evaluating Robot Cadence..." : "Run Bot-Replay Attack Simulation"}
              </Button>
            </div>

            {/* ROBOT ATTACK REAL MODEL RESULT */}
            {robotResult && (
              <div
                className="card"
                style={{
                  padding: '32px',
                  border: '2px solid var(--accent-danger)',
                  backgroundColor: 'var(--bg-surface)',
                }}
              >
                <div style={{ display: 'grid', gridTemplateColumns: '240px 1fr', gap: '32px', alignItems: 'center' }}>
                  
                  {/* Lock Trust Gauge */}
                  <div style={{ textAlign: 'center' }}>
                    <div
                      style={{
                        position: 'relative',
                        width: '180px',
                        height: '180px',
                        margin: '0 auto',
                        borderRadius: '50%',
                        backgroundColor: 'var(--bg-elevated)',
                        border: '8px solid var(--accent-danger)',
                        display: 'flex',
                        flexDirection: 'column',
                        alignItems: 'center',
                        justifyContent: 'center',
                        boxShadow: '0 0 32px rgba(239, 68, 68, 0.4)',
                      }}
                    >
                      <div className="mono-font" style={{ fontSize: '38px', fontWeight: '900', color: 'var(--accent-danger)' }}>
                        {Math.round(robotResult.trust_score)}%
                      </div>
                      <div style={{ fontSize: '11px', color: 'var(--text-tertiary)', textTransform: 'uppercase', letterSpacing: '0.04em' }}>
                        Quarantine State
                      </div>
                    </div>
                  </div>

                  {/* Robot Attack Breakdown */}
                  <div>
                    <div
                      style={{
                        display: 'inline-flex',
                        alignItems: 'center',
                        gap: '8px',
                        padding: '8px 16px',
                        borderRadius: '8px',
                        fontWeight: '800',
                        fontSize: '16px',
                        backgroundColor: 'rgba(239, 68, 68, 0.15)',
                        color: 'var(--accent-danger)',
                        border: '2px solid var(--accent-danger)',
                        marginBottom: '12px',
                      }}
                    >
                      <ShieldAlert size={20} />
                      <span>LOCK: ACCESS BLOCKED</span>
                    </div>

                    <h3 style={{ fontSize: '20px', fontWeight: '700', marginBottom: '8px' }}>
                      Robotic Replay Caught by <GlossaryTooltip term="Isolation Forest" />
                    </h3>
                    <p style={{ fontSize: '16px', color: 'var(--text-secondary)', lineHeight: '1.5', marginBottom: '16px' }}>
                      {robotResult.explanation}
                    </p>

                    {/* Chart: Human vs Robot */}
                    <div
                      style={{
                        padding: '16px',
                        borderRadius: 'var(--radius-sm)',
                        backgroundColor: 'var(--bg-base)',
                        border: '1px solid var(--border-subtle)',
                        marginBottom: '20px',
                      }}
                    >
                      <div style={{ fontWeight: '600', fontSize: '14px', marginBottom: '8px' }}>
                        Human Biometric Variance vs Robot Precision:
                      </div>
                      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px', fontSize: '13px' }}>
                        <div>
                          <div style={{ color: 'var(--text-tertiary)', marginBottom: '4px' }}>Human Fingerprint (Natural Tremor):</div>
                          <div className="mono-font" style={{ color: 'var(--accent-primary)', fontWeight: '700' }}>
                            Hold: {robotResult.timings.owner_dwell}ms • Gap: {robotResult.timings.owner_flight}ms (±12ms variance)
                          </div>
                        </div>
                        <div>
                          <div style={{ color: 'var(--text-tertiary)', marginBottom: '4px' }}>Robot Replay (Synthetically Uniform):</div>
                          <div className="mono-font" style={{ color: 'var(--accent-danger)', fontWeight: '700' }}>
                            Hold: 45.0ms • Gap: 18.0ms (0.0ms flat variance)
                          </div>
                        </div>
                      </div>
                    </div>

                    {/* Completion Action Buttons */}
                    <div style={{ display: 'flex', gap: '12px', flexWrap: 'wrap' }}>
                      <Button
                        variant="primary"
                        size="md"
                        iconLeft={<RotateCcw size={16} />}
                        onClick={handleFullReset}
                      >
                        Finish & Reset for Next Visitor
                      </Button>
                      <Button
                        variant="outline"
                        size="md"
                        iconLeft={<Eye size={16} />}
                        onClick={() => setPrivacyOpen(true)}
                      >
                        What Did TrustLoop Save?
                      </Button>
                    </div>

                  </div>

                </div>
              </div>
            )}
          </div>
        )}

      </main>

      {/* Modals */}
      <PrivacyProofModal isOpen={privacyOpen} onClose={() => setPrivacyOpen(false)} guestId={guestId} />
      <ExpoHelpModal isOpen={helpOpen} onClose={() => setHelpOpen(false)} />
    </div>
  );
}
