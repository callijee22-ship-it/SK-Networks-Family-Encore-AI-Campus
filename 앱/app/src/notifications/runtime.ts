// 실제 푸시 기능을 쓸 수 있는 환경인지 판단하고, 쓸 수 있을 때만 native.ts를 불러온다.
// Expo Go에는 Firebase·notifee 네이티브 코드가 없어서 불러오는 순간 앱이 멈추기 때문이다.
import Constants, { ExecutionEnvironment } from 'expo-constants';
import { Platform } from 'react-native';

type NativePush = typeof import('./native');

export const pushUnavailableReason: string | null =
  Platform.OS !== 'android' ? '지금은 Android만 지원합니다.'
  : Constants.executionEnvironment === ExecutionEnvironment.StoreClient ? 'Expo Go에서는 푸시를 받을 수 없습니다. 개발 빌드로 실행하세요.'
  : null;

let cached: NativePush | null | undefined;

export function getNativePush(): NativePush | null {
  if (cached !== undefined) return cached;
  if (pushUnavailableReason) return (cached = null);
  try {
    cached = require('./native') as NativePush;
  } catch (error) {
    console.warn('[push] 네이티브 모듈을 불러오지 못했습니다. google-services.json과 개발 빌드를 확인하세요.', error);
    cached = null;
  }
  return cached;
}
