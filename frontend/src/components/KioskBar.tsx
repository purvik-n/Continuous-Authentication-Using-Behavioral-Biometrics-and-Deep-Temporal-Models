import React from 'react';
import { RotateCcw, Maximize, Minimize, HelpCircle, Shield, WifiOff, Sparkles, Eye } from 'lucide-react';
import { useKioskManager } from '../hooks/useKioskManager';
import ExpoHelpModal from './ExpoHelpModal';
import PrivacyProofModal from './PrivacyProofModal';

export default function KioskBar() {
  const {
    isDemoMode,
    isFullscreen,
    toggleFullscreen,
    idleWarning,
    resetToNextVisitor,
    isHelpOpen,
    setIsHelpOpen,
    isPrivacyOpen,
    setIsPrivacyOpen,
    isOffline,
  } = useKioskManager();

  if (!isDemoMode) return null;

  return (
    <>
      {/* Idle Countdown Warning Alert */}
      {idleWarning !== null && (
        <div
          style={{
            position: 'fixed',
            top: '16px',
            left: '50%',
            transform: 'translateX(-50%)',
            zIndex: 10000,
            padding: '12px 24px',
            borderRadius: 'var(--radius-md)',
            backgroundColor: 'var(--accent-warn)',
            color: '#000',
            fontWeight: '700',
            fontSize: '15px',
            display: 'flex',
            alignItems: 'center',
            gap: '12px',
            boxShadow: '0 8px 30px rgba(0,0,0,0.6)',
            animation: 'pulse 1s infinite alternate',
          }}
        >
          <span>Visitor idle. Resetting demo in {idleWarning}s...</span>
          <button
            onClick={() => window.dispatchEvent(new MouseEvent('mousemove'))}
            style={{
              padding: '4px 10px',
              borderRadius: '4px',
              backgroundColor: '#000',
              color: '#fff',
              border: 'none',
              cursor: 'pointer',
              fontWeight: '600',
              fontSize: '13px',
            }}
          >
            I'm Still Here
          </button>
        </div>
      )}

      {/* Floating Kiosk Controls Header */}
      <div
        className="kiosk-bar"
        style={{
          position: 'fixed',
          top: '12px',
          right: '16px',
          zIndex: 9999,
          display: 'flex',
          alignItems: 'center',
          gap: '8px',
          padding: '6px 12px',
          borderRadius: '24px',
          backgroundColor: 'rgba(17, 23, 38, 0.88)',
          backdropFilter: 'blur(12px)',
          border: '1px solid var(--border-strong)',
          boxShadow: 'var(--shadow-lg)',
        }}
      >
        {/* Offline Badge */}
        {isOffline && (
          <span
            style={{
              display: 'inline-flex',
              alignItems: 'center',
              gap: '4px',
              padding: '4px 8px',
              borderRadius: '12px',
              backgroundColor: 'rgba(239, 68, 68, 0.15)',
              color: 'var(--accent-danger)',
              fontSize: '11px',
              fontWeight: '600',
            }}
            title="Running in local offline mode without external internet connections."
          >
            <WifiOff size={12} /> Offline
          </span>
        )}

        {/* Demo Mode Badge */}
        <span
          style={{
            display: 'inline-flex',
            alignItems: 'center',
            gap: '4px',
            padding: '4px 10px',
            borderRadius: '12px',
            backgroundColor: 'var(--accent-primary-subtle)',
            color: 'var(--accent-primary)',
            fontSize: '12px',
            fontWeight: '700',
            letterSpacing: '0.02em',
          }}
        >
          <Sparkles size={12} /> Demo Mode
        </span>

        {/* Privacy Proof Button */}
        <button
          onClick={() => setIsPrivacyOpen(true)}
          style={{
            display: 'flex',
            alignItems: 'center',
            gap: '6px',
            padding: '6px 12px',
            borderRadius: '16px',
            backgroundColor: 'var(--bg-elevated)',
            border: '1px solid var(--border-subtle)',
            color: 'var(--text-secondary)',
            fontSize: '12px',
            fontWeight: '600',
            cursor: 'pointer',
            transition: 'all 0.2s',
          }}
          title="Inspect stored data to verify zero personal text is collected."
        >
          <Eye size={13} color="var(--accent-trust)" /> Privacy Proof
        </button>

        {/* Fullscreen Toggle */}
        <button
          onClick={toggleFullscreen}
          style={{
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            width: '32px',
            height: '32px',
            borderRadius: '50%',
            backgroundColor: 'var(--bg-elevated)',
            border: '1px solid var(--border-subtle)',
            color: 'var(--text-secondary)',
            cursor: 'pointer',
          }}
          title={isFullscreen ? "Exit Fullscreen" : "Projector Fullscreen (F11)"}
        >
          {isFullscreen ? <Minimize size={14} /> : <Maximize size={14} />}
        </button>

        {/* Persistent Help Button */}
        <button
          onClick={() => setIsHelpOpen(true)}
          style={{
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            width: '32px',
            height: '32px',
            borderRadius: '50%',
            backgroundColor: 'var(--accent-primary-subtle)',
            border: '1px solid var(--accent-primary-border)',
            color: 'var(--accent-primary)',
            cursor: 'pointer',
            fontWeight: '800',
          }}
          title="Expo Visitor Guide & Help"
        >
          <HelpCircle size={16} />
        </button>

        {/* Big Next Visitor Button */}
        <button
          onClick={resetToNextVisitor}
          style={{
            display: 'flex',
            alignItems: 'center',
            gap: '6px',
            padding: '7px 14px',
            borderRadius: '16px',
            backgroundColor: 'var(--accent-primary)',
            color: '#000',
            border: 'none',
            fontSize: '13px',
            fontWeight: '700',
            cursor: 'pointer',
            boxShadow: '0 0 12px rgba(56, 189, 248, 0.4)',
            transition: 'transform 0.1s ease',
          }}
          title="Press R or click to reset for next visitor"
        >
          <RotateCcw size={14} /> Next Visitor
          <kbd
            style={{
              padding: '1px 5px',
              borderRadius: '4px',
              backgroundColor: 'rgba(0,0,0,0.15)',
              fontSize: '10px',
              fontWeight: '800',
            }}
          >
            R
          </kbd>
        </button>
      </div>

      {/* Persistent Bottom Floating "?" Button (Always accessible) */}
      <button
        onClick={() => setIsHelpOpen(true)}
        style={{
          position: 'fixed',
          bottom: '24px',
          right: '24px',
          zIndex: 9998,
          width: '46px',
          height: '46px',
          borderRadius: '50%',
          backgroundColor: 'var(--bg-elevated)',
          border: '2px solid var(--accent-primary)',
          color: 'var(--accent-primary)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          boxShadow: '0 6px 20px rgba(56, 189, 248, 0.3)',
          cursor: 'pointer',
          transition: 'all 0.2s',
        }}
        title="Expo Visitor Guide (?)"
      >
        <span style={{ fontSize: '20px', fontWeight: '800' }}>?</span>
      </button>

      {/* Modals */}
      <ExpoHelpModal isOpen={isHelpOpen} onClose={() => setIsHelpOpen(false)} />
      <PrivacyProofModal isOpen={isPrivacyOpen} onClose={() => setIsPrivacyOpen(false)} />
    </>
  );
}
