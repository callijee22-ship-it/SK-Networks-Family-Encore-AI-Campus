// 웹 미리보기에서는 실제 푸시가 없다. 모의 알림 버튼으로 같은 진입 흐름을 시험한다.
type NativePush = typeof import('./native');
export const pushUnavailableReason: string | null = '웹 미리보기에서는 실제 푸시를 받을 수 없습니다.';
export function getNativePush(): NativePush | null { return null; }
