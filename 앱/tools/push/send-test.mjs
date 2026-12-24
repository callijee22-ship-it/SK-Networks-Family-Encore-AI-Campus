// 개발용 테스트 푸시 1건 발송 (data-only, Android 높은 우선순위)
// 준비: 이 폴더에서 npm install
// 실행(PowerShell):
//   $env:GOOGLE_APPLICATION_CREDENTIALS="C:\keys\service-account.json"
//   node send-test.mjs <FCM토큰> [eventId] [severity]
// 서비스 계정 JSON(비밀 키)은 저장소 밖에 두고 절대 커밋하지 않는다.
import { initializeApp, applicationDefault } from 'firebase-admin/app';
import { getMessaging } from 'firebase-admin/messaging';

const [token, eventId = 'demo-001', severity = 'emergency'] = process.argv.slice(2);
if (!token) { console.error('사용법: node send-test.mjs <FCM토큰> [eventId] [emergency|warning|info]'); process.exit(1); }
if (!process.env.GOOGLE_APPLICATION_CREDENTIALS) { console.error('GOOGLE_APPLICATION_CREDENTIALS에 서비스 계정 JSON 경로를 넣어 주세요.'); process.exit(1); }

initializeApp({ credential: applicationDefault() });
const now = new Date().toISOString();
try {
  const id = await getMessaging().send({
    token,
    data: { type: 'risk_event', eventId, severity, occurredAt: now, title: '거실에서 낙상 의심', body: '지금 확인해 주세요', version: '1', sentAt: now },
    android: { priority: 'high', ttl: 10 * 60 * 1000, collapseKey: eventId },
  });
  console.log('FCM 접수 완료(폰 수신과는 별개):', id);
} catch (error) {
  console.error('발송 실패:', error.code ?? '', error.message);
  process.exit(1);
}
