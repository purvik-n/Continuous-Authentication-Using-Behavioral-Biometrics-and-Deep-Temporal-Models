import React from 'react';
import { HelpCircle, Fingerprint, Shield, Zap, Lock, Sparkles, BookOpen } from 'lucide-react';
import { Modal, Button } from './common';

interface ExpoHelpModalProps {
  isOpen: boolean;
  onClose: () => void;
}

export default function ExpoHelpModal({ isOpen, onClose }: ExpoHelpModalProps) {
  if (!isOpen) return null;

  return (
    <Modal
      isOpen={isOpen}
      onClose={onClose}
      title="Expo Visitor Guide: Continuous Biometrics"
      maxWidth="720px"
      footer={
        <div style={{ display: 'flex', justifyContent: 'flex-end', width: '100%' }}>
          <Button variant="primary" onClick={onClose}>
            Got it, Let's Try!
          </Button>
        </div>
      }
    >
      <div style={{ display: 'flex', flexDirection: 'column', gap: '20px', fontSize: '15px', lineHeight: '1.6' }}>
        
        {/* Welcome Hero */}
        <div
          style={{
            padding: '16px 20px',
            borderRadius: 'var(--radius-md)',
            background: 'linear-gradient(135deg, rgba(56, 189, 248, 0.12), rgba(16, 185, 129, 0.12))',
            border: '1px solid var(--accent-primary-border)',
          }}
        >
          <div style={{ fontWeight: '700', fontSize: '18px', color: 'var(--text-primary)', display: 'flex', alignItems: 'center', gap: '8px' }}>
            <Sparkles color="var(--accent-primary)" size={20} />
            Welcome Expo Visitors & Students!
          </div>
          <p style={{ color: 'var(--text-secondary)', marginTop: '6px', fontSize: '14px' }}>
            Traditional security only checks who you are at <strong>login time</strong> (like showing your student ID once at the door).
            <strong> TrustLoop</strong> introduces <em>Continuous Authentication</em>: verifying you silently every second you type and move your mouse!
          </p>
        </div>

        {/* 3 Step Guide */}
        <div>
          <h3 style={{ fontSize: '16px', fontWeight: '700', color: 'var(--text-primary)', marginBottom: '12px' }}>
            How to try TrustLoop right now:
          </h3>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '12px' }}>
            <div
              style={{
                padding: '16px',
                borderRadius: 'var(--radius-sm)',
                backgroundColor: 'var(--bg-elevated)',
                border: '1px solid var(--border-subtle)',
              }}
            >
              <div style={{ color: 'var(--accent-primary)', fontWeight: '700', fontSize: '14px', marginBottom: '4px' }}>
                1. Teach Your Rhythm
              </div>
              <div style={{ fontSize: '13px', color: 'var(--text-secondary)' }}>
                Click <strong>"Try it yourself"</strong> and type a short sentence 5 times. TrustLoop learns your micro-second finger hold timings!
              </div>
            </div>

            <div
              style={{
                padding: '16px',
                borderRadius: 'var(--radius-sm)',
                backgroundColor: 'var(--bg-elevated)',
                border: '1px solid var(--border-subtle)',
              }}
            >
              <div style={{ color: 'var(--accent-warn)', fontWeight: '700', fontSize: '14px', marginBottom: '4px' }}>
                2. Impostor Round
              </div>
              <div style={{ fontSize: '13px', color: 'var(--text-secondary)' }}>
                Pass the keyboard to your friend or classmate. Ask them to type the exact same sentence. Watch the trust meter react!
              </div>
            </div>

            <div
              style={{
                padding: '16px',
                borderRadius: 'var(--radius-sm)',
                backgroundColor: 'var(--bg-elevated)',
                border: '1px solid var(--border-subtle)',
              }}
            >
              <div style={{ color: 'var(--accent-danger)', fontWeight: '700', fontSize: '14px', marginBottom: '4px' }}>
                3. Robot Round
              </div>
              <div style={{ fontSize: '13px', color: 'var(--text-secondary)' }}>
                Click the bot replay attack button. Watch TrustLoop catch mechanical, robotic timing and block access instantly!
              </div>
            </div>
          </div>
        </div>

        {/* Quick Kiosk Shortcuts */}
        <div
          style={{
            padding: '14px 18px',
            borderRadius: 'var(--radius-sm)',
            backgroundColor: 'var(--bg-base)',
            border: '1px solid var(--border-subtle)',
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            fontSize: '13px',
          }}
        >
          <div>
            <strong>Kiosk Shortcuts: </strong>
            Press <kbd style={{ background: 'var(--bg-elevated)', border: '1px solid var(--border-subtle)', borderRadius: '4px', padding: '2px 6px', fontWeight: 'bold' }}>R</kbd> or click <strong>"Next Visitor"</strong> to reset data anytime.
          </div>
          <div style={{ color: 'var(--text-tertiary)' }}>
            Auto-resets after 60s idle
          </div>
        </div>

      </div>
    </Modal>
  );
}
