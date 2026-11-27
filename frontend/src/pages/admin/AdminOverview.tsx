import React, { useEffect, useState, useCallback, useRef } from 'react';
import { API_BASE_URL, WS_BASE_URL } from "../../config";
import { useNavigate, Link } from 'react-router-dom';
import { 
  ShieldCheck, Users, Activity, Wifi, Lock, Unlock, 
  ChevronRight, ArrowLeft, Clock, Monitor, Zap, AlertTriangle, 
  CheckCircle, Eye, ExternalLink, RefreshCw, BarChart2 
} from 'lucide-react';
import { 
  BarChart, Bar, XAxis, YAxis, Tooltip as RechartsTooltip, 
  ResponsiveContainer, PieChart, Pie, Cell, Legend, CartesianGrid 
} from 'recharts';
import { 
  Card, KPICard, StatusBadge, Button, SkeletonLoader, 
  EmptyState, ErrorState, PageHeader 
} from '../../components/common';

interface Session {
  session_id: number;
  trust_score: number | null;
  network_risk_score?: number;
  status: string;
  state?: 'MONITOR' | 'STEP-UP' | 'LOCK';
  started_at: string;
  last_active_at: string;
  ip_address: string;
  user_agent: string;
  network_isp: string;
  network_recognized: number;
  initial_trust_score: number;
}

interface Employee {
  id: number;
  username: string;
  full_name: string;
  department: string;
  sessions: Session[];
}

interface OrgEvent {
  timestamp: string;
  event_type: string;
  username: string;
  full_name: string;
  score: number | null;
  session_id: number | null;
}

function parseUA(ua: string): string {
  let browser = 'Unknown Browser';
  let os = 'OS';
  if (ua.includes('Chrome')) browser = 'Chrome';
  else if (ua.includes('Firefox')) browser = 'Firefox';
  else if (ua.includes('Safari')) browser = 'Safari';
  if (ua.includes('Windows')) os = 'Windows';
  else if (ua.includes('Mac')) os = 'macOS';
  else if (ua.includes('Linux')) os = 'Linux';
  return `${browser} / ${os}`;
}

export default function AdminOverview() {
  const navigate = useNavigate();
  const [employees, setEmployees] = useState<Employee[]>([]);
  const [events, setEvents] = useState<OrgEvent[]>([]);
  const [networkStats, setNetworkStats] = useState({ recognized: 0, unrecognized: 0 });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const adminToken = () => localStorage.getItem('trustloop_token') || '';
  const adminHeaders = () => ({
    'Authorization': `Bearer ${adminToken()}`,
    'Content-Type': 'application/json',
  });

  const fetchData = useCallback(async () => {
    try {
      const [empRes, evtRes, netRes] = await Promise.all([
        fetch(`${API_BASE_URL}/api/admin/employees`, { headers: adminHeaders() }),
        fetch(`${API_BASE_URL}/api/admin/events`, { headers: adminHeaders() }),
        fetch(`${API_BASE_URL}/api/admin/network_stats`, { headers: adminHeaders() }),
      ]);

      if (!empRes.ok) throw new Error('Failed to fetch employee sessions');
      const empData = await empRes.json();
      const evtData = evtRes.ok ? await evtRes.json() : [];
      const netData = netRes.ok ? await netRes.json() : { recognized: 0, unrecognized: 0 };

      setEmployees(Array.isArray(empData) ? empData : []);
      setEvents(Array.isArray(evtData) ? evtData : []);
      setNetworkStats(netData);
      setError(null);
    } catch (err: any) {
      setError(err.message || 'Error communicating with TrustLoop API');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 4000);
    return () => clearInterval(interval);
  }, [fetchData]);

  // Aggregate stats from real backend data (0 hardcoded values)
  const totalEmployees = employees.length;
  const allSessions = employees.flatMap(e => e.sessions || []);
  const activeSessions = allSessions.filter(s => s.status === 'active').length;
  const lockedSessions = allSessions.filter(s => s.status === 'locked' || s.state === 'LOCK').length;
  const stepUpSessions = allSessions.filter(s => s.state === 'STEP-UP').length;

  const validScores = allSessions.filter(s => s.trust_score != null).map(s => s.trust_score!);
  const avgTrustScore = validScores.length > 0 
    ? Math.round(validScores.reduce((a, b) => a + b, 0) / validScores.length)
    : 100;

  // Real Department breakdown
  const deptMap: Record<string, { total: number; sum: number }> = {};
  employees.forEach(e => {
    const dept = e.department || 'General';
    if (!deptMap[dept]) deptMap[dept] = { total: 0, sum: 0 };
    const latestScore = e.sessions[0]?.trust_score ?? 100;
    deptMap[dept].total += 1;
    deptMap[dept].sum += latestScore;
  });

  const departmentData = Object.entries(deptMap).map(([name, data]) => ({
    name,
    score: Math.round(data.sum / data.total),
    employees: data.total,
  }));

  // Network distribution pie data
  const totalNet = (networkStats.recognized || 0) + (networkStats.unrecognized || 0);
  const networkPieData = [
    { name: 'Allowlisted Corporate', value: networkStats.recognized || 0, color: 'var(--accent-trust)' },
    { name: 'External / Untrusted', value: networkStats.unrecognized || 0, color: 'var(--accent-warn)' },
  ];

  // All active sessions flattened for the live session overview
  const liveSessions = allSessions.map(s => {
    const owner = employees.find(e => e.sessions.some(sess => sess.session_id === s.session_id));
    return {
      ...s,
      owner_name: owner?.full_name || 'User',
      owner_username: owner?.username || '',
      owner_dept: owner?.department || '',
    };
  }).sort((a, b) => (b.session_id - a.session_id));

  return (
    <div style={{ maxWidth: '1400px', margin: '0 auto' }}>
      {/* Header */}
      <PageHeader
        title="Security Operations Overview"
        subtitle="Continuous behavioral identity telemetry, graduated threat state distribution, and live employee sessions."
        breadcrumbs={[
          { label: 'Admin Console' },
          { label: 'Overview' },
        ]}
        actions={
          <div style={{ display: 'flex', gap: '8px' }}>
            <Button
              variant="outline"
              size="sm"
              iconLeft={<RefreshCw size={14} />}
              onClick={fetchData}
            >
              Refresh
            </Button>
            <Button
              variant="primary"
              size="sm"
              iconLeft={<Zap size={14} />}
              onClick={() => navigate('/admin/simulations')}
            >
              Simulate Attacks
            </Button>
          </div>
        }
      />

      {error && (
        <ErrorState
          title="Telemetry Feed Error"
          message={error}
          onRetry={fetchData}
          style={{ marginBottom: '24px' }}
        />
      )}

      {loading && !error && employees.length === 0 ? (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '16px' }}>
            <SkeletonLoader variant="card" count={4} />
          </div>
          <SkeletonLoader height="340px" />
        </div>
      ) : (
        <>
          {/* KPI Summary Cards */}
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', gap: '16px', marginBottom: '24px' }}>
            <KPICard
              label="Employees Monitored"
              value={totalEmployees}
              subtext="Enrolled behavioral profiles"
              trend="Zero-Hardware Biometrics"
              trendDirection="neutral"
              icon={<Users size={20} />}
            />

            <KPICard
              label="Active Live Sessions"
              value={activeSessions}
              subtext={`${stepUpSessions} in STEP-UP state`}
              accentColor="var(--accent-primary)"
              trend={activeSessions > 0 ? "Continuous Streams Active" : "No Active Sessions"}
              trendDirection={activeSessions > 0 ? "up" : "neutral"}
              trendIsGood={true}
              icon={<Activity size={20} />}
            />

            <KPICard
              label="Org Average Trust Score"
              value={`${avgTrustScore}%`}
              subtext="Composite keystroke & mouse health"
              accentColor={avgTrustScore >= 80 ? 'var(--accent-trust)' : (avgTrustScore >= 60 ? 'var(--accent-warn)' : 'var(--accent-danger)')}
              trend={avgTrustScore >= 80 ? 'Optimal Baseline Match' : 'Intervention Recommended'}
              trendDirection={avgTrustScore >= 80 ? 'up' : 'down'}
              trendIsGood={avgTrustScore >= 80}
              icon={<ShieldCheck size={20} />}
            />

            <KPICard
              label="Quarantined Sessions"
              value={lockedSessions}
              subtext="Violating policy lock threshold"
              accentColor={lockedSessions === 0 ? 'var(--accent-trust)' : 'var(--accent-danger)'}
              trend={lockedSessions === 0 ? "Perimeter Secure" : `${lockedSessions} Session(s) Isolated`}
              trendDirection={lockedSessions === 0 ? "up" : "down"}
              trendIsGood={lockedSessions === 0}
              icon={<Lock size={20} />}
            />
          </div>

          {/* Main Content Grid: Live Sessions Table + Activity Feed */}
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 380px', gap: '24px', marginBottom: '24px' }}>
            {/* Live Sessions Table */}
            <Card
              title="Enterprise Active Sessions"
              subtitle="Click any session row or 'View Detail' for real-time explainability breakdown and network geo-tracing."
              headerAction={
                <span className="mono-font" style={{ fontSize: '12px', color: 'var(--text-tertiary)' }}>
                  Total: {liveSessions.length}
                </span>
              }
            >
              {liveSessions.length === 0 ? (
                <EmptyState
                  title="No Recorded Sessions"
                  description="No continuous biometric sessions are currently active. Click below to load realistic demo sessions."
                  action={
                    <Button
                      variant="primary"
                      size="sm"
                      onClick={() => navigate('/admin/policy')}
                    >
                      Go to Policy & Load Demo Data
                    </Button>
                  }
                />
              ) : (
                <div className="table-container">
                  <table className="data-table">
                    <thead>
                      <tr>
                        <th>Employee</th>
                        <th>IP & Carrier</th>
                        <th>Device & OS</th>
                        <th>Trust Score</th>
                        <th>State</th>
                        <th style={{ textAlign: 'right' }}>Actions</th>
                      </tr>
                    </thead>
                    <tbody>
                      {liveSessions.map((s) => {
                        const score = s.trust_score != null ? Math.round(s.trust_score) : 100;
                        const stateVariant = s.state || (s.status === 'locked' ? 'LOCK' : (score < 75 ? 'STEP-UP' : 'MONITOR'));
                        return (
                          <tr
                            key={s.session_id}
                            style={{ cursor: 'pointer' }}
                            onClick={() => navigate(`/admin/sessions/${s.session_id}`)}
                          >
                            <td>
                              <div style={{ fontWeight: '600', color: 'var(--text-primary)' }}>
                                {s.owner_name}
                              </div>
                              <div style={{ fontSize: '11px', color: 'var(--text-secondary)' }}>
                                {s.owner_dept} ({s.owner_username})
                              </div>
                            </td>

                            <td>
                              <div className="mono-font" style={{ fontSize: '12px', fontWeight: '500' }}>
                                {s.ip_address}
                              </div>
                              <div style={{ fontSize: '11px', color: 'var(--text-secondary)', maxWidth: '140px', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                                {s.network_isp}
                              </div>
                            </td>

                            <td style={{ fontSize: '12px', color: 'var(--text-secondary)' }}>
                              {parseUA(s.user_agent || '')}
                            </td>

                            <td>
                              <span
                                className="mono-font"
                                style={{
                                  fontWeight: '700',
                                  fontSize: '13px',
                                  color: score >= 75 ? 'var(--accent-trust)' : (score >= 50 ? 'var(--accent-warn)' : 'var(--accent-danger)'),
                                }}
                              >
                                {score}%
                              </span>
                            </td>

                            <td>
                              <StatusBadge status={stateVariant} size="sm" />
                            </td>

                            <td style={{ textAlign: 'right' }}>
                              <Button
                                variant="outline"
                                size="sm"
                                onClick={(e) => {
                                  e.stopPropagation();
                                  navigate(`/admin/sessions/${s.session_id}`);
                                }}
                                iconRight={<ExternalLink size={12} />}
                              >
                                Detail
                              </Button>
                            </td>
                          </tr>
                        );
                      })}
                    </tbody>
                  </table>
                </div>
              )}
            </Card>

            {/* Right Column: Recent Threat Alerts & Event Log */}
            <Card
              title="Recent Security Alerts"
              subtitle="Cryptographic audit stream of threat detections & policy violations."
            >
              {events.length === 0 ? (
                <p style={{ color: 'var(--text-secondary)', fontSize: '13px', textAlign: 'center', padding: '24px 0' }}>
                  No security events logged in current audit window.
                </p>
              ) : (
                <div style={{ display: 'flex', flexDirection: 'column', gap: '10px', maxHeight: '420px', overflowY: 'auto' }}>
                  {events.slice(0, 15).map((ev, idx) => {
                    const isCrit = ev.event_type.includes('Lock') || ev.event_type.includes('Tor') || ev.event_type.includes('Travel');
                    const isWarn = ev.event_type.includes('Step-Up') || ev.event_type.includes('Risk') || ev.event_type.includes('Drift');
                    return (
                      <div
                        key={idx}
                        style={{
                          padding: '10px 12px',
                          borderRadius: 'var(--radius-sm)',
                          backgroundColor: 'var(--bg-elevated)',
                          border: `1px solid ${isCrit ? 'var(--accent-danger-border)' : (isWarn ? 'var(--accent-warn-border)' : 'var(--border-subtle)')}`,
                          display: 'flex',
                          flexDirection: 'column',
                          gap: '4px',
                        }}
                      >
                        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                          <span style={{ fontSize: '12px', fontWeight: '600', color: isCrit ? 'var(--accent-danger)' : (isWarn ? 'var(--accent-warn)' : 'var(--text-primary)') }}>
                            {ev.event_type}
                          </span>
                          <span className="mono-font" style={{ fontSize: '11px', color: 'var(--text-tertiary)' }}>
                            {ev.timestamp.split(' ')[1] || ev.timestamp}
                          </span>
                        </div>
                        <div style={{ fontSize: '11px', color: 'var(--text-secondary)', display: 'flex', justifyContent: 'space-between' }}>
                          <span>{ev.full_name} ({ev.username})</span>
                          {ev.score != null && (
                            <span className="mono-font" style={{ fontWeight: '600', color: ev.score >= 75 ? 'var(--accent-trust)' : 'var(--accent-danger)' }}>
                              Trust: {Math.round(ev.score)}%
                            </span>
                          )}
                        </div>
                      </div>
                    );
                  })}
                </div>
              )}
            </Card>
          </div>

          {/* Department Breakdown & Network Distribution Charts */}
          <div style={{ display: 'grid', gridTemplateColumns: '2fr 1fr', gap: '24px' }}>
            {/* Department Chart */}
            <Card
              title="Departmental Trust Health Averages"
              subtitle="Aggregated behavioral fidelity scores across organizational units."
            >
              {departmentData.length === 0 ? (
                <p style={{ color: 'var(--text-secondary)', textAlign: 'center', padding: '30px 0' }}>No department data available.</p>
              ) : (
                <div style={{ height: '220px', marginTop: '10px' }}>
                  <ResponsiveContainer width="100%" height="100%">
                    <BarChart data={departmentData} margin={{ top: 10, right: 10, left: -20, bottom: 15 }}>
                      <CartesianGrid strokeDasharray="3 3" stroke="var(--border-subtle)" vertical={false} />
                      <XAxis 
                        dataKey="name" 
                        stroke="var(--text-tertiary)"
                        tick={{ fill: 'var(--text-secondary)', fontSize: 11 }}
                      />
                      <YAxis 
                        domain={[0, 100]} 
                        stroke="var(--text-tertiary)"
                        tick={{ fill: 'var(--text-secondary)', fontSize: 11 }}
                        label={{ value: 'Mean Score %', angle: -90, position: 'insideLeft', fill: 'var(--text-secondary)', fontSize: 10 }}
                      />
                      <RechartsTooltip
                        contentStyle={{
                          backgroundColor: 'var(--bg-elevated)',
                          border: '1px solid var(--border-subtle)',
                          borderRadius: '8px',
                          fontSize: '12px',
                        }}
                        formatter={(val: any) => [`${val}%`, 'Mean Trust Score']}
                      />
                      <Bar dataKey="score" fill="var(--accent-primary)" radius={[4, 4, 0, 0]} />
                    </BarChart>
                  </ResponsiveContainer>
                </div>
              )}
            </Card>

            {/* Network Distribution Pie */}
            <Card
              title="Perimeter Verification"
              subtitle="Allowlisted corporate vs untrusted external IP connections."
            >
              {totalNet === 0 ? (
                <p style={{ color: 'var(--text-secondary)', textAlign: 'center', padding: '30px 0' }}>No network records found.</p>
              ) : (
                <div style={{ height: '220px', marginTop: '10px' }}>
                  <ResponsiveContainer width="100%" height="100%">
                    <PieChart>
                      <Pie
                        data={networkPieData}
                        dataKey="value"
                        nameKey="name"
                        cx="50%"
                        cy="50%"
                        innerRadius={50}
                        outerRadius={75}
                        paddingAngle={4}
                      >
                        {networkPieData.map((entry, index) => (
                          <Cell key={`cell-${index}`} fill={entry.color} />
                        ))}
                      </Pie>
                      <RechartsTooltip
                        contentStyle={{
                          backgroundColor: 'var(--bg-elevated)',
                          border: '1px solid var(--border-subtle)',
                          borderRadius: '8px',
                          fontSize: '12px',
                        }}
                      />
                      <Legend 
                        wrapperStyle={{ fontSize: '11px', color: 'var(--text-secondary)' }}
                      />
                    </PieChart>
                  </ResponsiveContainer>
                </div>
              )}
            </Card>
          </div>
        </>
      )}
    </div>
  );
}
