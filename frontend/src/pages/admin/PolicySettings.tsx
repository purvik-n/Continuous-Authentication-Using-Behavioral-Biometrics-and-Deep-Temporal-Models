import React, { useEffect, useState, useCallback } from 'react';
import { API_BASE_URL } from "../../config";
import { 
  Settings, Save, AlertTriangle, ShieldCheck, Database, 
  Plus, Trash2, Globe, CheckCircle2, RefreshCw, Sparkles, Users,
  ExternalLink, Play, Monitor
} from 'lucide-react';
import { useNavigate } from 'react-router-dom';
import { 
  Card, Button, StatusBadge, PageHeader, SkeletonLoader, 
  ErrorState, Modal 
} from '../../components/common';
import { useToast } from '../../contexts/ToastContext';

interface AllowlistEntry {
  id: number;
  entry_type: 'ISP' | 'ASN' | 'IP' | 'CIDR';
  value: string;
  description: string;
  created_at: string;
}

export default function PolicySettings() {
  const navigate = useNavigate();
  const { success, error: toastError } = useToast();

  const [lockThreshold, setLockThreshold] = useState<number>(50);
  const [stepUpThreshold, setStepUpThreshold] = useState<number>(75);
  const [riskThreshold, setRiskThreshold] = useState<number>(75);
  const [saving, setSaving] = useState(false);
  const [loading, setLoading] = useState(true);

  // Demo seeding and Expo Demo Mode state
  const [seeding, setSeeding] = useState(false);
  const [demoMode, setDemoMode] = useState<boolean>(() => localStorage.getItem('trustloop_demo_mode') === 'true');
  const [togglingDemo, setTogglingDemo] = useState(false);

  // Allowlist state
  const [allowlist, setAllowlist] = useState<AllowlistEntry[]>([]);
  const [allowlistLoading, setAllowlistLoading] = useState(false);
  const [newEntryOpen, setNewEntryOpen] = useState(false);
  const [entryType, setEntryType] = useState<'ISP' | 'ASN' | 'IP' | 'CIDR'>('ISP');
  const [entryValue, setEntryValue] = useState('');
  const [entryDesc, setEntryDesc] = useState('');

  const token = () => localStorage.getItem('trustloop_token') || '';
  const adminHeaders = () => ({
    'Authorization': `Bearer ${token()}`,
    'Content-Type': 'application/json',
  });

  const fetchData = useCallback(async () => {
    setLoading(true);
    try {
      const [settingsRes, allowlistRes] = await Promise.all([
        fetch(`${API_BASE_URL}/api/admin/settings`, { headers: adminHeaders() }),
        fetch(`${API_BASE_URL}/api/admin/network/allowlist`, { headers: adminHeaders() }),
      ]);

      if (settingsRes.ok) {
        const sData = await settingsRes.json();
        setLockThreshold(sData.lock_threshold || 50);
        setStepUpThreshold(sData.step_up_threshold || 75);
        setRiskThreshold(sData.risk_threshold || 75);
        if (typeof sData.demo_mode === 'boolean') {
          setDemoMode(sData.demo_mode);
          localStorage.setItem('trustloop_demo_mode', String(sData.demo_mode));
        }
      }

      if (allowlistRes.ok) {
        const aData = await allowlistRes.json();
        setAllowlist(Array.isArray(aData) ? aData : []);
      }
    } catch (err: any) {
      toastError('Failed to load policy settings', err.message);
    } finally {
      setLoading(false);
    }
  }, []);

  const handleToggleDemoMode = async () => {
    setTogglingDemo(true);
    try {
      const nextState = !demoMode;
      const res = await fetch(`${API_BASE_URL}/api/demo/toggle`, {
        method: 'POST',
        headers: adminHeaders(),
        body: JSON.stringify({ enabled: nextState }),
      });
      if (!res.ok) throw new Error('Failed to toggle demo mode');
      const data = await res.json();
      setDemoMode(data.demo_mode);
      localStorage.setItem('trustloop_demo_mode', String(data.demo_mode));
      success(
        `Demo Mode ${data.demo_mode ? 'Enabled' : 'Disabled'}`,
        data.demo_mode
          ? 'Expo Demo Mode is active. Instant baselines seeded, 5-batch guests enabled, and projector layout ready.'
          : 'Standard enterprise zero-trust mode restored.'
      );
    } catch (err: any) {
      toastError('Failed to toggle Demo Mode', err.message);
    } finally {
      setTogglingDemo(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, [fetchData]);

  const handleSavePolicy = async () => {
    setSaving(true);
    try {
      const res = await fetch(`${API_BASE_URL}/api/admin/settings`, {
        method: 'POST',
        headers: adminHeaders(),
        body: JSON.stringify({
          lock_threshold: lockThreshold,
          step_up_threshold: stepUpThreshold,
          risk_threshold: riskThreshold,
        }),
      });
      if (!res.ok) throw new Error('Policy update failed');
      success('Policy Updated', `Tiers configured: Step-Up at ${stepUpThreshold}%, Lock at ${lockThreshold}%.`);
    } catch (err: any) {
      toastError('Error saving policy', err.message);
    } finally {
      setSaving(false);
    }
  };

  const handleLoadDemoData = async () => {
    setSeeding(true);
    try {
      const res = await fetch(`${API_BASE_URL}/api/admin/demo/seed`, {
        method: 'POST',
        headers: adminHeaders(),
      });
      if (!res.ok) throw new Error('Failed to execute demo seeder');
      const data = await res.json();
      success(
        'Demo Data Seeded Successfully!',
        `Seeded ${data.users_seeded || 5} employee users, ${data.sessions_seeded || 4} representative sessions, and audit events.`
      );
      fetchData();
    } catch (err: any) {
      toastError('Demo Seeding Failed', err.message);
    } finally {
      setSeeding(false);
    }
  };

  const handleAddAllowlist = async (e: React.FormEvent) => {
    e.preventDefault();
    setAllowlistLoading(true);
    try {
      const res = await fetch(`${API_BASE_URL}/api/admin/network/allowlist`, {
        method: 'POST',
        headers: adminHeaders(),
        body: JSON.stringify({
          entry_type: entryType,
          value: entryValue,
          description: entryDesc || undefined,
        }),
      });
      if (!res.ok) {
        const errJson = await res.json().catch(() => ({}));
        throw new Error(errJson.detail || 'Failed to add allowlist entry');
      }
      success('Allowlist Entry Added', `Added ${entryType} rule: ${entryValue}`);
      setNewEntryOpen(false);
      setEntryValue('');
      setEntryDesc('');
      fetchData();
    } catch (err: any) {
      toastError('Error adding allowlist rule', err.message);
    } finally {
      setAllowlistLoading(false);
    }
  };

  const handleDeleteAllowlist = async (id: number) => {
    if (!window.confirm('Delete this allowlist rule?')) return;
    try {
      const res = await fetch(`${API_BASE_URL}/api/admin/network/allowlist/${id}`, {
        method: 'DELETE',
        headers: adminHeaders(),
      });
      if (!res.ok) throw new Error('Delete failed');
      success('Rule Deleted', 'Allowlist entry removed.');
      setAllowlist((prev) => prev.filter((item) => item.id !== id));
    } catch (err: any) {
      toastError('Error deleting rule', err.message);
    }
  };

  if (loading) {
    return (
      <div style={{ maxWidth: '1000px', margin: '0 auto' }}>
        <SkeletonLoader height="36px" width="350px" style={{ marginBottom: '24px' }} />
        <SkeletonLoader height="300px" style={{ marginBottom: '24px' }} />
        <SkeletonLoader height="240px" />
      </div>
    );
  }

  return (
    <div style={{ maxWidth: '1000px', margin: '0 auto' }}>
      <PageHeader
        title="Policy Engine & Enterprise Controls"
        subtitle="Manage continuous behavioral biometric thresholds, corporate network perimeter allowlists, and presentation demo seeds."
        breadcrumbs={[
          { label: 'Admin Console', to: '/admin/overview' },
          { label: 'Policy Settings' },
        ]}
        actions={
          <div style={{ display: 'flex', gap: '10px' }}>
            <Button
              variant="outline"
              size="sm"
              iconLeft={<Users size={14} />}
              onClick={() => navigate('/admin/employees')}
            >
              Manage Employees
            </Button>
            <Button
              variant="secondary"
              size="sm"
              iconLeft={<Database size={14} color="var(--accent-primary)" />}
              loading={seeding}
              onClick={handleLoadDemoData}
            >
              {seeding ? 'Seeding Database...' : 'Load Demo Data'}
            </Button>
          </div>
        }
      />

      {/* Graduated Response Sliders */}
      <Card
        title="Graduated Response Tiers & Anomaly Thresholds"
        subtitle="Dynamic risk mitigation boundaries applied in real-time across all active user sessions."
        style={{ marginBottom: '24px' }}
      >
        <div style={{ display: 'flex', flexDirection: 'column', gap: '24px' }}>
          {/* STEP-UP Threshold Slider */}
          <div style={{ paddingBottom: '20px', borderBottom: '1px solid var(--border-subtle)' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '8px', alignItems: 'center' }}>
              <span style={{ display: 'flex', alignItems: 'center', gap: '8px', fontSize: '14px', fontWeight: '600', color: 'var(--text-primary)' }}>
                <span style={{ width: '10px', height: '10px', borderRadius: '50%', backgroundColor: 'var(--accent-warn)' }}></span>
                STEP-UP Re-Authentication Boundary
              </span>
              <span className="mono-font" style={{ color: 'var(--accent-warn)', fontWeight: '700', fontSize: '16px' }}>
                {stepUpThreshold}%
              </span>
            </div>
            <input
              type="range"
              min="30"
              max="95"
              value={stepUpThreshold}
              onChange={(e) => setStepUpThreshold(Number(e.target.value))}
              style={{ width: '100%', accentColor: 'var(--accent-warn)' }}
            />
            <p style={{ fontSize: '13px', color: 'var(--text-secondary)', marginTop: '8px', lineHeight: '1.4' }}>
              Sessions dipping below <strong>{stepUpThreshold}%</strong> enter <strong>STEP-UP</strong> state. The user is prompted for password verification without interrupting background workloads or active tokens.
            </p>
          </div>

          {/* LOCK Threshold Slider */}
          <div style={{ paddingBottom: '20px', borderBottom: '1px solid var(--border-subtle)' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '8px', alignItems: 'center' }}>
              <span style={{ display: 'flex', alignItems: 'center', gap: '8px', fontSize: '14px', fontWeight: '600', color: 'var(--text-primary)' }}>
                <span style={{ width: '10px', height: '10px', borderRadius: '50%', backgroundColor: 'var(--accent-danger)' }}></span>
                LOCK Immediate Quarantine Threshold
              </span>
              <span className="mono-font" style={{ color: 'var(--accent-danger)', fontWeight: '700', fontSize: '16px' }}>
                {lockThreshold}%
              </span>
            </div>
            <input
              type="range"
              min="10"
              max="90"
              value={lockThreshold}
              onChange={(e) => setLockThreshold(Number(e.target.value))}
              style={{ width: '100%', accentColor: 'var(--accent-danger)' }}
            />
            <p style={{ fontSize: '13px', color: 'var(--text-secondary)', marginTop: '8px', lineHeight: '1.4' }}>
              Sessions dipping below <strong>{lockThreshold}%</strong> enter <strong>LOCK</strong> state. Access tokens are immediately revoked, the screen is locked, and incident telemetry is dispatched.
            </p>
          </div>

          <div style={{ display: 'flex', justifyContent: 'flex-end' }}>
            <Button
              variant="primary"
              iconLeft={<Save size={16} />}
              loading={saving}
              onClick={handleSavePolicy}
            >
              Save Policy Changes
            </Button>
          </div>
        </div>
      </Card>

      {/* Corporate Network Allowlist */}
      <Card
        title="Corporate Network Perimeter Allowlist"
        subtitle="Trusted corporate ISPs, ASN autonomous networks, CIDR blocks, and gateway IP addresses."
        headerAction={
          <Button
            variant="outline"
            size="sm"
            iconLeft={<Plus size={14} />}
            onClick={() => setNewEntryOpen(true)}
          >
            Add Allowlist Rule
          </Button>
        }
        style={{ marginBottom: '24px' }}
      >
        {allowlist.length === 0 ? (
          <p style={{ color: 'var(--text-secondary)', textAlign: 'center', padding: '24px 0', fontSize: '13px' }}>
            No allowlist rules configured. All external IPs are treated as untrusted networks.
          </p>
        ) : (
          <div className="table-container">
            <table className="data-table">
              <thead>
                <tr>
                  <th>Type</th>
                  <th>Network Value</th>
                  <th>Description</th>
                  <th>Created</th>
                  <th style={{ textAlign: 'right' }}>Actions</th>
                </tr>
              </thead>
              <tbody>
                {allowlist.map((rule) => (
                  <tr key={rule.id}>
                    <td>
                      <StatusBadge status={rule.entry_type} size="sm" />
                    </td>
                    <td className="mono-font" style={{ fontWeight: '600', color: 'var(--text-primary)' }}>
                      {rule.value}
                    </td>
                    <td style={{ color: 'var(--text-secondary)', fontSize: '12px' }}>
                      {rule.description || 'Corporate verified perimeter'}
                    </td>
                    <td className="mono-font" style={{ fontSize: '11px', color: 'var(--text-tertiary)' }}>
                      {rule.created_at || 'Default Rule'}
                    </td>
                    <td style={{ textAlign: 'right' }}>
                      <button
                        onClick={() => handleDeleteAllowlist(rule.id)}
                        aria-label="Delete rule"
                        style={{
                          background: 'none',
                          border: 'none',
                          color: 'var(--text-tertiary)',
                          cursor: 'pointer',
                          padding: '4px',
                        }}
                        onMouseEnter={(e) => (e.currentTarget.style.color = 'var(--accent-danger)')}
                        onMouseLeave={(e) => (e.currentTarget.style.color = 'var(--text-tertiary)')}
                      >
                        <Trash2 size={15} />
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </Card>

      {/* Expo Demo Mode Control Card */}
      <Card
        title="Expo Demo Mode Settings"
        subtitle="Designed for school students (class 10 and 12) visiting an expo. Auto-seeds realistic enrolled profiles, provides interactive guest challenges, 60s kiosk auto-reset, and privacy proof panels."
        style={{
          border: demoMode ? '1px solid var(--accent-primary-border)' : '1px solid var(--border-subtle)',
          backgroundColor: demoMode ? 'rgba(56, 189, 248, 0.04)' : 'var(--bg-surface)',
          marginBottom: '24px',
        }}
        headerAction={
          <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
            <StatusBadge
              status={demoMode ? 'MONITOR' : 'STEP-UP'}
              label={demoMode ? 'DEMO MODE ACTIVE' : 'STANDARD MODE'}
            />
            <Button
              variant={demoMode ? 'outline' : 'primary'}
              size="sm"
              loading={togglingDemo}
              onClick={handleToggleDemoMode}
            >
              {demoMode ? 'Turn Off Demo Mode' : 'Turn On Demo Mode'}
            </Button>
          </div>
        }
      >
        <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: '16px' }}>
            <div style={{ padding: '16px', borderRadius: '10px', backgroundColor: 'var(--bg-elevated)', border: '1px solid var(--border-subtle)' }}>
              <div style={{ fontWeight: '600', fontSize: '14px', color: 'var(--text-primary)', marginBottom: '4px' }}>
                Zero-Setup Instant Baselines
              </div>
              <div style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.4' }}>
                Pre-seeds Alice Smith with complete 15/15 enrollment baselines. No screen shows "0/15 enrollment" during expo demonstrations.
              </div>
            </div>

            <div style={{ padding: '16px', borderRadius: '10px', backgroundColor: 'var(--bg-elevated)', border: '1px solid var(--border-subtle)' }}>
              <div style={{ fontWeight: '600', fontSize: '14px', color: 'var(--text-primary)', marginBottom: '4px' }}>
                Interactive 5-Batch Challenge
              </div>
              <div style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.4' }}>
                Guest profiles enroll with only 5 typing trials instead of 15. Lets visiting students test their own typing rhythms against friends and bots.
              </div>
            </div>

            <div style={{ padding: '16px', borderRadius: '10px', backgroundColor: 'var(--bg-elevated)', border: '1px solid var(--border-subtle)' }}>
              <div style={{ fontWeight: '600', fontSize: '14px', color: 'var(--text-primary)', marginBottom: '4px' }}>
                Kiosk Safeguards & Privacy Proof
              </div>
              <div style={{ fontSize: '13px', color: 'var(--text-secondary)', lineHeight: '1.4' }}>
                60-second idle auto-reset cleans up guest data. Modal proves no text or characters are ever saved—only millisecond timings.
              </div>
            </div>
          </div>

          <div style={{ display: 'flex', gap: '12px', flexWrap: 'wrap', paddingTop: '12px', borderTop: '1px solid var(--border-subtle)' }}>
            <Button
              variant="secondary"
              size="sm"
              iconLeft={<Play size={14} color="var(--accent-primary)" />}
              onClick={() => navigate('/demo/challenge')}
            >
              Open "Can you fool TrustLoop?" Challenge
            </Button>
            <Button
              variant="outline"
              size="sm"
              iconLeft={<Monitor size={14} />}
              onClick={() => navigate('/')}
            >
              Visit Demo Landing Page
            </Button>
            <Button
              variant="outline"
              size="sm"
              iconLeft={<Database size={14} />}
              loading={seeding}
              onClick={handleLoadDemoData}
            >
              Re-seed Baseline Demo Users
            </Button>
          </div>
        </div>
      </Card>

      {/* Add Allowlist Rule Modal */}
      <Modal
        isOpen={newEntryOpen}
        onClose={() => setNewEntryOpen(false)}
        title="Add Corporate Allowlist Rule"
        subtitle="Network connections originating from allowlisted entities bypass untrusted cellular/remote threat scoring."
      >
        <form onSubmit={handleAddAllowlist} style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
          <div>
            <label style={{ display: 'block', marginBottom: '6px', fontSize: '13px', color: 'var(--text-secondary)' }}>
              Rule Entity Type
            </label>
            <select
              className="input-field"
              value={entryType}
              onChange={(e) => setEntryType(e.target.value as any)}
            >
              <option value="ISP">ISP (Internet Service Provider Name)</option>
              <option value="ASN">ASN (Autonomous System Number e.g. AS15169)</option>
              <option value="IP">IP Address (Static Gateway)</option>
              <option value="CIDR">CIDR Subnet (e.g. 192.168.1.0/24)</option>
            </select>
          </div>

          <div>
            <label style={{ display: 'block', marginBottom: '6px', fontSize: '13px', color: 'var(--text-secondary)' }}>
              Network Value
            </label>
            <input
              type="text"
              className="input-field mono-font"
              value={entryValue}
              onChange={(e) => setEntryValue(e.target.value)}
              placeholder={entryType === 'ASN' ? 'AS13335' : (entryType === 'ISP' ? 'Acme Corp Internal Network' : '10.0.0.1')}
              required
            />
          </div>

          <div>
            <label style={{ display: 'block', marginBottom: '6px', fontSize: '13px', color: 'var(--text-secondary)' }}>
              Description / Business Justification
            </label>
            <input
              type="text"
              className="input-field"
              value={entryDesc}
              onChange={(e) => setEntryDesc(e.target.value)}
              placeholder="e.g. Headquarters campus primary gateway"
            />
          </div>

          <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px', marginTop: '10px' }}>
            <Button type="button" variant="outline" onClick={() => setNewEntryOpen(false)}>
              Cancel
            </Button>
            <Button type="submit" variant="primary" loading={allowlistLoading}>
              Save Allowlist Rule
            </Button>
          </div>
        </form>
      </Modal>
    </div>
  );
}
