import React, { useState, useEffect } from 'react';
import { Outlet, NavLink, useNavigate, useLocation } from 'react-router-dom';
import { 
  ShieldCheck, Users, Activity, Map, Settings, LayoutDashboard, 
  LogOut, FileText, Bell, BrainCircuit, Zap, HelpCircle, 
  Maximize, Minimize, Wifi, WifiOff, ChevronRight, UserCheck
} from 'lucide-react';
import Notifications from '../components/Notifications';
import { useAuth } from '../contexts/AuthContext';
import { API_BASE_URL } from '../config';
import StatusBadge from '../components/common/StatusBadge';

export default function AdminLayout() {
  const navigate = useNavigate();
  const location = useLocation();
  const auth = useAuth();
  const fullName = auth.user?.full_name || localStorage.getItem('trustloop_full_name') || 'Administrator';
  
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [isOfflineMode, setIsOfflineMode] = useState(false);

  useEffect(() => {
    // Check system status for offline/air-gapped indicator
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
    { name: 'Overview', path: '/admin/overview', icon: <LayoutDashboard size={18} /> },
    { name: 'Employees', path: '/admin/employees', icon: <Users size={18} /> },
    { name: 'Network Map', path: '/admin/network', icon: <Map size={18} /> },
    { name: 'Attack Simulation', path: '/admin/simulations', icon: <Zap size={18} /> },
    { name: 'Model Performance', path: '/admin/evaluation', icon: <BrainCircuit size={18} /> },
    { name: 'Audit Log', path: '/admin/audit', icon: <FileText size={18} /> },
    { name: 'Policy Settings', path: '/admin/policy', icon: <Settings size={18} /> },
    { name: 'Why TrustLoop', path: '/admin/why', icon: <HelpCircle size={18} /> },
  ];

  // Derive simple breadcrumb
  const currentNav = navItems.find(item => location.pathname.startsWith(item.path));
  const currentTitle = currentNav?.name || (location.pathname.includes('/sessions/') ? 'Session Detail' : 'Console');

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
                Continuous Defense
              </div>
            </div>
          </div>
        </div>

        {/* Navigation Items */}
        <nav style={{ flex: 1, padding: '16px 12px', display: 'flex', flexDirection: 'column', gap: '4px', overflowY: 'auto' }}>
          <div style={{ fontSize: '11px', color: 'var(--text-tertiary)', fontWeight: '600', textTransform: 'uppercase', letterSpacing: '0.06em', padding: '0 8px 8px' }}>
            Security Administration
          </div>
          {navItems.map((item) => {
            const isActive = location.pathname.startsWith(item.path);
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
                  position: 'relative',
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

        {/* User Card & Logout */}
        <div style={{ padding: '16px 20px', borderTop: '1px solid var(--border-subtle)', backgroundColor: 'rgba(0, 0, 0, 0.15)' }}>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '12px' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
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
                <div style={{ fontSize: '11px', color: 'var(--text-secondary)' }}>Security Admin</div>
              </div>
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
            <LogOut size={14} /> End Admin Session
          </button>
        </div>

        {/* System ID / Compliance Badge */}
        <div
          style={{
            padding: '10px 16px',
            fontSize: '11px',
            color: 'var(--text-tertiary)',
            borderTop: '1px solid var(--border-subtle)',
            backgroundColor: 'var(--bg-base)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
          }}
        >
          <span>Policy: ISO-27001</span>
          <span className="mono-font" style={{ color: 'var(--accent-primary)', fontSize: '10px' }}>v2.0.0-PRO</span>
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
            <span style={{ color: 'var(--text-tertiary)' }}>Admin Console</span>
            <ChevronRight size={14} color="var(--text-tertiary)" />
            <span style={{ color: 'var(--text-primary)', fontWeight: '600' }}>{currentTitle}</span>
          </div>

          {/* Right Controls */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '14px' }}>
            {/* Offline Mode / Air-Gapped Indicator */}
            {isOfflineMode ? (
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
            ) : (
              <div
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: '6px',
                  padding: '4px 10px',
                  borderRadius: 'var(--radius-full)',
                  backgroundColor: 'var(--accent-trust-subtle)',
                  border: '1px solid var(--accent-trust-border)',
                  color: 'var(--accent-trust)',
                  fontSize: '11px',
                  fontWeight: '600',
                }}
              >
                <Wifi size={13} color="var(--accent-trust)" />
                <span>Live Gateway</span>
              </div>
            )}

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

            {/* Notifications Bell */}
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
