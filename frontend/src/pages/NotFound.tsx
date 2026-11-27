import React from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { ShieldAlert, ArrowLeft, Home, LayoutDashboard, Key } from 'lucide-react';
import Button from '../components/common/Button';

export default function NotFound() {
  const navigate = useNavigate();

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
          maxWidth: '520px',
          width: '100%',
          textAlign: 'center',
          padding: '40px 32px',
        }}
      >
        <div
          style={{
            width: '64px',
            height: '64px',
            borderRadius: '16px',
            backgroundColor: 'var(--accent-primary-subtle)',
            border: '1px solid var(--accent-primary-border)',
            display: 'inline-flex',
            alignItems: 'center',
            justifyContent: 'center',
            marginBottom: '20px',
            boxShadow: 'var(--shadow-glow)',
          }}
        >
          <ShieldAlert size={32} color="var(--accent-primary)" />
        </div>

        <div
          className="display-font mono-font"
          style={{
            fontSize: '64px',
            fontWeight: '800',
            color: 'var(--accent-primary)',
            lineHeight: 1,
            marginBottom: '8px',
            letterSpacing: '-0.04em',
          }}
        >
          404
        </div>

        <h1
          className="display-font"
          style={{
            fontSize: '22px',
            fontWeight: '700',
            color: 'var(--text-primary)',
            marginBottom: '10px',
          }}
        >
          Perimeter Route Not Found
        </h1>

        <p
          style={{
            fontSize: '14px',
            color: 'var(--text-secondary)',
            lineHeight: '1.5',
            marginBottom: '28px',
          }}
        >
          The requested endpoint or dashboard view is not recognized by the TrustLoop Zero-Trust Gateway. It may have been moved, quarantined, or you may lack necessary access clearance.
        </p>

        <div style={{ display: 'flex', gap: '12px', justifyContent: 'center', flexWrap: 'wrap' }}>
          <Button
            variant="outline"
            iconLeft={<ArrowLeft size={16} />}
            onClick={() => navigate(-1)}
          >
            Go Back
          </Button>

          <Button
            variant="primary"
            iconLeft={<LayoutDashboard size={16} />}
            onClick={() => navigate('/admin/overview')}
          >
            Admin Overview
          </Button>
        </div>

        <div
          style={{
            marginTop: '28px',
            paddingTop: '20px',
            borderTop: '1px solid var(--border-subtle)',
            fontSize: '12px',
            color: 'var(--text-tertiary)',
            display: 'flex',
            justifyContent: 'center',
            gap: '16px',
          }}
        >
          <Link to="/login" style={{ color: 'var(--accent-primary)', textDecoration: 'none' }}>
            Switch Account
          </Link>
          <span>•</span>
          <Link to="/dashboard/workspace" style={{ color: 'var(--accent-primary)', textDecoration: 'none' }}>
            Employee Workspace
          </Link>
          <span>•</span>
          <Link to="/admin/why" style={{ color: 'var(--accent-primary)', textDecoration: 'none' }}>
            Architecture Guide
          </Link>
        </div>
      </div>
    </div>
  );
}
