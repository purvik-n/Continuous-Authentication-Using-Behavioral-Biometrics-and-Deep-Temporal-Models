import React from 'react';
import { AlertCircle, RefreshCw } from 'lucide-react';
import Button from './Button';

export interface ErrorStateProps {
  title?: string;
  message: string;
  onRetry?: () => void;
  retryLabel?: string;
  className?: string;
  style?: React.CSSProperties;
}

export const ErrorState: React.FC<ErrorStateProps> = ({
  title = 'System Telemetry Error',
  message,
  onRetry,
  retryLabel = 'Retry Connection',
  className = '',
  style,
}) => {
  return (
    <div
      className={`card ${className}`}
      style={{
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        textAlign: 'center',
        padding: '36px 24px',
        backgroundColor: 'rgba(239, 68, 68, 0.05)',
        border: '1px solid var(--accent-danger-border)',
        borderRadius: 'var(--radius-lg)',
        boxShadow: 'var(--shadow-glow-red)',
        ...style,
      }}
    >
      <div
        style={{
          width: '48px',
          height: '48px',
          borderRadius: '12px',
          backgroundColor: 'var(--accent-danger-subtle)',
          color: 'var(--accent-danger)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          marginBottom: '14px',
          border: '1px solid var(--accent-danger-border)',
        }}
      >
        <AlertCircle size={26} />
      </div>

      <h3
        style={{
          fontSize: '16px',
          fontWeight: '600',
          color: 'var(--text-primary)',
          marginBottom: '6px',
        }}
      >
        {title}
      </h3>

      <p
        style={{
          fontSize: '13px',
          color: 'var(--text-secondary)',
          maxWidth: '460px',
          lineHeight: '1.5',
          marginBottom: onRetry ? '18px' : 0,
        }}
      >
        {message}
      </p>

      {onRetry && (
        <Button
          variant="outline"
          size="sm"
          onClick={onRetry}
          iconLeft={<RefreshCw size={14} />}
          style={{ borderColor: 'var(--accent-danger-border)', color: 'var(--accent-danger)' }}
        >
          {retryLabel}
        </Button>
      )}
    </div>
  );
};

export default ErrorState;
