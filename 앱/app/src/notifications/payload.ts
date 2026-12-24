// 푸시 메시지 안의 내용물(data)을 검사해서 앱이 쓰는 모양으로 바꾼다.
// 필드 이름은 스키마 담당(8.1)과 확정 전까지 제안안이다. 바뀌면 이 파일만 고친다.
export type Severity = 'emergency' | 'warning' | 'info';
export type RiskPush = {
  type: string;
  eventId: string;
  severity: Severity;
  occurredAt: string;
  title: string;
  body: string;
  version: number;
};

const EVENT_ID = /^[A-Za-z0-9_-]{1,64}$/;
const SEVERITIES: Severity[] = ['emergency', 'warning', 'info'];

/** 사건 번호가 안전한 모양인지 확인한다. 알림 속 임의 주소로 이동하지 않기 위함. */
export function isValidEventId(value: unknown): value is string {
  return typeof value === 'string' && EVENT_ID.test(value);
}

/** FCM data(모든 값이 문자열)를 검사한다. 형식이 틀리면 null을 돌려주고 알림을 띄우지 않는다. */
export function parsePush(data?: Record<string, unknown> | null): RiskPush | null {
  if (!data) return null;
  const text = (key: string) => (typeof data[key] === 'string' ? (data[key] as string) : '');
  const eventId = text('eventId');
  const severity = text('severity') as Severity;
  if (!isValidEventId(eventId) || !SEVERITIES.includes(severity)) return null;
  return {
    type: text('type') || 'risk_event',
    eventId,
    severity,
    occurredAt: text('occurredAt'),
    title: text('title') || '위험 상황 알림',
    body: text('body') || '앱에서 확인해 주세요',
    version: Number(text('version')) || 1,
  };
}
