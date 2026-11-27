import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { 
  ShieldCheck, User, Key, Users, Lock, ArrowRight, 
  HelpCircle, CheckCircle2, AlertCircle, Sparkles 
} from 'lucide-react';
import { API_BASE_URL } from './config';
import { useAuth } from './contexts/AuthContext';
import { Button, Modal } from './components/common';

interface Employee {
  username: string;
  full_name: string;
  department?: string;
}

export default function Login() {
  const [mode, setMode] = useState<'employee' | 'admin'>('employee');
  const [employees, setEmployees] = useState<Employee[]>([]);
  
  const [selectedEmp, setSelectedEmp] = useState('');
  const [adminUser, setAdminUser] = useState('');
  const [password, setPassword] = useState('');
  
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  
  // Password Recovery Modal State
  const [recoveryOpen, setRecoveryOpen] = useState(false);
  const [recoveryUser, setRecoveryUser] = useState('');
  const [recoveryStep, setRecoveryStep] = useState<'request' | 'reset'>('request');
  const [recoveryToken, setRecoveryToken] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [recoveryLoading, setRecoveryLoading] = useState(false);
  const [recoveryMsg, setRecoveryMsg] = useState<{ type: 'success' | 'error'; text: string } | null>(null);

  const navigate = useNavigate();
  const auth = useAuth();

  useEffect(() => {
    fetch(`${API_BASE_URL}/api/auth/users`)
      .then(res => res.json())
      .then(data => {
        if (Array.isArray(data)) {
          setEmployees(data);
          if (data.length > 0) setSelectedEmp(data[0].username);
        }
      })
      .catch(err => console.error("Failed to fetch users:", err));
  }, []);

  const handleQuickFill = (targetMode: 'admin' | 'employee', user: string, pass: string) => {
    setMode(targetMode);
    setError('');
    if (targetMode === 'admin') {
      setAdminUser(user);
    } else {
      setSelectedEmp(user);
    }
    setPassword(pass);
  };

  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    const username = mode === 'employee' ? selectedEmp : adminUser;
    
    if (!username) {
      setError('Please select an ID or enter a username.');
      setLoading(false);
      return;
    }

    try {
      const response = await fetch(`${API_BASE_URL}/api/auth/login`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username, password })
      });

      if (!response.ok) {
        const data = await response.json().catch(() => ({}));
        throw new Error(data.detail || 'Invalid credentials or account locked.');
      }

      const data = await response.json();
      auth.login(data);

      if (data.role === 'admin') {
        navigate('/admin/overview');
      } else {
        navigate('/dashboard/workspace');
      }
    } catch (err: any) {
      setError(err.message || 'Login failed. Please check your credentials.');
    } finally {
      setLoading(false);
    }
  };

  // Password recovery request
  const handleRequestRecovery = async (e: React.FormEvent) => {
    e.preventDefault();
    setRecoveryLoading(true);
    setRecoveryMsg(null);
    try {
      const res = await fetch(`${API_BASE_URL}/api/auth/recover_password`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username: recoveryUser })
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || 'Recovery request failed');
      
      setRecoveryMsg({ 
        type: 'success', 
        text: data.recovery_token 
          ? `Recovery token generated: ${data.recovery_token}` 
          : 'Recovery token sent to administrator / corporate email.' 
      });
      if (data.recovery_token) {
        setRecoveryToken(data.recovery_token);
      }
      setRecoveryStep('reset');
    } catch (err: any) {
      setRecoveryMsg({ type: 'error', text: err.message });
    } finally {
      setRecoveryLoading(false);
    }
  };

  // Password recovery reset
  const handleResetPassword = async (e: React.FormEvent) => {
    e.preventDefault();
    setRecoveryLoading(true);
    setRecoveryMsg(null);
    try {
      const res = await fetch(`${API_BASE_URL}/api/auth/reset_password`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          username: recoveryUser,
          recovery_token: recoveryToken,
          new_password: newPassword
        })
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || 'Password reset failed');

      setRecoveryMsg({ type: 'success', text: 'Password successfully updated! You can now log in.' });
      setTimeout(() => {
        setPassword(newPassword);
        if (recoveryUser === 'admin') {
          setMode('admin');
          setAdminUser('admin');
        } else {
          setMode('employee');
          setSelectedEmp(recoveryUser);
        }
        setRecoveryOpen(false);
        setRecoveryStep('request');
      }, 1500);
    } catch (err: any) {
      setRecoveryMsg({ type: 'error', text: err.message });
    } finally {
      setRecoveryLoading(false);
    }
  };

  const selectedFullName = employees.find(e => e.username === selectedEmp)?.full_name || '';

  return (
    <div
      className="premium-gradient-bg"
      style={{
        minHeight: '100vh',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: '24px',
      }}
    >
      <div
        className="card glass-panel relative-z-1"
        style={{
          maxWidth: '440px',
          width: '100%',
          backgroundColor: 'var(--bg-surface)',
          border: '1px solid var(--border-subtle)',
          boxShadow: 'var(--shadow-lg), 0 0 40px rgba(0, 0, 0, 0.7)',
          padding: '36px 32px',
        }}
      >
        {/* Logo & Headline */}
        <div style={{ textAlign: 'center', marginBottom: '28px' }}>
          <div
            style={{
              display: 'inline-flex',
              padding: '14px',
              backgroundColor: 'var(--accent-primary-subtle)',
              border: '1px solid var(--accent-primary-border)',
              borderRadius: '16px',
              marginBottom: '16px',
              boxShadow: 'var(--shadow-glow)',
            }}
          >
            <ShieldCheck size={36} color="var(--accent-primary)" />
          </div>
          <h1
            className="display-font"
            style={{
              fontSize: '28px',
              fontWeight: '700',
              marginBottom: '6px',
              color: 'var(--text-primary)',
              letterSpacing: '-0.02em',
            }}
          >
            TrustLoop
          </h1>
          <p style={{ color: 'var(--text-secondary)', fontSize: '13px', lineHeight: '1.4' }}>
            Continuous Behavioral Authentication & Zero-Trust Telemetry
          </p>
        </div>

        {/* Quick Demo Fill Pills */}
        <div style={{ marginBottom: '20px' }}>
          <div style={{ fontSize: '11px', color: 'var(--text-tertiary)', fontWeight: '600', textTransform: 'uppercase', letterSpacing: '0.05em', marginBottom: '8px', display: 'flex', alignItems: 'center', gap: '4px' }}>
            <Sparkles size={12} color="var(--accent-primary)" /> Demo Quick-Fill
          </div>
          <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap' }}>
            <button
              type="button"
              onClick={() => handleQuickFill('admin', 'admin', 'admin123')}
              style={{
                fontSize: '11px',
                padding: '4px 10px',
                borderRadius: 'var(--radius-full)',
                backgroundColor: 'var(--bg-elevated)',
                border: '1px solid var(--border-subtle)',
                color: 'var(--accent-primary)',
                cursor: 'pointer',
                fontWeight: '600',
              }}
            >
              admin / admin123
            </button>
            <button
              type="button"
              onClick={() => handleQuickFill('employee', 'emp_01', 'password123')}
              style={{
                fontSize: '11px',
                padding: '4px 10px',
                borderRadius: 'var(--radius-full)',
                backgroundColor: 'var(--bg-elevated)',
                border: '1px solid var(--border-subtle)',
                color: 'var(--accent-trust)',
                cursor: 'pointer',
                fontWeight: '600',
              }}
            >
              emp_01 (Alice)
            </button>
            <button
              type="button"
              onClick={() => handleQuickFill('employee', 'emp_02', 'password456')}
              style={{
                fontSize: '11px',
                padding: '4px 10px',
                borderRadius: 'var(--radius-full)',
                backgroundColor: 'var(--bg-elevated)',
                border: '1px solid var(--border-subtle)',
                color: 'var(--accent-warn)',
                cursor: 'pointer',
                fontWeight: '600',
              }}
            >
              emp_02 (Bob)
            </button>
          </div>
        </div>

        {/* Mode Toggle */}
        <div
          style={{
            display: 'flex',
            backgroundColor: 'var(--bg-elevated)',
            borderRadius: 'var(--radius-sm)',
            padding: '4px',
            marginBottom: '22px',
            border: '1px solid var(--border-subtle)',
          }}
        >
          <button
            type="button"
            onClick={() => { setMode('employee'); setError(''); }}
            style={{
              flex: 1,
              padding: '8px',
              borderRadius: '6px',
              border: 'none',
              backgroundColor: mode === 'employee' ? 'var(--bg-surface)' : 'transparent',
              boxShadow: mode === 'employee' ? '0 1px 3px rgba(0,0,0,0.4)' : 'none',
              color: mode === 'employee' ? 'var(--text-primary)' : 'var(--text-secondary)',
              fontWeight: mode === 'employee' ? '600' : '500',
              fontSize: '13px',
              cursor: 'pointer',
              transition: 'all 0.15s ease',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              gap: '6px',
            }}
          >
            <Users size={15} /> Employee
          </button>
          <button
            type="button"
            onClick={() => { setMode('admin'); setError(''); }}
            style={{
              flex: 1,
              padding: '8px',
              borderRadius: '6px',
              border: 'none',
              backgroundColor: mode === 'admin' ? 'var(--bg-surface)' : 'transparent',
              boxShadow: mode === 'admin' ? '0 1px 3px rgba(0,0,0,0.4)' : 'none',
              color: mode === 'admin' ? 'var(--text-primary)' : 'var(--text-secondary)',
              fontWeight: mode === 'admin' ? '600' : '500',
              fontSize: '13px',
              cursor: 'pointer',
              transition: 'all 0.15s ease',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              gap: '6px',
            }}
          >
            <Key size={15} /> Administrator
          </button>
        </div>

        {error && (
          <div
            style={{
              backgroundColor: 'var(--accent-danger-subtle)',
              border: '1px solid var(--accent-danger-border)',
              color: 'var(--accent-danger)',
              padding: '12px 14px',
              borderRadius: 'var(--radius-sm)',
              marginBottom: '20px',
              fontSize: '13px',
              display: 'flex',
              alignItems: 'center',
              gap: '8px',
            }}
          >
            <AlertCircle size={16} style={{ flexShrink: 0 }} />
            <span>{error}</span>
          </div>
        )}

        <form onSubmit={handleLogin} style={{ display: 'flex', flexDirection: 'column', gap: '18px' }}>
          {mode === 'employee' ? (
            <>
              <div>
                <label style={{ display: 'block', marginBottom: '8px', fontSize: '13px', fontWeight: '500', color: 'var(--text-secondary)' }}>
                  Employee Identifier
                </label>
                <select
                  className="input-field"
                  value={selectedEmp}
                  onChange={(e) => setSelectedEmp(e.target.value)}
                  required
                >
                  <option value="" disabled>Select your employee ID...</option>
                  {employees.map(emp => (
                    <option key={emp.username} value={emp.username}>
                      {emp.username} ({emp.full_name})
                    </option>
                  ))}
                </select>
              </div>

              <div>
                <label style={{ display: 'block', marginBottom: '8px', fontSize: '13px', fontWeight: '500', color: 'var(--text-secondary)' }}>
                  Verified Identity
                </label>
                <div
                  style={{
                    display: 'flex',
                    alignItems: 'center',
                    gap: '10px',
                    backgroundColor: 'var(--bg-elevated)',
                    padding: '10px 14px',
                    borderRadius: 'var(--radius-sm)',
                    border: '1px solid var(--border-subtle)',
                    fontSize: '13px',
                    color: selectedFullName ? 'var(--text-primary)' : 'var(--text-tertiary)',
                  }}
                >
                  <User size={16} color={selectedFullName ? 'var(--accent-primary)' : 'var(--text-tertiary)'} />
                  <span style={{ fontWeight: '500' }}>{selectedFullName || 'Awaiting ID selection...'}</span>
                </div>
              </div>
            </>
          ) : (
            <div>
              <label style={{ display: 'block', marginBottom: '8px', fontSize: '13px', fontWeight: '500', color: 'var(--text-secondary)' }}>
                Administrator Username
              </label>
              <input
                type="text"
                className="input-field"
                value={adminUser}
                onChange={(e) => setAdminUser(e.target.value)}
                placeholder="e.g. admin"
                required
              />
            </div>
          )}

          <div>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
              <label style={{ fontSize: '13px', fontWeight: '500', color: 'var(--text-secondary)' }}>
                Password
              </label>
              <button
                type="button"
                onClick={() => {
                  setRecoveryUser(mode === 'employee' ? selectedEmp : adminUser);
                  setRecoveryOpen(true);
                  setRecoveryMsg(null);
                  setRecoveryStep('request');
                }}
                style={{
                  background: 'none',
                  border: 'none',
                  color: 'var(--accent-primary)',
                  fontSize: '12px',
                  cursor: 'pointer',
                  fontWeight: '500',
                  padding: 0,
                }}
              >
                Forgot Password?
              </button>
            </div>
            <input
              type="password"
              className="input-field"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="Enter secure password"
              required
            />
          </div>

          <Button
            type="submit"
            variant="primary"
            loading={loading}
            style={{ width: '100%', marginTop: '6px' }}
            iconRight={<ArrowRight size={16} />}
          >
            {mode === 'employee' ? 'Enter Employee Workspace' : 'Access Admin Console'}
          </Button>
        </form>
      </div>

      {/* Password Recovery Modal */}
      <Modal
        isOpen={recoveryOpen}
        onClose={() => setRecoveryOpen(false)}
        title="Enterprise Password Recovery"
        subtitle="Zero-Trust account recovery with time-limited cryptographic token verification."
      >
        {recoveryMsg && (
          <div
            style={{
              padding: '12px 14px',
              borderRadius: 'var(--radius-sm)',
              marginBottom: '18px',
              backgroundColor: recoveryMsg.type === 'success' ? 'var(--accent-trust-subtle)' : 'var(--accent-danger-subtle)',
              border: `1px solid ${recoveryMsg.type === 'success' ? 'var(--accent-trust-border)' : 'var(--accent-danger-border)'}`,
              color: recoveryMsg.type === 'success' ? 'var(--accent-trust)' : 'var(--accent-danger)',
              fontSize: '13px',
              display: 'flex',
              alignItems: 'center',
              gap: '8px',
            }}
          >
            {recoveryMsg.type === 'success' ? <CheckCircle2 size={16} /> : <AlertCircle size={16} />}
            <span>{recoveryMsg.text}</span>
          </div>
        )}

        {recoveryStep === 'request' ? (
          <form onSubmit={handleRequestRecovery} style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
            <div>
              <label style={{ display: 'block', marginBottom: '8px', fontSize: '13px', color: 'var(--text-secondary)' }}>
                Target Username or Employee ID
              </label>
              <input
                type="text"
                className="input-field"
                value={recoveryUser}
                onChange={(e) => setRecoveryUser(e.target.value)}
                placeholder="e.g. admin or emp_01"
                required
              />
            </div>
            <Button type="submit" variant="primary" loading={recoveryLoading}>
              Generate Recovery Token
            </Button>
          </form>
        ) : (
          <form onSubmit={handleResetPassword} style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
            <div>
              <label style={{ display: 'block', marginBottom: '6px', fontSize: '12px', color: 'var(--text-secondary)' }}>
                Recovery Token
              </label>
              <input
                type="text"
                className="input-field mono-font"
                value={recoveryToken}
                onChange={(e) => setRecoveryToken(e.target.value)}
                placeholder="Enter recovery token"
                required
              />
            </div>

            <div>
              <label style={{ display: 'block', marginBottom: '6px', fontSize: '12px', color: 'var(--text-secondary)' }}>
                New Secure Password
              </label>
              <input
                type="password"
                className="input-field"
                value={newPassword}
                onChange={(e) => setNewPassword(e.target.value)}
                placeholder="Minimum 6 characters"
                minLength={6}
                required
              />
            </div>

            <Button type="submit" variant="primary" loading={recoveryLoading}>
              Update Password & Complete Recovery
            </Button>
          </form>
        )}
      </Modal>
    </div>
  );
}
