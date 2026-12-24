// Android 알림 채널(종류별 소리·진동 설정 묶음). 한 번 만들면 설정을 바꿀 수 없어서 id에 _v1을 붙였다.
import notifee, { AndroidImportance, AndroidVisibility } from 'react-native-notify-kit';
import type { Severity } from './payload';

export const CHANNEL: Record<Severity, string> = {
  emergency: 'emergency_v1',
  warning: 'warning_v1',
  info: 'info_v1',
};

export async function createChannels() {
  await notifee.createChannel({
    id: CHANNEL.emergency,
    name: '긴급 위험 알림',
    description: '낙상 등 즉시 확인이 필요한 사건',
    importance: AndroidImportance.HIGH,
    sound: 'default',
    vibration: true,
    vibrationPattern: [300, 700, 300, 700],
    visibility: AndroidVisibility.PRIVATE,
  });
  await notifee.createChannel({ id: CHANNEL.warning, name: '주의 알림', importance: AndroidImportance.DEFAULT, sound: 'default' });
  await notifee.createChannel({ id: CHANNEL.info, name: '일반 알림', importance: AndroidImportance.LOW });
}

/** 긴급 채널을 사용자가 OS 설정에서 껐는지 확인한다. */
export async function isEmergencyChannelBlocked() {
  return notifee.isChannelBlocked(CHANNEL.emergency);
}

export function openEmergencySettings() {
  return notifee.openNotificationSettings(CHANNEL.emergency);
}
