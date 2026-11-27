import React from 'react';
import { Loader2 } from 'lucide-react';

export interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: 'primary' | 'secondary' | 'danger' | 'outline' | 'ghost';
  size?: 'sm' | 'md' | 'lg';
  loading?: boolean;
  iconLeft?: React.ReactNode;
  iconRight?: React.ReactNode;
}

export const Button: React.FC<ButtonProps> = ({
  variant = 'primary',
  size = 'md',
  loading = false,
  iconLeft,
  iconRight,
  disabled,
  children,
  className = '',
  style,
  ...props
}) => {
  const sizeStyles: Record<string, React.CSSProperties> = {
    sm: { padding: '6px 12px', fontSize: '12px', borderRadius: '6px' },
    md: { padding: '9px 16px', fontSize: '13px', borderRadius: '8px' },
    lg: { padding: '12px 22px', fontSize: '15px', borderRadius: '10px' },
  };

  const getVariantClass = () => {
    switch (variant) {
      case 'primary': return 'btn-primary';
      case 'secondary': return 'btn-secondary';
      case 'danger': return 'btn-danger';
      case 'outline': return 'btn-outline';
      case 'ghost': return 'btn-outline';
      default: return 'btn-primary';
    }
  };

  const ghostStyle: React.CSSProperties = variant === 'ghost' ? {
    border: 'none',
    backgroundColor: 'transparent',
  } : {};

  return (
    <button
      className={`${getVariantClass()} ${className}`}
      disabled={disabled || loading}
      style={{
        ...sizeStyles[size],
        ...ghostStyle,
        ...style,
      }}
      {...props}
    >
      {loading ? (
        <Loader2 size={size === 'sm' ? 14 : (size === 'lg' ? 18 : 16)} className="animate-spin" />
      ) : (
        iconLeft
      )}
      {children}
      {!loading && iconRight}
    </button>
  );
};

export default Button;
