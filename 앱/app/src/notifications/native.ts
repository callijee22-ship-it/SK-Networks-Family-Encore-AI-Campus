// 실제 푸시 처리(Android 개발 빌드 전용). Expo Go·웹에서는 불러오지 않는다(runtime.ts 참고).
import notifee, { AuthorizationStatus, EventType } from 'react-native-notify-kit';
import { getMessaging, getToken, onMessage, onTokenRefresh, setBackgroundMessageHandler } from '@react-native-firebase/messaging';
import { createChannels, isEmergencyChannelBlocked } from './channels';
import { displayRiskNotification } from './display';
import { parsePush } from './payload';
import { openEventOnce, savePendingEvent } from './pendingEvent';

/** index.ts에서 앱 시작 전에 한 번 부른다. 앱이 꺼져 있거나 뒤에 있을 때 받는 곳. */
export function registerBackgroundHandlers() {
  setBackgroundMessageHandler(getMessaging(), async (message) => {
    const push = parsePush(message.data);
    if (push) await displayRiskNotification(push);
  });
  notifee.onBackgroundEvent(async ({ type, detail }) => {
    const eventId = detail.notification?.data?.eventId;
    if (type === EventType.PRESS && typeof eventId === 'string') savePendingEvent(eventId);
  });
}

export type PushSetupResult =
  | { status: 'ready'; token: string }
  | { status: 'denied' }
  | { status: 'error'; message: string };

/** 권한 요청 → 채널 생성 → 토큰 받기 → 서버 등록. 토큰이 바뀌면 다시 등록한다. */
export async function setupPush(register: (token: string) => Promise<unknown>): Promise<{ result: PushSetupResult; stop: () => void }> {
  try {
    await createChannels();
    const settings = await notifee.requestPermission();
    if (settings.authorizationStatus === AuthorizationStatus.DENIED) return { result: { status: 'denied' }, stop: () => {} };
    const messaging = getMessaging();
    const token = await getToken(messaging);
    await register(token);
    const stop = onTokenRefresh(messaging, (next) => { void register(next); });
    return { result: { status: 'ready', token }, stop };
  } catch (error) {
    return { result: { status: 'error', message: error instanceof Error ? error.message : String(error) }, stop: () => {} };
  }
}

/** 앱이 켜져 있을 때: 푸시 수신 → 배너 표시, 알림 탭 → 사건 화면. 해제 함수를 돌려준다. */
export function startForegroundHandling(onPushReceived?: (eventId: string) => void) {
  const stopMessage = onMessage(getMessaging(), async (message) => {
    const push = parsePush(message.data);
    if (!push) return;
    await displayRiskNotification(push); // 보던 화면은 그대로 두고 배너만 띄운다
    onPushReceived?.(push.eventId);
  });
  const stopEvents = notifee.onForegroundEvent(({ type, detail }) => {
    if (type !== EventType.PRESS) return;
    const n = detail.notification;
    const eventId = n?.data?.eventId;
    if (typeof eventId === 'string') openEventOnce(n?.id ?? eventId, eventId);
  });
  // 알림을 눌러 앱이 새로 켜진 경우(한 번만 꺼내진다)
  void notifee.getInitialNotification().then((initial) => {
    const n = initial?.notification;
    const eventId = n?.data?.eventId;
    if (typeof eventId === 'string') openEventOnce(n?.id ?? eventId, eventId);
  });
  return () => { stopMessage(); stopEvents(); };
}

export { isEmergencyChannelBlocked };
export { openEmergencySettings } from './channels';
