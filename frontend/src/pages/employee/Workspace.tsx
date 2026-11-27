import React, { useState } from 'react';
import { 
  Mail, CheckSquare, Search, Send, Clock, Star, Paperclip, 
  MoreHorizontal, Plus, Reply, Archive, Trash2, Tag, CheckCircle2,
  AlertCircle, ChevronRight, CornerDownLeft, ShieldCheck, Zap,
  Key, Lock, AlertTriangle, Radio
} from 'lucide-react';
import { useEmployeeContext } from '../../contexts/EmployeeContext';
import { Card, StatusBadge, Button, Modal } from '../../components/common';
import { API_BASE_URL } from '../../config';
import { useToast } from '../../contexts/ToastContext';

interface EmailItem {
  id: string;
  sender: string;
  senderEmail: string;
  title: string;
  initials: string;
  avatarColor: string;
  subject: string;
  preview: string;
  body: string[];
  timestamp: string;
  unread: boolean;
  tag: string;
}

interface KanbanTask {
  id: string;
  title: string;
  tag: string;
  tagColor: string;
  assignee: string;
  assigneeInitials: string;
  dueDate: string;
  priority: 'High' | 'Medium' | 'Low';
}

const EMAILS: EmailItem[] = [
  {
    id: '1',
    sender: 'David Vance',
    senderEmail: 'david.vance@acmecorp.internal',
    title: 'Director of Information Security',
    initials: 'DV',
    avatarColor: 'var(--accent-primary)',
    subject: 'Q3 Enterprise Zero-Trust & Biometrics Policy Deployment',
    preview: 'Please review the updated biometric authentication policy before Friday COB...',
    body: [
      'Team,',
      'As part of our Q3 compliance audit, we are transitioning all engineering and finance workstations to continuous behavioral verification via TrustLoop.',
      'This deployment requires zero active hardware setup. Your normal typing cadences, dwell latencies, and cursor trajectory acceleration curves will dynamically establish your localized security baseline during daily tasks.',
      'Please reply directly to this thread if you encounter any unexpected session challenge prompts or hardware peripheral latency.',
      'Best regards,',
      'David Vance | Information Security Operations'
    ],
    timestamp: '10:42 AM',
    unread: true,
    tag: 'Compliance'
  },
  {
    id: '2',
    sender: 'Sarah Jenkins',
    senderEmail: 's.jenkins@acmecorp.internal',
    title: 'Lead Systems Architect',
    initials: 'SJ',
    avatarColor: '#8b5cf6',
    subject: 'Action Required: Production Database Migration Window',
    preview: 'The database schema cutover is scheduled for Saturday 02:00 UTC...',
    body: [
      'Hi everyone,',
      'The scheduled PostgreSQL cluster migration to version 16 will take place this Saturday morning between 02:00 and 04:30 UTC.',
      'All read-replicas will be placed in maintenance mode for approximately 20 minutes during the primary failover.',
      'Please ensure all pending PRs targeting main are merged before Friday 18:00 UTC.',
      'Thanks,',
      'Sarah Jenkins'
    ],
    timestamp: '09:15 AM',
    unread: true,
    tag: 'Infrastructure'
  },
  {
    id: '3',
    sender: 'Marcus Brody',
    senderEmail: 'm.brody@acmecorp.internal',
    title: 'People Operations Lead',
    initials: 'MB',
    avatarColor: 'var(--accent-trust)',
    subject: 'Annual Open Enrollment & Benefits Selection Period',
    preview: 'Open enrollment for health, dental, and 401(k) matching opens next Monday...',
    body: [
      'Hello Acme Team,',
      'A quick reminder that our annual benefits selection window opens on Monday, October 1st and closes on October 15th.',
      'You can review plan comparison matrices and schedule 1-on-1 advisor consultations through the internal HR portal.',
      'Feel free to reach out if you have any questions regarding dependent coverage changes.',
      'Warmly,',
      'Marcus Brody'
    ],
    timestamp: 'Yesterday',
    unread: false,
    tag: 'HR & Benefits'
  },
  {
    id: '4',
    sender: 'Elena Rostova',
    senderEmail: 'elena.r@acmecorp.internal',
    title: 'Senior Product Manager',
    initials: 'ER',
    avatarColor: 'var(--accent-warn)',
    subject: 'Customer Feedback Summary: Enterprise Dashboard v2',
    preview: 'Key takeaways from our UX research sessions with enterprise pilot clients...',
    body: [
      'Hi team,',
      'We wrapped up 12 customer discovery sessions this week regarding the new unified analytics console.',
      'Overall sentiment is extremely positive—specifically the transparency of risk factor breakdowns and the instantaneous session lock overlay upon credential tampering.',
      'Let’s review the detailed feedback during tomorrow’s sprint grooming.',
      'Elena'
    ],
    timestamp: 'Sep 24',
    unread: false,
    tag: 'Product'
  }
];

const INITIAL_TASKS: Record<string, KanbanTask[]> = {
  todo: [
    { id: 't1', title: 'Audit VPC ingress security groups', tag: 'SecOps', tagColor: 'var(--accent-primary)', assignee: 'Alice Smith', assigneeInitials: 'AS', dueDate: 'Tomorrow', priority: 'High' },
    { id: 't2', title: 'Implement rate-limiting for OAuth token exchange', tag: 'Backend', tagColor: '#8b5cf6', assignee: 'Bob Jones', assigneeInitials: 'BJ', dueDate: 'Oct 02', priority: 'Medium' },
    { id: 't3', title: 'Update internal compliance runbook documentation', tag: 'Documentation', tagColor: 'var(--text-tertiary)', assignee: 'Alice Smith', assigneeInitials: 'AS', dueDate: 'Oct 05', priority: 'Low' },
  ],
  in_progress: [
    { id: 't4', title: 'Deploy TrustLoop behavioral daemon to staging fleet', tag: 'Infra', tagColor: 'var(--accent-trust)', assignee: 'Alice Smith', assigneeInitials: 'AS', dueDate: 'Today', priority: 'High' },
    { id: 't5', title: 'Refactor feature extractor windowing buffer', tag: 'ML Ops', tagColor: 'var(--accent-warn)', assignee: 'Bob Jones', assigneeInitials: 'BJ', dueDate: 'Friday', priority: 'Medium' },
  ],
  done: [
    { id: 't6', title: 'Migrate user password hashes to argon2/bcrypt', tag: 'Security', tagColor: 'var(--accent-trust)', assignee: 'Alice Smith', assigneeInitials: 'AS', dueDate: 'Completed', priority: 'High' },
    { id: 't7', title: 'Setup telemetry pipeline for anomaly contribution telemetry', tag: 'Analytics', tagColor: 'var(--accent-primary)', assignee: 'Alice Smith', assigneeInitials: 'AS', dueDate: 'Completed', priority: 'Medium' },
  ]
};

export default function Workspace() {
  const { 
    trustScore, isEnrolled, isLocked, isImpostor, setIsImpostor, 
    alerts, handleReauth 
  } = useEmployeeContext();
  const { success, error: toastError } = useToast();

  const [activeView, setActiveView] = useState<'email' | 'kanban'>('email');
  const [selectedEmailId, setSelectedEmailId] = useState<string>('1');
  const [replyText, setReplyText] = useState('');
  const [replySentSuccess, setReplySentSuccess] = useState(false);
  
  const [kanbanTasks, setKanbanTasks] = useState(INITIAL_TASKS);
  const [newTaskTitle, setNewTaskTitle] = useState('');
  const [addingToColumn, setAddingToColumn] = useState<string | null>(null);

  // Step-up verification state
  const [stepUpOpen, setStepUpOpen] = useState(false);
  const [stepUpPassword, setStepUpPassword] = useState('');
  const [stepUpLoading, setStepUpLoading] = useState(false);

  const selectedEmail = EMAILS.find(e => e.id === selectedEmailId) || EMAILS[0];

  const handleSendReply = (e: React.FormEvent) => {
    e.preventDefault();
    if (!replyText.trim()) return;
    setReplySentSuccess(true);
    setReplyText('');
    setTimeout(() => setReplySentSuccess(false), 3500);
  };

  const handleAddTask = (columnKey: string) => {
    if (!newTaskTitle.trim()) return;
    const newTask: KanbanTask = {
      id: `t_${Date.now()}`,
      title: newTaskTitle.trim(),
      tag: 'Task',
      tagColor: 'var(--accent-primary)',
      assignee: 'Alice Smith',
      assigneeInitials: 'AS',
      dueDate: 'Next Week',
      priority: 'Medium'
    };
    setKanbanTasks(prev => ({
      ...prev,
      [columnKey]: [newTask, ...prev[columnKey]]
    }));
    setNewTaskTitle('');
    setAddingToColumn(null);
  };

  const handleVerifyStepUp = async (e: React.FormEvent) => {
    e.preventDefault();
    setStepUpLoading(true);
    try {
      const token = localStorage.getItem('trustloop_token') || '';
      const res = await fetch(`${API_BASE_URL}/api/employee/stepup`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({ password: stepUpPassword })
      });
      if (!res.ok) throw new Error('Incorrect verification password');
      handleReauth();
      setStepUpOpen(false);
      setStepUpPassword('');
      success('Step-Up Verified', 'Identity confirmed. Session returned to MONITOR state.');
    } catch (err: any) {
      toastError('Verification Failed', err.message);
    } finally {
      setStepUpLoading(false);
    }
  };

  const currentScore = Math.round(trustScore);
  const stateVariant = isLocked ? 'LOCK' : (currentScore < 75 ? 'STEP-UP' : 'MONITOR');
  const stateColor = isLocked ? 'var(--accent-danger)' : (currentScore < 75 ? 'var(--accent-warn)' : 'var(--accent-trust)');

  return (
    <div style={{ maxWidth: '1440px', margin: '0 auto', height: 'calc(100vh - 108px)', display: 'flex', flexDirection: 'column' }}>
      
      {/* Top Live Trust & Security Gauge Banner */}
      <div
        className="card"
        style={{
          padding: '16px 20px',
          marginBottom: '16px',
          backgroundColor: 'var(--bg-surface)',
          border: '1px solid var(--border-subtle)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          flexWrap: 'wrap',
          gap: '16px',
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', gap: '16px', flex: 1, minWidth: '320px' }}>
          {/* Trust Score Gauge Indicator */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
            <div
              style={{
                width: '44px',
                height: '44px',
                borderRadius: '12px',
                backgroundColor: 'var(--bg-elevated)',
                border: `1px solid ${stateColor}`,
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                color: stateColor,
                boxShadow: `0 0 16px ${stateColor}33`,
              }}
            >
              <ShieldCheck size={24} />
            </div>
            <div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                <span className="display-font mono-font" style={{ fontSize: '20px', fontWeight: '700', color: stateColor }}>
                  {currentScore}%
                </span>
                <StatusBadge status={stateVariant} size="sm" />
              </div>
              <div style={{ fontSize: '11px', color: 'var(--text-tertiary)', textTransform: 'uppercase', letterSpacing: '0.04em' }}>
                Continuous Biometric Fidelity
              </div>
            </div>
          </div>

          {/* Continuous Gauge Bar */}
          <div style={{ flex: 1, maxWidth: '280px', display: 'flex', flexDirection: 'column', gap: '4px' }}>
            <div style={{ height: '6px', backgroundColor: 'var(--bg-elevated)', borderRadius: '3px', overflow: 'hidden' }}>
              <div
                style={{
                  height: '100%',
                  width: `${Math.max(4, currentScore)}%`,
                  backgroundColor: stateColor,
                  boxShadow: `0 0 10px ${stateColor}`,
                  transition: 'width 0.4s ease-out, background-color 0.3s',
                }}
              />
            </div>
            <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '10px', color: 'var(--text-tertiary)' }}>
              <span>LOCK (50%)</span>
              <span>STEP-UP (75%)</span>
              <span>MONITOR (100%)</span>
            </div>
          </div>
        </div>

        {/* Impostor Simulator Toggle & Step-Up Trigger */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
          {stateVariant === 'STEP-UP' && (
            <Button
              variant="danger"
              size="sm"
              iconLeft={<Key size={14} />}
              onClick={() => setStepUpOpen(true)}
            >
              Resolve Step-Up Challenge
            </Button>
          )}

          <Button
            variant={isImpostor ? 'danger' : 'outline'}
            size="sm"
            iconLeft={<Zap size={14} />}
            onClick={() => setIsImpostor(!isImpostor)}
            title="Inject anomalous typing cadence & erratic mouse velocity"
          >
            {isImpostor ? 'Impostor Drift Active' : 'Test Impostor Simulation'}
          </Button>

          {/* View Switcher Toggle */}
          <div style={{ display: 'flex', backgroundColor: 'var(--bg-elevated)', borderRadius: 'var(--radius-sm)', padding: '3px', border: '1px solid var(--border-subtle)' }}>
            <button
              type="button"
              onClick={() => setActiveView('email')}
              style={{
                padding: '6px 12px',
                borderRadius: '6px',
                border: 'none',
                cursor: 'pointer',
                backgroundColor: activeView === 'email' ? 'var(--bg-surface)' : 'transparent',
                color: activeView === 'email' ? 'var(--text-primary)' : 'var(--text-secondary)',
                fontWeight: activeView === 'email' ? '600' : '500',
                fontSize: '12px',
                display: 'flex',
                alignItems: 'center',
                gap: '6px',
                transition: 'all 0.15s',
              }}
            >
              <Mail size={14} /> Corporate Mail
            </button>
            <button
              type="button"
              onClick={() => setActiveView('kanban')}
              style={{
                padding: '6px 12px',
                borderRadius: '6px',
                border: 'none',
                cursor: 'pointer',
                backgroundColor: activeView === 'kanban' ? 'var(--bg-surface)' : 'transparent',
                color: activeView === 'kanban' ? 'var(--text-primary)' : 'var(--text-secondary)',
                fontWeight: activeView === 'kanban' ? '600' : '500',
                fontSize: '12px',
                display: 'flex',
                alignItems: 'center',
                gap: '6px',
                transition: 'all 0.15s',
              }}
            >
              <CheckSquare size={14} /> Sprint Kanban
            </button>
          </div>
        </div>
      </div>

      {/* EMAIL CLIENT VIEW */}
      {activeView === 'email' && (
        <div className="card" style={{ flex: 1, padding: 0, display: 'grid', gridTemplateColumns: '360px 1fr', overflow: 'hidden', minHeight: 0 }}>
          
          {/* Left Pane: Inbox List */}
          <div style={{ borderRight: '1px solid var(--border-subtle)', display: 'flex', flexDirection: 'column', backgroundColor: 'var(--bg-surface)', overflow: 'hidden' }}>
            
            {/* Search Header */}
            <div style={{ padding: '12px 16px', borderBottom: '1px solid var(--border-subtle)', display: 'flex', alignItems: 'center', gap: '8px', backgroundColor: 'var(--bg-elevated)' }}>
              <Search size={15} color="var(--text-tertiary)" />
              <input
                type="text"
                placeholder="Search mail or topics..."
                style={{ border: 'none', background: 'transparent', outline: 'none', fontSize: '13px', width: '100%', color: 'var(--text-primary)' }}
              />
            </div>

            {/* Email Items List */}
            <div style={{ flex: 1, overflowY: 'auto' }}>
              {EMAILS.map((email) => {
                const isSelected = email.id === selectedEmailId;
                return (
                  <div
                    key={email.id}
                    onClick={() => setSelectedEmailId(email.id)}
                    style={{
                      padding: '14px 16px',
                      borderBottom: '1px solid var(--border-subtle)',
                      cursor: 'pointer',
                      backgroundColor: isSelected ? 'var(--accent-primary-subtle)' : 'transparent',
                      borderLeft: isSelected ? '3px solid var(--accent-primary)' : '3px solid transparent',
                      transition: 'background-color 0.15s',
                    }}
                    onMouseEnter={(e) => {
                      if (!isSelected) e.currentTarget.style.backgroundColor = 'var(--bg-elevated)';
                    }}
                    onMouseLeave={(e) => {
                      if (!isSelected) e.currentTarget.style.backgroundColor = 'transparent';
                    }}
                  >
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '4px' }}>
                      <span style={{ fontWeight: email.unread ? '700' : '600', fontSize: '13px', color: 'var(--text-primary)' }}>
                        {email.sender}
                      </span>
                      <span className="mono-font" style={{ fontSize: '11px', color: 'var(--text-tertiary)' }}>
                        {email.timestamp}
                      </span>
                    </div>

                    <div style={{ fontSize: '13px', fontWeight: email.unread ? '600' : '500', color: isSelected ? 'var(--accent-primary)' : 'var(--text-primary)', marginBottom: '4px', whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' }}>
                      {email.subject}
                    </div>

                    <div style={{ fontSize: '12px', color: 'var(--text-secondary)', whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis', lineHeight: '1.4' }}>
                      {email.preview}
                    </div>
                  </div>
                );
              })}
            </div>
          </div>

          {/* Right Pane: Email Detail & Typing Capture Area */}
          <div style={{ display: 'flex', flexDirection: 'column', backgroundColor: 'var(--bg-surface)', overflow: 'hidden' }}>
            
            {/* Header */}
            <div style={{ padding: '16px 24px', borderBottom: '1px solid var(--border-subtle)', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                <div
                  style={{
                    width: '36px',
                    height: '36px',
                    borderRadius: '50%',
                    backgroundColor: 'var(--accent-primary-subtle)',
                    border: '1px solid var(--accent-primary-border)',
                    color: 'var(--accent-primary)',
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    fontWeight: '700',
                    fontSize: '13px',
                  }}
                >
                  {selectedEmail.initials}
                </div>
                <div>
                  <div style={{ fontWeight: '600', fontSize: '14px', color: 'var(--text-primary)' }}>
                    {selectedEmail.sender}
                  </div>
                  <div style={{ fontSize: '12px', color: 'var(--text-secondary)' }}>
                    {selectedEmail.senderEmail} • {selectedEmail.title}
                  </div>
                </div>
              </div>

              <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                <StatusBadge status="INFO" label={selectedEmail.tag} size="sm" />
              </div>
            </div>

            {/* Email Body & Live Typing Capture Box */}
            <div style={{ flex: 1, padding: '24px', overflowY: 'auto', display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
              <div>
                <h2 className="display-font" style={{ fontSize: '18px', fontWeight: '700', marginBottom: '16px', color: 'var(--text-primary)' }}>
                  {selectedEmail.subject}
                </h2>
                <div style={{ display: 'flex', flexDirection: 'column', gap: '12px', color: 'var(--text-secondary)', fontSize: '13px', lineHeight: '1.6' }}>
                  {selectedEmail.body.map((p, idx) => (
                    <p key={idx}>{p}</p>
                  ))}
                </div>
              </div>

              {/* Interactive Biometric Capture Typing Area */}
              <div style={{ marginTop: '24px', borderTop: '1px solid var(--border-subtle)', paddingTop: '16px' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
                  <span style={{ fontSize: '13px', fontWeight: '600', color: 'var(--text-primary)', display: 'flex', alignItems: 'center', gap: '6px' }}>
                    <Reply size={15} color="var(--accent-primary)" />
                    Draft Reply (Streams Live Biometric Cadence)
                  </span>
                  <span style={{ fontSize: '11px', color: 'var(--text-tertiary)' }}>
                    Passive hold & flight timing active
                  </span>
                </div>

                <form onSubmit={handleSendReply}>
                  <textarea
                    className="input-field"
                    value={replyText}
                    onChange={(e) => setReplyText(e.target.value)}
                    placeholder={`Type your reply to ${selectedEmail.sender}... Natural keypress hold latencies and flight transitions stream to the TrustLoop engine.`}
                    style={{ minHeight: '90px', width: '100%', resize: 'vertical', fontSize: '13px', marginBottom: '12px', lineHeight: '1.5' }}
                    required
                  />

                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <div style={{ display: 'flex', gap: '8px', color: 'var(--text-tertiary)', fontSize: '12px' }}>
                      <span style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
                        <Radio size={13} color="var(--accent-trust)" className="animate-pulse-dot" />
                        Continuous Biometric Stream
                      </span>
                    </div>

                    <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                      {replySentSuccess && (
                        <span style={{ color: 'var(--accent-trust)', fontSize: '12px', fontWeight: '600', display: 'flex', alignItems: 'center', gap: '4px' }}>
                          <CheckCircle2 size={14} /> Reply Sent & Cadence Verified
                        </span>
                      )}
                      <Button type="submit" variant="primary" size="sm" iconRight={<Send size={13} />}>
                        Send Reply
                      </Button>
                    </div>
                  </div>
                </form>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* KANBAN BOARD VIEW */}
      {activeView === 'kanban' && (
        <div style={{ flex: 1, display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '16px', overflowY: 'auto', minHeight: 0 }}>
          {[
            { key: 'todo', title: 'To Do', color: 'var(--text-secondary)' },
            { key: 'in_progress', title: 'In Progress', color: 'var(--accent-primary)' },
            { key: 'done', title: 'Done', color: 'var(--accent-trust)' },
          ].map((col) => {
            const tasks = kanbanTasks[col.key] || [];
            return (
              <div
                key={col.key}
                style={{
                  backgroundColor: 'var(--bg-surface)',
                  borderRadius: 'var(--radius-md)',
                  padding: '16px',
                  display: 'flex',
                  flexDirection: 'column',
                  border: '1px solid var(--border-subtle)',
                }}
              >
                {/* Column Header */}
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '14px' }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                    <span style={{ width: '8px', height: '8px', borderRadius: '50%', backgroundColor: col.color }} />
                    <span style={{ fontWeight: '600', fontSize: '14px', color: 'var(--text-primary)' }}>{col.title}</span>
                    <span style={{ backgroundColor: 'var(--bg-elevated)', padding: '2px 8px', borderRadius: '10px', fontSize: '11px', color: 'var(--text-tertiary)', border: '1px solid var(--border-subtle)' }}>
                      {tasks.length}
                    </span>
                  </div>

                  <button
                    type="button"
                    onClick={() => setAddingToColumn(addingToColumn === col.key ? null : col.key)}
                    style={{ background: 'none', border: 'none', cursor: 'pointer', padding: '4px', color: 'var(--text-secondary)' }}
                    title="Add task"
                  >
                    <Plus size={16} />
                  </button>
                </div>

                {/* Add Task Input */}
                {addingToColumn === col.key && (
                  <div style={{ marginBottom: '12px', padding: '10px', backgroundColor: 'var(--bg-elevated)', borderRadius: '8px', border: '1px solid var(--border-subtle)' }}>
                    <input
                      type="text"
                      className="input-field"
                      value={newTaskTitle}
                      onChange={(e) => setNewTaskTitle(e.target.value)}
                      placeholder="Task description (typing captures biometrics)..."
                      style={{ fontSize: '13px', marginBottom: '8px' }}
                      autoFocus
                    />
                    <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '6px' }}>
                      <Button size="sm" variant="outline" onClick={() => { setAddingToColumn(null); setNewTaskTitle(''); }}>
                        Cancel
                      </Button>
                      <Button size="sm" variant="primary" onClick={() => handleAddTask(col.key)}>
                        Add Task
                      </Button>
                    </div>
                  </div>
                )}

                {/* Task Cards */}
                <div style={{ display: 'flex', flexDirection: 'column', gap: '10px', overflowY: 'auto', flex: 1 }}>
                  {tasks.map((task) => (
                    <div
                      key={task.id}
                      className="card"
                      style={{
                        padding: '14px',
                        cursor: 'pointer',
                        backgroundColor: 'var(--bg-elevated)',
                        border: '1px solid var(--border-subtle)',
                        boxShadow: 'var(--shadow-sm)',
                      }}
                    >
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                        <span style={{ fontSize: '11px', fontWeight: '600', backgroundColor: 'var(--accent-primary-subtle)', color: 'var(--accent-primary)', padding: '2px 6px', borderRadius: '4px' }}>
                          {task.tag}
                        </span>
                        <span style={{ fontSize: '11px', color: task.priority === 'High' ? 'var(--accent-danger)' : 'var(--text-tertiary)', fontWeight: task.priority === 'High' ? '600' : 'normal' }}>
                          {task.priority} Priority
                        </span>
                      </div>

                      <div style={{ fontSize: '13px', fontWeight: '600', color: 'var(--text-primary)', marginBottom: '12px', lineHeight: '1.4' }}>
                        {task.title}
                      </div>

                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderTop: '1px solid var(--border-subtle)', paddingTop: '10px', fontSize: '11px', color: 'var(--text-tertiary)' }}>
                        <span>{task.assignee}</span>
                        <span style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
                          <Clock size={12} /> {task.dueDate}
                        </span>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            );
          })}
        </div>
      )}

      {/* STEP-UP Re-Authentication Challenge Modal */}
      <Modal
        isOpen={stepUpOpen}
        onClose={() => setStepUpOpen(false)}
        title="Step-Up Identity Verification Required"
        subtitle="Your behavioral trust score dipped into the STEP-UP caution tier. Verify your account password to confirm authorized operation."
      >
        <form onSubmit={handleVerifyStepUp} style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
          <div
            style={{
              padding: '12px 14px',
              borderRadius: 'var(--radius-sm)',
              backgroundColor: 'var(--accent-warn-subtle)',
              border: '1px solid var(--accent-warn-border)',
              color: 'var(--accent-warn)',
              fontSize: '12px',
              display: 'flex',
              alignItems: 'center',
              gap: '8px',
            }}
          >
            <AlertTriangle size={16} style={{ flexShrink: 0 }} />
            <span>Graduated Defense: Re-verifying identity restores continuous trust score to 100%.</span>
          </div>

          <div>
            <label style={{ display: 'block', marginBottom: '6px', fontSize: '13px', color: 'var(--text-secondary)' }}>
              Account Password
            </label>
            <input
              type="password"
              className="input-field"
              value={stepUpPassword}
              onChange={(e) => setStepUpPassword(e.target.value)}
              placeholder="Enter your account password"
              required
              autoFocus
            />
          </div>

          <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px', marginTop: '8px' }}>
            <Button type="button" variant="outline" onClick={() => setStepUpOpen(false)}>
              Dismiss
            </Button>
            <Button type="submit" variant="primary" loading={stepUpLoading}>
              Verify & Clear Challenge
            </Button>
          </div>
        </form>
      </Modal>
    </div>
  );
}
