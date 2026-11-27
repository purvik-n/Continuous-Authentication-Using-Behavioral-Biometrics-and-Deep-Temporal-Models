import React, { useEffect, useState, useCallback } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { 
  ShieldCheck, ArrowLeft, RefreshCw, Lock, Unlock, Zap, XCircle, 
  Wifi, MapPin, Globe, Server, Activity, AlertTriangle, CheckCircle2,
  Clock, Monitor, Terminal, Laptop
} from 'lucide-react';
import { 
  AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip as RechartsTooltip, 
  ResponsiveContainer, ReferenceLine, Legend 
} from 'recharts';
import { API_BASE_URL } from '../../config';
import { 
  Card, KPICard, StatusBadge, Button, SkeletonLoader, 
  ErrorState, PageHeader, Modal 
} from '../../components/common';

interface ExplainabilitySignal {
  name: string;
  score: number;
  status: 'OPTIMAL' | 'WARNING' | 'CRITICAL';
  description: string;
}

interface TimelinePoint {
  time: string;
  score: number;
  state: string;
}

interface SessionEvent {
  id: number;
  event_type: string;
  severity: string;
  risk_score: number;
  timestamp: string;
  details: string;
}

interface SessionData {
  session_id: number;
  user_id: number;
  username: string;
  full_name: string;
  department: string;
  role: string;
  status: string;
  state: 'MONITOR' | 'STEP-UP' | 'LOCK';
  trust_score: number;
  network_risk_score: number;
  initial_trust_score: number;
  ip_address: string;
  network_isp: string;
  network_recognized: boolean;
  asn: string;
  city: string;
  country: string;
  lat: number;
  lon: number;
  is_vpn: boolean;
  is_tor: boolean;
  is_proxy: boolean;
  is_datacenter: boolean;
  user_agent: string;
  avg_latency_ms: number;
  jitter_ms: number;
  reconnect_count: number;
  started_at: string | null;
  last_active_at: string | null;
  explainability: ExplainabilitySignal[];
  timeline: TimelinePoint[];
  events: SessionEvent[];
}

export default function SessionDetail() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();

  const [session, setSession] = useState<SessionData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [actionLoading, setActionLoading] = useState(false);
  const [actionMsg, setActionMsg] = useState<{ type: 'success' | 'error'; text: string } | null>(null);

  const token = () => localStorage.getItem('trustloop_token') || '';

  const fetchSession = useCallback(async () => {
    if (!id) return;
    setLoading(true);
    setError(null);
    try {
      const res = await fetch(`${API_BASE_URL}/api/admin/sessions/${id}`, {
        headers: {
          'Authorization': `Bearer ${token()}`,
          'Content-Type': 'application/json',
        },
      });
      if (!res.ok) {
        if (res.status === 404) throw new Error(`Session #${id} was not found in the database.`);
        throw new Error(`Failed to load session details (HTTP ${res.status}).`);
      }
      const data: SessionData = await res.json();
      setSession(data);
    } catch (err: any) {
      setError(err.message || 'An error occurred while fetching session telemetry.');
    } finally {
      setLoading(false);
    }
  }, [id]);

  useEffect(() => {
    fetchSession();
  }, [fetchSession]);

  const handleUnlock = async () => {
    if (!id) return;
    setActionLoading(true);
    try {
      const res = await fetch(`${API_BASE_URL}/api/admin/sessions/${id}/unlock`, {
        method: 'POST',
        headers: { 'Authorization': `Bearer ${token()}` },
      });
      if (!res.ok) throw new Error('Failed to unlock session');
      setActionMsg({ type: 'success', text: 'Quarantine released. Session returned to MONITOR.' });
      fetchSession();
    } catch (err: any) {
      setActionMsg({ type: 'error', text: err.message });
    } finally {
      setActionLoading(false);
      setTimeout(() => setActionMsg(null), 4000);
    }
  };

  const handleTerminate = async () => {
    if (!id) return;
    if (!window.confirm(`Are you sure you want to forcibly terminate Session #${id}?`)) return;
    setActionLoading(true);
    try {
      const res = await fetch(`${API_BASE_URL}/api/admin/sessions/${id}/terminate`, {
        method: 'POST',
        headers: { 'Authorization': `Bearer ${token()}` },
      });
      if (!res.ok) throw new Error('Failed to terminate session');
      setActionMsg({ type: 'success', text: 'Session forcibly terminated and tokens invalidated.' });
      fetchSession();
    } catch (err: any) {
      setActionMsg({ type: 'error', text: err.message });
    } finally {
      setActionLoading(false);
      setTimeout(() => setActionMsg(null), 4000);
    }
  };

  const handleSimulateImpostor = async () => {
    if (!id) return;
    setActionLoading(true);
    try {
      const res = await fetch(`${API_BASE_URL}/api/admin/simulate/${id}?active=true`, {
        method: 'POST',
        headers: { 'Authorization': `Bearer ${token()}` },
      });
      if (!res.ok) throw new Error('Simulation trigger failed');
      setActionMsg({ type: 'success', text: 'Impostor keystroke/mouse drift injected into session.' });
      fetchSession();
    } catch (err: any) {
      setActionMsg({ type: 'error', text: err.message });
    } finally {
      setActionLoading(false);
      setTimeout(() => setActionMsg(null), 4000);
    }
  };

  if (loading) {
    return (
      <div style={{ maxWidth: '1280px', margin: '0 auto' }}>
        <SkeletonLoader height="36px" width="300px" style={{ marginBottom: '24px' }} />
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '16px', marginBottom: '24px' }}>
          <SkeletonLoader variant="card" count={4} />
        </div>
        <SkeletonLoader height="360px" style={{ marginBottom: '24px' }} />
      </div>
    );
  }

  if (error || !session) {
    return (
      <div style={{ maxWidth: '800px', margin: '40px auto' }}>
        <ErrorState
          title="Session Detail Error"
          message={error || 'Session could not be loaded.'}
          onRetry={fetchSession}
          retryLabel="Reload Session"
        />
        <div style={{ marginTop: '20px', textAlign: 'center' }}>
          <Button variant="outline" onClick={() => navigate('/admin/overview')}>
            Back to Overview
          </Button>
        </div>
      </div>
    );
  }

  const trustScore = session.trust_score != null ? Math.round(session.trust_score) : 100;
  const stateColor = session.state === 'MONITOR' ? 'var(--accent-trust)' : (session.state === 'STEP-UP' ? 'var(--accent-warn)' : 'var(--accent-danger)');

  return (
    <div style={{ maxWidth: '1360px', margin: '0 auto' }}>
      {/* Page Header */}
      <PageHeader
        title={`Session #${session.session_id}: ${session.full_name}`}
        subtitle={`${session.department} • Username: ${session.username} • Account Role: ${session.role}`}
        breadcrumbs={[
          { label: 'Admin Console', to: '/admin/overview' },
          { label: 'Active Sessions', to: '/admin/overview' },
          { label: `Session #${session.session_id}` },
        ]}
        backUrl="/admin/overview"
        statusBadge={<StatusBadge status={session.state} />}
        actions={
          <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
            <Button
              variant="outline"
              size="sm"
              iconLeft={<RefreshCw size={14} />}
              onClick={fetchSession}
            >
              Refresh
            </Button>
            <Button
              variant="outline"
              size="sm"
              iconLeft={<Zap size={14} color="var(--accent-warn)" />}
              onClick={handleSimulateImpostor}
              disabled={actionLoading}
            >
              Simulate Impostor
            </Button>
            {session.state === 'LOCK' && (
              <Button
                variant="primary"
                size="sm"
                iconLeft={<Unlock size={14} />}
                onClick={handleUnlock}
                disabled={actionLoading}
              >
                Release Quarantine
              </Button>
            )}
            {session.status !== 'ended' && (
              <Button
                variant="danger"
                size="sm"
                iconLeft={<XCircle size={14} />}
                onClick={handleTerminate}
                disabled={actionLoading}
              >
                Terminate
              </Button>
            )}
          </div>
        }
      />

      {/* Action Notification Alert */}
      {actionMsg && (
        <div
          style={{
            padding: '12px 16px',
            borderRadius: 'var(--radius-sm)',
            marginBottom: '20px',
            backgroundColor: actionMsg.type === 'success' ? 'var(--accent-trust-subtle)' : 'var(--accent-danger-subtle)',
            border: `1px solid ${actionMsg.type === 'success' ? 'var(--accent-trust-border)' : 'var(--accent-danger-border)'}`,
            color: actionMsg.type === 'success' ? 'var(--accent-trust)' : 'var(--accent-danger)',
            fontSize: '13px',
            fontWeight: '600',
            display: 'flex',
            alignItems: 'center',
            gap: '8px',
          }}
        >
          {actionMsg.type === 'success' ? <CheckCircle2 size={16} /> : <AlertTriangle size={16} />}
          {actionMsg.text}
        </div>
      )}

      {/* Top Metric KPI Cards */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', gap: '16px', marginBottom: '24px' }}>
        <KPICard
          label="Continuous Trust Score"
          value={`${trustScore}%`}
          subtext={`Graduated State: ${session.state}`}
          accentColor={stateColor}
          trend={session.state === 'MONITOR' ? 'Verified Authentic' : (session.state === 'STEP-UP' ? 'Elevation Caution' : 'Quarantine Engaged')}
          trendDirection={session.state === 'MONITOR' ? 'up' : 'down'}
          trendIsGood={session.state === 'MONITOR'}
          icon={<ShieldCheck size={20} />}
        />

        <KPICard
          label="Network Threat Score"
          value={`${session.network_risk_score.toFixed(1)}/100`}
          subtext={session.is_tor ? 'TOR RELAY DETECTED' : (session.is_vpn ? 'VPN / Datacenter Proxy' : 'Perimeter Safe')}
          accentColor={session.network_risk_score > 40 ? 'var(--accent-danger)' : 'var(--accent-trust)'}
          trend={session.network_risk_score === 0 ? 'Optimal Integrity' : 'Elevated Risk'}
          trendDirection={session.network_risk_score > 40 ? 'down' : 'up'}
          trendIsGood={session.network_risk_score <= 40}
          icon={<Wifi size={20} />}
        />

        <KPICard
          label="RTT Latency & Jitter"
          value={`${session.avg_latency_ms.toFixed(1)} ms`}
          subtext={`Jitter: ±${session.jitter_ms.toFixed(1)}ms (${session.reconnect_count} drops)`}
          accentColor="var(--accent-primary)"
          trend="WSS TLS 1.3 Transport"
          trendDirection="neutral"
          icon={<Activity size={20} />}
        />

        <KPICard
          label="Origin Geo & Carrier"
          value={`${session.city}, ${session.country}`}
          subtext={session.network_isp}
          accentColor="var(--accent-primary)"
          trend={session.network_recognized ? 'Allowlisted Perimeter' : 'External Remote'}
          trendDirection={session.network_recognized ? 'up' : 'neutral'}
          icon={<MapPin size={20} />}
        />
      </div>

      {/* Main Grid: Chart & Network Panel */}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 380px', gap: '24px', marginBottom: '24px' }}>
        {/* Left: Continuous Trust Timeline Chart */}
        <Card
          title="Continuous Behavioral Trust Timeline"
          subtitle="Real-time sliding-window Isolation Forest anomaly scoring stream with graduated thresholds."
          headerAction={
            <div style={{ display: 'flex', gap: '16px', fontSize: '11px', color: 'var(--text-secondary)' }}>
              <span style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
                <span style={{ width: '8px', height: '8px', borderRadius: '50%', backgroundColor: 'var(--accent-warn)' }}></span>
                Step-Up (75%)
              </span>
              <span style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
                <span style={{ width: '8px', height: '8px', borderRadius: '50%', backgroundColor: 'var(--accent-danger)' }}></span>
                Lock (50%)
              </span>
            </div>
          }
        >
          <div style={{ height: '320px', marginTop: '12px' }}>
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={session.timeline} margin={{ top: 10, right: 10, left: -20, bottom: 20 }}>
                <defs>
                  <linearGradient id="scoreAreaGrad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor={stateColor} stopOpacity={0.35} />
                    <stop offset="95%" stopColor={stateColor} stopOpacity={0.0} />
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="var(--border-subtle)" vertical={false} />
                <XAxis 
                  dataKey="time" 
                  stroke="var(--text-tertiary)"
                  tick={{ fill: 'var(--text-secondary)', fontSize: 11 }}
                  label={{ value: 'Sampling Time (UTC)', position: 'bottom', offset: 0, fill: 'var(--text-secondary)', fontSize: 11 }}
                />
                <YAxis 
                  domain={[0, 100]} 
                  stroke="var(--text-tertiary)"
                  tick={{ fill: 'var(--text-secondary)', fontSize: 11 }}
                  label={{ value: 'Trust Score %', angle: -90, position: 'insideLeft', fill: 'var(--text-secondary)', fontSize: 11 }}
                />
                <RechartsTooltip
                  contentStyle={{
                    backgroundColor: 'var(--bg-elevated)',
                    border: '1px solid var(--border-subtle)',
                    borderRadius: '8px',
                    boxShadow: 'var(--shadow-md)',
                    fontSize: '12px',
                  }}
                  formatter={(val: any) => [`${val}%`, 'Trust Score']}
                />
                <ReferenceLine y={75} stroke="var(--accent-warn)" strokeDasharray="4 4" label={{ value: 'Step-Up: 75%', fill: 'var(--accent-warn)', fontSize: 10, position: 'top' }} />
                <ReferenceLine y={50} stroke="var(--accent-danger)" strokeDasharray="4 4" label={{ value: 'Lock: 50%', fill: 'var(--accent-danger)', fontSize: 10, position: 'top' }} />
                <Area 
                  type="monotone" 
                  dataKey="score" 
                  stroke={stateColor} 
                  strokeWidth={2.5} 
                  fillOpacity={1} 
                  fill="url(#scoreAreaGrad)" 
                  name="Trust Score"
                />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </Card>

        {/* Right: Network Panel & Geo-Map */}
        <Card
          title="Network & Geo-Perimeter"
          subtitle="Real-time IP telemetry, reverse ASN reputation, and coordinates."
        >
          {/* Stylized Geo Map Canvas */}
          <div
            style={{
              height: '140px',
              backgroundColor: 'var(--bg-base)',
              borderRadius: 'var(--radius-md)',
              border: '1px solid var(--border-subtle)',
              position: 'relative',
              overflow: 'hidden',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              marginBottom: '16px',
            }}
          >
            {/* World Grid Lines */}
            <svg width="100%" height="100%" style={{ position: 'absolute', inset: 0, opacity: 0.15 }}>
              <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
                <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#38bdf8" strokeWidth="0.7" />
              </pattern>
              <rect width="100%" height="100%" fill="url(#grid)" />
            </svg>

            {/* Glowing Geo Pin */}
            <div
              style={{
                display: 'flex',
                flexDirection: 'column',
                alignItems: 'center',
                zIndex: 2,
              }}
            >
              <div
                style={{
                  width: '24px',
                  height: '24px',
                  borderRadius: '50%',
                  backgroundColor: session.is_tor ? 'var(--accent-danger)' : 'var(--accent-primary)',
                  boxShadow: `0 0 16px ${session.is_tor ? 'var(--accent-danger)' : 'var(--accent-primary)'}`,
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  color: '#fff',
                }}
                className="animate-pulse-dot"
              >
                <MapPin size={14} />
              </div>
              <span
                className="mono-font"
                style={{
                  marginTop: '6px',
                  fontSize: '11px',
                  fontWeight: '700',
                  color: 'var(--text-primary)',
                  backgroundColor: 'rgba(10, 14, 23, 0.85)',
                  padding: '2px 8px',
                  borderRadius: '4px',
                  border: '1px solid var(--border-subtle)',
                }}
              >
                {session.lat.toFixed(2)}°N, {session.lon.toFixed(2)}°W
              </span>
            </div>
          </div>

          {/* Network Key/Value Details */}
          <div style={{ display: 'flex', flexDirection: 'column', gap: '10px', fontSize: '12px' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', paddingBottom: '6px', borderBottom: '1px solid var(--border-subtle)' }}>
              <span style={{ color: 'var(--text-secondary)' }}>Public IP</span>
              <span className="mono-font" style={{ color: 'var(--text-primary)', fontWeight: '600' }}>{session.ip_address}</span>
            </div>

            <div style={{ display: 'flex', justifyContent: 'space-between', paddingBottom: '6px', borderBottom: '1px solid var(--border-subtle)' }}>
              <span style={{ color: 'var(--text-secondary)' }}>ISP / Carrier</span>
              <span style={{ color: 'var(--text-primary)', fontWeight: '500', maxWidth: '180px', textAlign: 'right', whiteSpace: 'nowrap', textOverflow: 'ellipsis', overflow: 'hidden' }}>
                {session.network_isp}
              </span>
            </div>

            <div style={{ display: 'flex', justifyContent: 'space-between', paddingBottom: '6px', borderBottom: '1px solid var(--border-subtle)' }}>
              <span style={{ color: 'var(--text-secondary)' }}>ASN Identifier</span>
              <span className="mono-font" style={{ color: 'var(--text-primary)' }}>{session.asn}</span>
            </div>

            <div style={{ display: 'flex', justifyContent: 'space-between', paddingBottom: '6px', borderBottom: '1px solid var(--border-subtle)' }}>
              <span style={{ color: 'var(--text-secondary)' }}>Anonymizer Threat</span>
              <span style={{ fontWeight: '600', color: session.is_tor ? 'var(--accent-danger)' : (session.is_vpn ? 'var(--accent-warn)' : 'var(--accent-trust)') }}>
                {session.is_tor ? 'Tor Exit Node' : (session.is_vpn ? 'VPN / Proxy' : 'None Detected')}
              </span>
            </div>

            <div style={{ display: 'flex', justifyContent: 'space-between' }}>
              <span style={{ color: 'var(--text-secondary)' }}>Device Profile</span>
              <span style={{ color: 'var(--text-secondary)', fontSize: '11px', maxWidth: '180px', textAlign: 'right', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                {session.user_agent.split(')')[0] + ')'}
              </span>
            </div>
          </div>
        </Card>
      </div>

      {/* Per-Signal Explainability Breakdown Cards */}
      <div style={{ marginBottom: '24px' }}>
        <h2 className="display-font" style={{ fontSize: '18px', fontWeight: '600', marginBottom: '14px', color: 'var(--text-primary)' }}>
          Per-Signal Behavioral Explainability Breakdown
        </h2>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: '16px' }}>
          {session.explainability.map((sig, idx) => {
            const sigColor = sig.status === 'OPTIMAL' ? 'var(--accent-trust)' : (sig.status === 'WARNING' ? 'var(--accent-warn)' : 'var(--accent-danger)');
            return (
              <div
                key={idx}
                className="card"
                style={{
                  borderLeft: `3px solid ${sigColor}`,
                  backgroundColor: 'var(--bg-surface)',
                  padding: '18px',
                }}
              >
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                  <span style={{ fontSize: '13px', fontWeight: '600', color: 'var(--text-primary)' }}>{sig.name}</span>
                  <StatusBadge status={sig.status} size="sm" />
                </div>

                <div style={{ display: 'flex', alignItems: 'baseline', gap: '6px', marginBottom: '10px' }}>
                  <span className="display-font mono-font" style={{ fontSize: '26px', fontWeight: '700', color: sigColor }}>
                    {sig.score.toFixed(1)}%
                  </span>
                  <span style={{ fontSize: '11px', color: 'var(--text-tertiary)' }}>confidence</span>
                </div>

                <p style={{ fontSize: '12px', color: 'var(--text-secondary)', lineHeight: '1.45' }}>
                  {sig.description}
                </p>
              </div>
            );
          })}
        </div>
      </div>

      {/* Session Events & Audit Log */}
      <Card
        title="Session Security Audit Trail"
        subtitle="Cryptographically verified state-transitions, risk spikes, and administrative interventions."
      >
        {session.events.length === 0 ? (
          <p style={{ color: 'var(--text-secondary)', textAlign: 'center', padding: '24px 0', fontSize: '13px' }}>
            No security transitions or threat events recorded for this session.
          </p>
        ) : (
          <div className="table-container">
            <table className="data-table">
              <thead>
                <tr>
                  <th>Timestamp</th>
                  <th>Event Type</th>
                  <th>Severity</th>
                  <th>Risk Score</th>
                  <th>Details & Remediation</th>
                </tr>
              </thead>
              <tbody>
                {session.events.map((ev) => (
                  <tr key={ev.id}>
                    <td className="mono-font" style={{ fontSize: '12px', whiteSpace: 'nowrap' }}>
                      {ev.timestamp}
                    </td>
                    <td style={{ fontWeight: '600', color: 'var(--text-primary)' }}>
                      {ev.event_type}
                    </td>
                    <td>
                      <StatusBadge status={ev.severity} size="sm" />
                    </td>
                    <td className="mono-font" style={{ fontWeight: '700', color: ev.risk_score > 50 ? 'var(--accent-danger)' : 'var(--text-primary)' }}>
                      {ev.risk_score.toFixed(1)}
                    </td>
                    <td style={{ color: 'var(--text-secondary)', fontSize: '12px' }}>
                      {ev.details}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </Card>
    </div>
  );
}
