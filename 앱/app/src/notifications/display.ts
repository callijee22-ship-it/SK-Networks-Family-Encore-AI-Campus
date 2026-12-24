// 받은 푸시를 폰 알림 배너로 띄운다. 앱이 켜져 있을 때와 꺼져 있을 때 모두 이 함수를 쓴다.
import notifee, { AndroidImportance } from 'react-native-notify-kit';
import { CHANNEL, createChannels } from './channels';
import type { RiskPush } from './payload';

export async function displayRiskNotification(push: RiskPush) {
  await createChannels(); // 화면 없이 실행될 수도 있어서 여기서도 채널을 보장한다
  await notifee.displayNotification({
    id: `event-${push.eventId}`, // 같은 사건은 쌓이지 않고 교체된다
    title: push.title,
    body: push.body,
    data: { eventId: push.eventId, severity: push.severity, version: String(push.version) },
    android: {
      channelId: CHANNEL[push.severity],
      importance: push.severity === 'emergency' ? AndroidImportance.HIGH : undefined,
      timestamp: Date.parse(push.occurredAt) || Date.now(),
      showTimestamp: true,
      pressAction: { id: 'open-event', launchActivity: 'default' },
    },
  });
}
