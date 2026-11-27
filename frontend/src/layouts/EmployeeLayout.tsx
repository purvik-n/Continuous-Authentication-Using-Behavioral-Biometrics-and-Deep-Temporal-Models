import React, { useState, useEffect } from 'react';
import { Outlet, NavLink, useNavigate, useLocation } from 'react-router-dom';
import { 
  ShieldCheck, Monitor, Wifi, Bell, Settings, LayoutDashboard, 
  LogOut, Briefcase, Radio, AlertCircle, Maximize, Minimize, 
  ChevronRight, UserCheck, WifiOff
} from 'lucide-react';
import Notifications from '../components/Notifications';
import { EmployeeProvider, useEmployeeContext } from '../contexts/EmployeeContext';
import { useAuth } from '../contexts/AuthContext';
import { API_BASE_URL } from '../config';

function EmployeeSidebar() {
  const navigate = useNavigate();
  const location = useLocation();
  const auth = useAuth();
  const fullName = auth.user?.full_name || localStorage.getItem('trustloop_full_name') || 'Employee';
  
  const { trustScore, wsStatus } = useEmployeeContext();
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [isOfflineMode, setIsOfflineMode] = useState(false);

  useEffect(() => {
    fetch(`${API_BASE_URL}/api/system/status`)
      .then(res => res.json())
      .then(data => {
        if (data.offline_mode) setIsOfflineMode(true);
      })
      .catch(() => setIsOfflineMode(true));

    const onFullscreenChange = () => {
      setIsFullscreen(Boolean(document.fullscreenElement));
    };
    document.addEventListener('fullscreenchange', onFullscreenChange);
    return () => document.removeEventListener('fullscreenchange', onFullscreenChange);
  }, []);

  const toggleFullscreen = () => {
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen().catch(() => {});
    } else {
      document.exitFullscreen().catch(() => {});
    }
  };

  const handleLogout = () => {
    auth.logout();
    navigate('/login');
  };

  const navItems = [
    { name: 'Workspace', path: '/dashboard/workspace', icon: <Briefcase size={18} /> },
    { name: 'Overview', path: '/dashboard/overview', icon: <LayoutDashboard size={18} /> },
    { name: 'My Devices', path: '/dashboard/devices', icon: <Monitor size={18} /> },
    { name: 'Network', path: '/dashboard/network', icon: <Wifi size={18} /> },
    { name: 'Alerts', path: '/dashboard/alerts', icon: <Bell size={18} /> },
    { name: 'Settings', path: '/dashboard/settings', icon: <Settings size={18} /> },
  ];

  const currentNav = navItems.find(item => location.pathname === item.path);
  const currentTitle = currentNav?.name || 'Workspace';

  const getScoreColor = (score: number) => {
    if (score >= 80) return 'var(--accent-trust)';
    if (score >= 60) return 'var(--accent-warn)';
    return 'var(--accent-danger)';
  };

  return (
    <div style={{ display: 'flex', minHeight: '100vh', backgroundColor: 'var(--bg-base)' }}>
      {/* Sidebar */}
      <aside
        style={{
          width: '260px',
          backgroundColor: 'var(--bg-surface)',
          borderRight: '1px solid var(--border-subtle)',
          display: 'flex',
          flexDirection: 'column',
          flexShrink: 0,
        }}
      >
        {/* Brand Header */}
        <div style={{ padding: '24px 20px', borderBottom: '1px solid var(--border-subtle)' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
            <div
              style={{
                width: '38px',
                height: '38px',
                borderRadius: '10px',
                backgroundColor: 'var(--accent-primary-subtle)',
                border: '1px solid var(--accent-primary-border)',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                boxShadow: 'var(--shadow-glow)',
              }}
            >
              <ShieldCheck color="var(--accent-primary)" size={22} />
            </div>
            <div>
              <div className="display-font" style={{ fontSize: '18px', fontWeight: '700', color: 'var(--text-primary)', letterSpacing: '-0.02em' }}>
                TrustLoop
              </div>
              <div style={{ fontSize: '11px', color: 'var(--text-tertiary)', textTransform: 'uppercase', letterSpacing: '0.05em', fontWeight: '600' }}>
                Secure Workstation
              </div>
            </div>
          </div>
        </div>

        {/* Navigation Items */}
        <nav style={{ flex: 1, padding: '16px 12px', display: 'flex', flexDirection: 'column', gap: '4px', overflowY: 'auto' }}>
          <div style={{ fontSize: '11px', color: 'var(--text-tertiary)', fontWeight: '600', textTransform: 'uppercase', letterSpacing: '0.06em', padding: '0 8px 8px' }}>
            Employee Portal
          </div>
          {navItems.map((item) => {
            const isActive = location.pathname === item.path;
            return (
              <NavLink
                key={item.name}
                to={item.path}
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: '12px',
                  padding: '10px 12px',
                  borderRadius: 'var(--radius-sm)',
                  textDecoration: 'none',
                  backgroundColor: isActive ? 'var(--accent-primary-subtle)' : 'transparent',
                  color: isActive ? 'var(--accent-primary)' : 'var(--text-secondary)',
                  border: isActive ? '1px solid var(--accent-primary-border)' : '1px solid transparent',
                  fontWeight: isActive ? '600' : '500',
                  fontSize: '13px',
                  transition: 'all 0.15s ease',
                }}
                onMouseEnter={(e) => {
                  if (!isActive) {
                    e.currentTarget.style.backgroundColor = 'var(--bg-elevated)';
                    e.currentTarget.style.color = 'var(--text-primary)';
                  }
                }}
                onMouseLeave={(e) => {
                  if (!isActive) {
                    e.currentTarget.style.backgroundColor = 'transparent';
                    e.currentTarget.style.color = 'var(--text-secondary)';
                  }
                }}
              >
                <span style={{ color: isActive ? 'var(--accent-primary)' : 'inherit', display: 'flex' }}>
                  {item.icon}
                </span>
                <span>{item.name}</span>
                {isActive && (
                  <span
                    style={{
                      marginLeft: 'auto',
                      width: '6px',
                      height: '6px',
                      borderRadius: '50%',
                      backgroundColor: 'var(--accent-primary)',
                      boxShadow: '0 0 8px var(--accent-primary)',
                    }}
                  />
                )}
              </NavLink>
            );
          })}
        </nav>

        {/* Persistent Live Trust Score Gauge */}
        <div
          style={{
            padding: '16px',
            margin: '0 12px 14px',
            backgroundColor: 'var(--bg-elevated)',
            borderRadius: 'var(--radius-md)',
            border: '1px solid var(--border-subtle)',
          }}
        >
          <div style={{ fontSize: '12px', color: 'var(--text-secondary)', marginBottom: '8px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span style={{ fontWeight: '500' }}>Live Trust Score</span>
            <span
              className="mono-font"
              style={{
                color: getScoreColor(trustScore),
                fontWeight: '700',
                fontSize: '13px',
              }}
            >
              {trustScore} / 100
            </span>
          </div>
          <div
            style={{
              height: '6px',
              backgroundColor: 'rgba(0,0,0,0.4)',
              borderRadius: '3px',
              overflow: 'hidden',
              border: '1px solid var(--border-subtle)',
            }}
          >
            <div
              style={{
                height: '100%',
                width: `${Math.max(4, trustScore)}%`,
                backgroundColor: getScoreColor(trustScore),
                boxShadow: `0 0 8px ${getScoreColor(trustScore)}`,
                transition: 'width 0.4s ease-out, background-color 0.3s ease',
              }}
            />
          </div>
          <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: '6px', fontSize: '10px', color: 'var(--text-tertiary)' }}>
            <span>Passive Bio-Lock</span>
            <span style={{ color: getScoreColor(trustScore), fontWeight: '600' }}>
              {trustScore >= 75 ? 'MONITOR' : (trustScore >= 50 ? 'STEP-UP' : 'LOCK')}
            </span>
          </div>
        </div>

        {/* Employee Identity & Logout */}
        <div style={{ padding: '16px 20px', borderTop: '1px solid var(--border-subtle)', backgroundColor: 'rgba(0, 0, 0, 0.15)' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '12px' }}>
            <div
              style={{
                width: '32px',
                height: '32px',
                borderRadius: '8px',
                backgroundColor: 'var(--bg-elevated)',
                border: '1px solid var(--border-subtle)',
                color: 'var(--accent-primary)',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
              }}
            >
              <UserCheck size={16} />
            </div>
            <div style={{ overflow: 'hidden' }}>
              <div style={{ fontWeight: '600', fontSize: '13px', color: 'var(--text-primary)', whiteSpace: 'nowrap', textOverflow: 'ellipsis', overflow: 'hidden' }}>
                {fullName}
              </div>
              <div style={{ fontSize: '11px', color: 'var(--text-secondary)' }}>Enrolled Employee</div>
            </div>
          </div>

          <button
            onClick={handleLogout}
            style={{
              width: '100%',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              gap: '8px',
              background: 'var(--bg-elevated)',
              border: '1px solid var(--border-subtle)',
              color: 'var(--text-secondary)',
              cursor: 'pointer',
              fontWeight: '500',
              fontSize: '12px',
              padding: '8px',
              borderRadius: '6px',
              transition: 'all 0.15s ease',
            }}
            onMouseEnter={(e) => {
              e.currentTarget.style.color = 'var(--accent-danger)';
              e.currentTarget.style.borderColor = 'var(--accent-danger-border)';
            }}
            onMouseLeave={(e) => {
              e.currentTarget.style.color = 'var(--text-secondary)';
              e.currentTarget.style.borderColor = 'var(--border-subtle)';
            }}
          >
            <LogOut size={14} /> End Work Session
          </button>
        </div>

        {/* Continuous Privacy Disclaimer */}
        <div
          style={{
            padding: '10px 16px',
            fontSize: '11px',
            color: 'var(--text-tertiary)',
            borderTop: '1px solid var(--border-subtle)',
            backgroundColor: 'var(--bg-base)',
            lineHeight: '1.4',
          }}
        >
          Protected by Continuous Behavioral Biometrics. Zero keystroke text is logged or stored.
        </div>
      </aside>

      {/* Main Content Area */}
      <main style={{ flex: 1, display: 'flex', flexDirection: 'column', minWidth: 0, overflowX: 'hidden' }}>
        {/* Topbar */}
        <header
          style={{
            height: '60px',
            backgroundColor: 'var(--bg-surface)',
            borderBottom: '1px solid var(--border-subtle)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            padding: '0 24px',
            position: 'sticky',
            top: 0,
            zIndex: 100,
          }}
        >
          {/* Breadcrumb Path */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px', fontSize: '13px' }}>
            <span style={{ color: 'var(--text-tertiary)' }}>Employee Workspace</span>
            <ChevronRight size={14} color="var(--text-tertiary)" />
            <span style={{ color: 'var(--text-primary)', fontWeight: '600' }}>{currentTitle}</span>
          </div>

          {/* Right Controls */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '14px' }}>
            {/* Offline Mode / Air-Gapped Indicator */}
            {isOfflineMode && (
              <div
                title="Air-gapped / Local telemetry fallback active"
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: '6px',
                  padding: '4px 10px',
                  borderRadius: 'var(--radius-full)',
                  backgroundColor: 'rgba(255, 255, 255, 0.08)',
                  border: '1px solid rgba(255, 255, 255, 0.16)',
                  color: '#cbd5e1',
                  fontSize: '11px',
                  fontWeight: '600',
                }}
              >
                <WifiOff size={13} color="#94a3b8" />
                <span>Air-Gapped Telemetry</span>
              </div>
            )}

            {/* WS Status Pill */}
            <WsStatusPill status={wsStatus} />

            {/* Presenter Full-Screen Toggle */}
            <button
              onClick={toggleFullscreen}
              title={isFullscreen ? 'Exit Full Screen (Esc)' : 'Presenter Full Screen Mode'}
              style={{
                display: 'flex',
                alignItems: 'center',
                gap: '6px',
                padding: '6px 10px',
                backgroundColor: 'var(--bg-elevated)',
                border: '1px solid var(--border-subtle)',
                color: 'var(--text-secondary)',
                borderRadius: '6px',
                cursor: 'pointer',
                fontSize: '12px',
                fontWeight: '500',
                transition: 'all 0.15s ease',
              }}
              onMouseEnter={(e) => {
                e.currentTarget.style.color = 'var(--text-primary)';
                e.currentTarget.style.borderColor = 'rgba(255, 255, 255, 0.2)';
              }}
              onMouseLeave={(e) => {
                e.currentTarget.style.color = 'var(--text-secondary)';
                e.currentTarget.style.borderColor = 'var(--border-subtle)';
              }}
            >
              {isFullscreen ? <Minimize size={14} /> : <Maximize size={14} />}
              <span style={{ display: 'none', md: 'inline' } as any}>
                {isFullscreen ? 'Exit Fullscreen' : 'Presenter Mode'}
              </span>
            </button>

            {/* Notifications */}
            <Notifications />
          </div>
        </header>

        {/* Dynamic Route Content */}
        <div style={{ flex: 1, padding: '24px', overflowY: 'auto' }}>
          <Outlet />
        </div>
      </main>
    </div>
  );
}

function WsStatusPill({ status }: { status: string }) {
  const cfg: Record<string, { color: string; bg: string; border: string; label: string; Icon: React.FC<any> }> = {
    connected: {
      color: 'var(--accent-trust)',
      bg: 'var(--accent-trust-subtle)',
      border: 'var(--accent-trust-border)',
      label: 'Telemetry Active',
      Icon: Radio,
    },
    connecting: {
      color: 'var(--accent-warn)',
      bg: 'var(--accent-warn-subtle)',
      border: 'var(--accent-warn-border)',
      label: 'Connecting…',
      Icon: Radio,
    },
    reconnecting: {
      color: 'var(--accent-warn)',
      bg: 'var(--accent-warn-subtle)',
      border: 'var(--accent-warn-border)',
      label: 'Reconnecting…',
      Icon: AlertCircle,
    },
    disconnected: {
      color: 'var(--accent-danger)',
      bg: 'var(--accent-danger-subtle)',
      border: 'var(--accent-danger-border)',
      label: 'Feed Offline',
      Icon: AlertCircle,
    },
    failed: {
      color: 'var(--accent-danger)',
      bg: 'var(--accent-danger-subtle)',
      border: 'var(--accent-danger-border)',
      label: 'Feed Lost',
      Icon: AlertCircle,
    },
  };
  const { color, bg, border, label, Icon } = cfg[status] ?? cfg.connecting;
  return (
    <div
      style={{
        display: 'flex',
        alignItems: 'center',
        gap: '6px',
        padding: '4px 10px',
        borderRadius: 'var(--radius-full)',
        backgroundColor: bg,
        border: `1px solid ${border}`,
        fontSize: '11px',
        fontWeight: '600',
        color,
      }}
    >
      <Icon size={12} className={status === 'connected' ? 'animate-pulse-dot' : ''} />
      <span>{label}</span>
    </div>
  );
}

export default function EmployeeLayout() {
  return (
    <EmployeeProvider>
      <EmployeeSidebar />
    </EmployeeProvider>
  );
}
