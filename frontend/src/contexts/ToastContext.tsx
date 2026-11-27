import React, { createContext, useContext, useState, useCallback } from 'react';
import { CheckCircle2, AlertTriangle, AlertCircle, Info, X } from 'lucide-react';

export type ToastType = 'success' | 'error' | 'warning' | 'info';

export interface ToastMessage {
  id: string;
  type: ToastType;
  title: string;
  description?: string;
  duration?: number;
}

interface ToastContextType {
  toast: (message: Omit<ToastMessage, 'id'>) => void;
  success: (title: string, description?: string) => void;
  error: (title: string, description?: string) => void;
  warning: (title: string, description?: string) => void;
  info: (title: string, description?: string) => void;
  dismiss: (id: string) => void;
}

const ToastContext = createContext<ToastContextType | null>(null);

export const useToast = () => {
  const ctx = useContext(ToastContext);
  if (!ctx) throw new Error('useToast must be used within a ToastProvider');
  return ctx;
};

export const ToastProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [toasts, setToasts] = useState<ToastMessage[]>([]);

  const dismiss = useCallback((id: string) => {
    setToasts((prev) => prev.filter((t) => t.id !== id));
  }, []);

  const toast = useCallback(
    ({ type, title, description, duration = 4000 }: Omit<ToastMessage, 'id'>) => {
      const id = Math.random().toString(36).substring(2, 9);
      const newToast: ToastMessage = { id, type, title, description, duration };

      setToasts((prev) => [...prev, newToast]);

      if (duration > 0) {
        setTimeout(() => {
          dismiss(id);
        }, duration);
      }
    },
    [dismiss]
  );

  const success = useCallback((title: string, description?: string) => {
    toast({ type: 'success', title, description });
  }, [toast]);

  const error = useCallback((title: string, description?: string) => {
    toast({ type: 'error', title, description });
  }, [toast]);

  const warning = useCallback((title: string, description?: string) => {
    toast({ type: 'warning', title, description });
  }, [toast]);

  const info = useCallback((title: string, description?: string) => {
    toast({ type: 'info', title, description });
  }, [toast]);

  return (
    <ToastContext.Provider value={{ toast, success, error, warning, info, dismiss }}>
      {children}
      {/* Toast Notification Container */}
      <div
        style={{
          position: 'fixed',
          bottom: '24px',
          right: '24px',
          zIndex: 10000,
          display: 'flex',
          flexDirection: 'column',
          gap: '10px',
          maxWidth: '400px',
          width: 'calc(100% - 48px)',
          pointerEvents: 'none',
        }}
      >
        {toasts.map((t) => {
          let icon = <Info size={18} color="var(--accent-primary)" />;
          let border = 'var(--accent-primary-border)';
          let bgGlow = 'rgba(56, 189, 248, 0.08)';

          if (t.type === 'success') {
            icon = <CheckCircle2 size={18} color="var(--accent-trust)" />;
            border = 'var(--accent-trust-border)';
            bgGlow = 'rgba(16, 185, 129, 0.08)';
          } else if (t.type === 'error') {
            icon = <AlertCircle size={18} color="var(--accent-danger)" />;
            border = 'var(--accent-danger-border)';
            bgGlow = 'rgba(239, 68, 68, 0.08)';
          } else if (t.type === 'warning') {
            icon = <AlertTriangle size={18} color="var(--accent-warn)" />;
            border = 'var(--accent-warn-border)';
            bgGlow = 'rgba(245, 158, 11, 0.08)';
          }

          return (
            <div
              key={t.id}
              className="card"
              style={{
                pointerEvents: 'auto',
                padding: '14px 16px',
                backgroundColor: 'var(--bg-surface)',
                border: `1px solid ${border}`,
                boxShadow: 'var(--shadow-lg), 0 0 20px rgba(0,0,0,0.5)',
                display: 'flex',
                alignItems: 'flex-start',
                gap: '12px',
                borderRadius: 'var(--radius-md)',
                background: `linear-gradient(135deg, ${bgGlow} 0%, var(--bg-surface) 100%)`,
                animation: 'subtle-pulse 0.2s ease-out',
              }}
            >
              <div style={{ flexShrink: 0, marginTop: '2px' }}>{icon}</div>
              <div style={{ flex: 1 }}>
                <div style={{ fontSize: '13px', fontWeight: '600', color: 'var(--text-primary)' }}>
                  {t.title}
                </div>
                {t.description && (
                  <div style={{ fontSize: '12px', color: 'var(--text-secondary)', marginTop: '2px', lineHeight: '1.4' }}>
                    {t.description}
                  </div>
                )}
              </div>
              <button
                onClick={() => dismiss(t.id)}
                aria-label="Dismiss toast"
                style={{
                  background: 'none',
                  border: 'none',
                  color: 'var(--text-tertiary)',
                  cursor: 'pointer',
                  padding: '2px',
                  display: 'flex',
                  alignItems: 'center',
                }}
              >
                <X size={14} />
              </button>
            </div>
          );
        })}
      </div>
    </ToastContext.Provider>
  );
};
