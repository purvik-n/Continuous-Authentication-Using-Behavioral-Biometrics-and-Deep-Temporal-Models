import React, { useState } from 'react';
import { HelpCircle } from 'lucide-react';

export const GLOSSARY: Record<string, string> = {
  'isolation forest': 'An unsupervised AI algorithm that isolates anomalies by partitioning numerical features until unusual typing rhythms stand out.',
  'eer': 'Equal Error Rate: The operational sweet-spot where the chance of falsely rejecting a real user equals the chance of falsely accepting an impostor.',
  'equal error rate': 'The operational sweet-spot where the chance of falsely rejecting a real user equals the chance of falsely accepting an impostor.',
  'websockets': 'A persistent, low-latency digital pipeline sending keystroke hold/gap measurements to the backend with zero delay.',
  'dwell time': 'The precise number of milliseconds a typist holds down a key before letting go.',
  'flight time': 'The time interval (in milliseconds) between releasing one key and pressing the next.',
  'zero trust': 'A security philosophy meaning "never trust, always verify" — checking identity continuously throughout a session.',
  'continuous authentication': 'Passive, uninterrupted identity verification running silently in the background while you work.',
  'behavioral biometrics': 'Measuring how you interact with hardware (typing rhythm, mouse curvature) rather than physical traits like fingerprints or face scans.',
  'telemetry': 'Automated collection and transmission of live timing intervals and network health data.',
};

interface GlossaryTooltipProps {
  term: string;
  children?: React.ReactNode;
  explanation?: string;
}

export default function GlossaryTooltip({ term, children, explanation }: GlossaryTooltipProps) {
  const [show, setShow] = useState(false);
  const text = children || term;
  const lookupKey = term.toLowerCase().trim();
  const definition = explanation || GLOSSARY[lookupKey] || 'A technical security parameter used by TrustLoop.';

  return (
    <span
      style={{ position: 'relative', display: 'inline-flex', alignItems: 'center', cursor: 'help' }}
      onMouseEnter={() => setShow(true)}
      onMouseLeave={() => setShow(false)}
      onClick={() => setShow(!show)}
    >
      <span
        style={{
          borderBottom: '1px dashed var(--accent-primary)',
          color: 'var(--text-primary)',
          fontWeight: '500',
        }}
      >
        {text}
      </span>
      <HelpCircle size={12} color="var(--accent-primary)" style={{ marginLeft: '3px', opacity: 0.7 }} />

      {show && (
        <span
          role="tooltip"
          style={{
            position: 'absolute',
            bottom: '125%',
            left: '50%',
            transform: 'translateX(-50%)',
            backgroundColor: 'var(--bg-elevated)',
            color: 'var(--text-primary)',
            border: '1px solid var(--accent-primary-border)',
            borderRadius: 'var(--radius-sm)',
            padding: '8px 12px',
            fontSize: '12px',
            lineHeight: '1.4',
            width: 'max-content',
            maxWidth: '260px',
            boxShadow: 'var(--shadow-lg)',
            zIndex: 1000,
            pointerEvents: 'none',
            textAlign: 'left',
          }}
        >
          <strong style={{ color: 'var(--accent-primary)', display: 'block', marginBottom: '2px' }}>
            {term}
          </strong>
          {definition}
        </span>
      )}
    </span>
  );
}
