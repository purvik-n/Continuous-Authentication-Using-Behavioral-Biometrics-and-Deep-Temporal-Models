import React, { useEffect, useState } from 'react';
import { API_BASE_URL } from "../../config";
import { useNavigate } from 'react-router-dom';
import { 
  FileText, Download, CheckCircle, AlertTriangle, 
  Activity, ArrowRight, ExternalLink, RefreshCw 
} from 'lucide-react';
import { 
  Card, Button, StatusBadge, PageHeader, SkeletonLoader, EmptyState 
} from '../../components/common';
import { useToast } from '../../contexts/ToastContext';

export default function AuditLog() {
  const navigate = useNavigate();
  const { success, error: toastError } = useToast();
  const [events, setEvents] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  const fetchEvents = () => {
    setLoading(true);
    const token = localStorage.getItem('trustloop_token') || '';
    fetch(`${API_BASE_URL}/api/admin/events`, {
      headers: { 'Authorization': `Bearer ${token}` }
    })
      .then(r => r.json())
      .then(data => {
        if (Array.isArray(data)) setEvents(data);
      })
      .catch(err => {
        toastError('Failed to fetch events', err.message);
      })
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    fetchEvents();
  }, []);

  const getEventIcon = (type: string) => {
    if (type.includes('Lock') || type.includes('Impostor') || type.includes('Tor')) {
      return <AlertTriangle size={15} color="var(--accent-danger)" />;
    }
    if (type.includes('Risk') || type.includes('Step-Up') || type.includes('Elevated')) {
      return <AlertTriangle size={15} color="var(--accent-warn)" />;
    }
    if (type.includes('Login') || type.includes('Re-Auth') || type.includes('Enrollment') || type.includes('Verified')) {
      return <CheckCircle size={15} color="var(--accent-trust)" />;
    }
    return <Activity size={15} color="var(--accent-primary)" />;
  };

  const handleExportCSV = () => {
    const headers = ['Timestamp,Event Type,Username,Full Name,Trust Score,Session ID\n'];
    const rows = events.map(e => 
      `${e.timestamp},"${e.event_type}",${e.username},"${e.full_name}",${e.score ?? ''},${e.session_id ?? ''}`
    );
    const csvContent = headers.concat(rows).join('\n');
    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.setAttribute("href", url);
    link.setAttribute("download", `trustloop_audit_log_${new Date().toISOString().slice(0, 10)}.csv`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    success('Export Complete', 'Audit log CSV downloaded.');
  };

  return (
    <div style={{ maxWidth: '1200px', margin: '0 auto' }}>
      <PageHeader
        title="Enterprise Security Audit Log"
        subtitle="Immutable chronicle of authentication lifecycle events, biometric drift triggers, and quarantine transitions."
        breadcrumbs={[
          { label: 'Admin Console', to: '/admin/overview' },
          { label: 'Audit Log' },
        ]}
        actions={
          <div style={{ display: 'flex', gap: '8px' }}>
            <Button
              variant="outline"
              size="sm"
              iconLeft={<RefreshCw size={14} />}
              onClick={fetchEvents}
            >
              Refresh
            </Button>
            <Button
              variant="secondary"
              size="sm"
              iconLeft={<Download size={14} />}
              onClick={handleExportCSV}
              disabled={events.length === 0}
            >
              Export CSV
            </Button>
          </div>
        }
      />

      <Card style={{ padding: 0, overflow: 'hidden' }}>
        {loading ? (
          <div style={{ padding: '24px' }}>
            <SkeletonLoader variant="table-row" count={6} />
          </div>
        ) : events.length === 0 ? (
          <EmptyState
            title="No Security Events Recorded"
            description="The audit log is currently clean. Active events will register continuously as employees interact."
          />
        ) : (
          <div className="table-container" style={{ border: 'none' }}>
            <table className="data-table">
              <thead>
                <tr>
                  <th>Timestamp</th>
                  <th>Event Type</th>
                  <th>Employee</th>
                  <th>Trust Score</th>
                  <th>Session Reference</th>
                </tr>
              </thead>
              <tbody>
                {events.map((e, i) => (
                  <tr key={i}>
                    <td className="mono-font" style={{ fontSize: '12px', whiteSpace: 'nowrap' }}>
                      {e.timestamp}
                    </td>
                    <td style={{ display: 'flex', alignItems: 'center', gap: '8px', fontWeight: '500' }}>
                      {getEventIcon(e.event_type)}
                      <span style={{ color: 'var(--text-primary)' }}>{e.event_type}</span>
                    </td>
                    <td>
                      <div style={{ fontWeight: '600', color: 'var(--text-primary)' }}>{e.full_name}</div>
                      <div style={{ fontSize: '11px', color: 'var(--text-secondary)' }}>ID: {e.username}</div>
                    </td>
                    <td className="mono-font" style={{ fontWeight: '700', color: e.score != null ? (e.score < 60 ? 'var(--accent-danger)' : (e.score < 80 ? 'var(--accent-warn)' : 'var(--accent-trust)')) : 'var(--text-tertiary)' }}>
                      {e.score != null ? `${Math.round(e.score)}%` : '—'}
                    </td>
                    <td>
                      {e.session_id ? (
                        <button
                          onClick={() => navigate(`/admin/sessions/${e.session_id}`)}
                          style={{
                            background: 'none',
                            border: 'none',
                            cursor: 'pointer',
                            color: 'var(--accent-primary)',
                            display: 'inline-flex',
                            alignItems: 'center',
                            gap: '4px',
                            fontWeight: '600',
                            fontSize: '12px',
                          }}
                        >
                          <span className="mono-font">#{e.session_id}</span>
                          <ExternalLink size={12} />
                        </button>
                      ) : (
                        <span style={{ color: 'var(--text-tertiary)', fontSize: '12px' }}>System Engine</span>
                      )}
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
