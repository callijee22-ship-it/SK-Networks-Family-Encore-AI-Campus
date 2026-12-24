// App 최상위에서 한 번 쓰는 훅. 푸시 준비, 알림 탭 → 사건 화면 이동을 연결한다.
import { useEffect, useState } from 'react';
import { registerPushToken } from '../services/api';
import { setNavigator } from './pendingEvent';
import { getNativePush, pushUnavailableReason } from './runtime';

export type PushState =
  | { status: 'unavailable'; reason: string }
  | { status: 'starting' }
  | { status: 'ready'; token: string }
  | { status: 'denied' }
  | { status: 'error'; message: string };

export function usePushNotifications(openEvent: (eventId: string) => void, onPushReceived?: (eventId: string) => void) {
  const [state, setState] = useState<PushState>(pushUnavailableReason ? { status: 'unavailable', reason: pushUnavailableReason } : { status: 'starting' });
  const [emergencyBlocked, setEmergencyBlocked] = useState(false);

  // 알림 탭이 오면 openEvent로 사건 화면을 연다(모의 알림도 같은 길을 쓴다)
  useEffect(() => {
    setNavigator(openEvent);
    return () => setNavigator(null);
  }, [openEvent]);

  useEffect(() => {
    const push = getNativePush();
    if (!push) {
      if (!pushUnavailableReason) setState({ status: 'error', message: '푸시 모듈을 불러오지 못했습니다.' });
      return;
    }
    const stopForeground = push.startForegroundHandling(onPushReceived);
    let stopToken = () => {};
    let alive = true;
    void push.setupPush((token) => registerPushToken(token)).then(async ({ result, stop }) => {
      stopToken = stop;
      if (!alive) return stop();
      setState(result);
      if (result.status === 'ready') {
        if (__DEV__) console.log('[push] FCM 토큰(개발 확인용, 공유 금지):', result.token);
        setEmergencyBlocked(await push.isEmergencyChannelBlocked());
      }
    });
    return () => { alive = false; stopForeground(); stopToken(); };
  }, [onPushReceived]);

  const openSettings = () => { void getNativePush()?.openEmergencySettings(); };
  return { state, emergencyBlocked, openSettings };
}
