import React from 'react';
import { TrendingUp, TrendingDown, Minus } from 'lucide-react';

export interface KPICardProps {
  label: string;
  value: string | number;
  subtext?: string;
  trend?: string;
  trendDirection?: 'up' | 'down' | 'neutral';
  trendIsGood?: boolean;
  icon?: React.ReactNode;
  accentColor?: string;
  onClick?: () => void;
  className?: string;
}

export const KPICard: React.FC<KPICardProps> = ({
  label,
  value,
  subtext,
  trend,
  trendDirection = 'neutral',
  trendIsGood = true,
  icon,
  accentColor = 'var(--accent-primary)',
  onClick,
  className = '',
}) => {
  const getTrendColor = () => {
    if (trendDirection === 'neutral') return 'var(--text-tertiary)';
    if (trendIsGood) {
      return trendDirection === 'up' ? 'var(--accent-trust)' : 'var(--accent-danger)';
    }
    return trendDirection === 'up' ? 'var(--accent-danger)' : 'var(--accent-trust)';
  };

  return (
    <div
      className={`card ${onClick ? 'card-interactive' : ''} ${className}`}
      onClick={onClick}
      style={{
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'space-between',
        position: 'relative',
        overflow: 'hidden',
      }}
    >
      <div style={{ display: 'flex', alignItems: 'flex-start', justifyContent: 'space-between', marginBottom: '12px' }}>
        <span style={{ fontSize: '13px', fontWeight: '500', color: 'var(--text-secondary)', letterSpacing: '0.02em' }}>
          {label}
        </span>
        {icon && (
          <div
            style={{
              padding: '8px',
              borderRadius: '8px',
              backgroundColor: 'var(--bg-elevated)',
              color: accentColor,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              border: '1px solid var(--border-subtle)',
            }}
          >
            {icon}
          </div>
        )}
      </div>

      <div style={{ marginBottom: '8px' }}>
        <div
          className="display-font"
          style={{
            fontSize: '32px',
            fontWeight: '700',
            color: 'var(--text-primary)',
            letterSpacing: '-0.03em',
            lineHeight: 1.1,
          }}
        >
          {value}
        </div>
      </div>

      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', fontSize: '12px' }}>
        {trend && (
          <div
            style={{
              display: 'flex',
              alignItems: 'center',
              gap: '4px',
              fontWeight: '600',
              color: getTrendColor(),
            }}
          >
            {trendDirection === 'up' && <TrendingUp size={13} />}
            {trendDirection === 'down' && <TrendingDown size={13} />}
            {trendDirection === 'neutral' && <Minus size={13} />}
            <span>{trend}</span>
          </div>
        )}

        {subtext && (
          <span style={{ color: 'var(--text-tertiary)', fontSize: '12px' }}>
            {subtext}
          </span>
        )}
      </div>
    </div>
  );
};

export default KPICard;
