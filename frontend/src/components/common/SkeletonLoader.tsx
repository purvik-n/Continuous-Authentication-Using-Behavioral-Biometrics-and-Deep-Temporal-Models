import React from 'react';

export interface SkeletonProps {
  width?: string | number;
  height?: string | number;
  borderRadius?: string;
  variant?: 'text' | 'rect' | 'circle' | 'card' | 'table-row';
  count?: number;
  className?: string;
  style?: React.CSSProperties;
}

export const SkeletonLoader: React.FC<SkeletonProps> = ({
  width = '100%',
  height,
  borderRadius,
  variant = 'rect',
  count = 1,
  className = '',
  style,
}) => {
  const getDefaultHeight = () => {
    switch (variant) {
      case 'text': return '16px';
      case 'circle': return width || '40px';
      case 'card': return '140px';
      case 'table-row': return '48px';
      default: return '24px';
    }
  };

  const getDefaultRadius = () => {
    if (borderRadius) return borderRadius;
    switch (variant) {
      case 'text': return '4px';
      case 'circle': return '50%';
      case 'card': return 'var(--radius-lg)';
      case 'table-row': return '6px';
      default: return 'var(--radius-sm)';
    }
  };

  const computedHeight = height || getDefaultHeight();
  const computedRadius = getDefaultRadius();
  const computedWidth = variant === 'circle' ? computedHeight : width;

  const skeletonItem = (index: number) => (
    <div
      key={index}
      className={`skeleton-pulse ${className}`}
      style={{
        width: computedWidth,
        height: computedHeight,
        borderRadius: computedRadius,
        backgroundColor: 'var(--bg-elevated)',
        border: '1px solid var(--border-subtle)',
        position: 'relative',
        overflow: 'hidden',
        marginBottom: count > 1 ? '10px' : 0,
        ...style,
      }}
    >
      <div
        style={{
          position: 'absolute',
          top: 0,
          left: 0,
          right: 0,
          bottom: 0,
          background: 'linear-gradient(90deg, transparent 0%, rgba(255, 255, 255, 0.05) 50%, transparent 100%)',
          animation: 'skeleton-shimmer 1.8s infinite linear',
        }}
      />
      <style>{`
        @keyframes skeleton-shimmer {
          0% { transform: translateX(-100%); }
          100% { transform: translateX(100%); }
        }
      `}</style>
    </div>
  );

  return (
    <>
      {Array.from({ length: count }).map((_, i) => skeletonItem(i))}
    </>
  );
};

export default SkeletonLoader;
