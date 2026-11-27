import React from 'react';

export type StatusVariant =
  | 'MONITOR'
  | 'STEP-UP'
  | 'LOCK'
  | 'Detected'
  | 'active'
  | 'locked'
  | 'ended'
  | 'offline'
  | 'online'
  | 'protected'
  | 'warning'
  | 'critical'
  | 'optimal'
  | 'info';

export interface StatusBadgeProps {
  status: string | StatusVariant;
  label?: string;
  size?: 'sm' | 'md' | 'lg';
  showDot?: boolean;
  className?: string;
}

export const StatusBadge: React.FC<StatusBadgeProps> = ({
  status,
  label,
  size = 'md',
  showDot = true,
  className = '',
}) => {
  const norm = String(status).toUpperCase();

  let color = 'var(--text-secondary)';
  let bg = 'rgba(148, 163, 184, 0.1)';
  let border = 'rgba(148, 163, 184, 0.2)';
  let pulse = false;

  if (norm === 'MONITOR' || norm === 'ACTIVE' || norm === 'OPTIMAL' || norm === 'PROTECTED' || norm === 'ONLINE') {
    color = 'var(--accent-trust)';
    bg = 'var(--accent-trust-subtle)';
    border = 'var(--accent-trust-border)';
    pulse = true;
  } else if (norm === 'STEP-UP' || norm === 'WARNING' || norm === 'RECONNECTING') {
    color = 'var(--accent-warn)';
    bg = 'var(--accent-warn-subtle)';
    border = 'var(--accent-warn-border)';
    pulse = true;
  } else if (norm === 'LOCK' || norm === 'LOCKED' || norm === 'DETECTED' || norm === 'CRITICAL' || norm === 'DISCONNECTED') {
    color = 'var(--accent-danger)';
    bg = 'var(--accent-danger-subtle)';
    border = 'var(--accent-danger-border)';
    pulse = true;
  } else if (norm === 'OFFLINE' || norm === 'AIR-GAPPED') {
    color = '#cbd5e1';
    bg = 'rgba(255, 255, 255, 0.08)';
    border = 'rgba(255, 255, 255, 0.15)';
  } else if (norm === 'ENDED' || norm === 'CLOSED') {
    color = 'var(--text-tertiary)';
    bg = 'var(--bg-elevated)';
    border = 'var(--border-subtle)';
  } else {
    color = 'var(--accent-primary)';
    bg = 'var(--accent-primary-subtle)';
    border = 'var(--accent-primary-border)';
  }

  const paddingMap = {
    sm: '2px 8px',
    md: '4px 10px',
    lg: '6px 14px',
  };

  const fontMap = {
    sm: '11px',
    md: '12px',
    lg: '13px',
  };

  const dotSize = {
    sm: '5px',
    md: '6px',
    lg: '8px',
  };

  return (
    <span
      className={`mono-font ${className}`}
      style={{
        display: 'inline-flex',
        alignItems: 'center',
        gap: '6px',
        padding: paddingMap[size],
        fontSize: fontMap[size],
        fontWeight: '600',
        color,
        backgroundColor: bg,
        border: `1px solid ${border}`,
        borderRadius: 'var(--radius-full)',
        textTransform: 'uppercase',
        letterSpacing: '0.04em',
        whiteSpace: 'nowrap',
      }}
    >
      {showDot && (
        <span
          className={pulse ? 'animate-pulse-dot' : ''}
          style={{
            width: dotSize[size],
            height: dotSize[size],
            borderRadius: '50%',
            backgroundColor: color,
            flexShrink: 0,
            boxShadow: pulse ? `0 0 8px ${color}` : 'none',
          }}
        />
      )}
      {label || status}
    </span>
  );
};

export default StatusBadge;
