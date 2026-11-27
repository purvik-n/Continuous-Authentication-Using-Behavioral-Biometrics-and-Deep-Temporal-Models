import { useState, useEffect, useCallback, useRef } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import { API_BASE_URL } from '../config';

export function useKioskManager() {
  const navigate = useNavigate();
  const location = useLocation();

  const [isDemoMode, setIsDemoMode] = useState<boolean>(() => {
    return localStorage.getItem('trustloop_demo_mode') === 'true';
  });
  const [isFullscreen, setIsFullscreen] = useState<boolean>(false);
  const [idleWarning, setIdleWarning] = useState<number | null>(null);
  const [isHelpOpen, setIsHelpOpen] = useState<boolean>(false);
  const [isPrivacyOpen, setIsPrivacyOpen] = useState<boolean>(false);
  const [isOffline, setIsOffline] = useState<boolean>(!navigator.onLine);

  const lastActivityRef = useRef<number>(Date.now());
  const timerRef = useRef<ReturnType<typeof setInterval> | null>(null);

  // Check demo mode status from backend on mount
  useEffect(() => {
    fetch(`${API_BASE_URL}/api/demo/status`)
      .then(res => res.json())
      .then(data => {
        if (data.demo_mode !== undefined) {
          setIsDemoMode(data.demo_mode);
          localStorage.setItem('trustloop_demo_mode', String(data.demo_mode));
        }
      })
      .catch(() => {});

    // Check offline status
    const onOnline = () => setIsOffline(false);
    const onOffline = () => setIsOffline(true);
    window.addEventListener('online', onOnline);
    window.addEventListener('offline', onOffline);

    const onFullscreenChange = () => {
      setIsFullscreen(Boolean(document.fullscreenElement));
    };
    document.addEventListener('fullscreenchange', onFullscreenChange);

    return () => {
      window.removeEventListener('online', onOnline);
      window.removeEventListener('offline', onOffline);
      document.removeEventListener('fullscreenchange', onFullscreenChange);
    };
  }, []);

  const resetToNextVisitor = useCallback(async () => {
    try {
      await fetch(`${API_BASE_URL}/api/demo/reset`, { method: 'POST' });
    } catch (e) {
      // offline fallback is safe
    }
    // Clear user session from storage
    localStorage.removeItem('trustloop_token');
    localStorage.removeItem('trustloop_role');
    localStorage.removeItem('trustloop_user_id');
    localStorage.removeItem('trustloop_session_id');
    localStorage.removeItem('trustloop_full_name');
    localStorage.removeItem('trustloop_guest_id');

    setIdleWarning(null);
    lastActivityRef.current = Date.now();

    if (location.pathname !== '/') {
      navigate('/');
    }
  }, [navigate, location.pathname]);

  // Idle tracker (60 seconds)
  useEffect(() => {
    if (!isDemoMode) {
      if (timerRef.current) clearInterval(timerRef.current);
      return;
    }

    const onUserAction = () => {
      lastActivityRef.current = Date.now();
      if (idleWarning !== null) {
        setIdleWarning(null);
      }
    };

    const onKeyDown = (e: KeyboardEvent) => {
      onUserAction();
      // 'R' or 'r' shortcut to reset (unless user is typing in an input or textarea)
      const target = e.target as HTMLElement;
      const isInput = target && (target.tagName === 'INPUT' || target.tagName === 'TEXTAREA' || target.isContentEditable);
      if ((e.key === 'r' || e.key === 'R') && !isInput && !e.ctrlKey && !e.metaKey && !e.altKey) {
        e.preventDefault();
        resetToNextVisitor();
      }
    };

    window.addEventListener('mousemove', onUserAction, { passive: true });
    window.addEventListener('mousedown', onUserAction, { passive: true });
    window.addEventListener('touchstart', onUserAction, { passive: true });
    window.addEventListener('scroll', onUserAction, { passive: true });
    window.addEventListener('keydown', onKeyDown);

    timerRef.current = setInterval(() => {
      const elapsed = Math.floor((Date.now() - lastActivityRef.current) / 1000);
      if (elapsed >= 60) {
        resetToNextVisitor();
      } else if (elapsed >= 50) {
        setIdleWarning(60 - elapsed);
      } else {
        setIdleWarning(null);
      }
    }, 1000);

    return () => {
      window.removeEventListener('mousemove', onUserAction);
      window.removeEventListener('mousedown', onUserAction);
      window.removeEventListener('touchstart', onUserAction);
      window.removeEventListener('scroll', onUserAction);
      window.removeEventListener('keydown', onKeyDown);
      if (timerRef.current) clearInterval(timerRef.current);
    };
  }, [isDemoMode, idleWarning, resetToNextVisitor]);

  const toggleFullscreen = () => {
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen().catch(() => {});
    } else {
      document.exitFullscreen().catch(() => {});
    }
  };

  return {
    isDemoMode,
    isFullscreen,
    toggleFullscreen,
    idleWarning,
    resetToNextVisitor,
    isHelpOpen,
    setIsHelpOpen,
    isPrivacyOpen,
    setIsPrivacyOpen,
    isOffline,
  };
}
