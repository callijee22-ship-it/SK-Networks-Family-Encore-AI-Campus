export type CareEvent = { id: string; title: string; location: string; occurredAt: string; severity: string; description: string; observation: string; replay: string; modelVersion: string };
export type FeedbackLabel = '위험' | '오탐' | '판단 불가';
export type Receipt = { requestId: string; eventId: string; label: FeedbackLabel; receivedAt: string; mode: string };
// Android uses `adb reverse tcp:4100 tcp:4100` to reach the host's loopback API.
export const API_URL = (process.env.EXPO_PUBLIC_API_URL || 'http://127.0.0.1:4100').replace(/\/$/, '');
async function request<T>(path: string, body?: unknown): Promise<T> {
  const controller = new AbortController(); const timer = setTimeout(() => controller.abort(), 8000);
  try {
    const response = await fetch(`${API_URL}${path}`, { signal: controller.signal, ...(body ? { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) } : {}) });
    const data = await response.json(); if (!response.ok) throw new Error(data.error || `서버 오류 ${response.status}`); return data;
  } catch (error) { if (error instanceof Error && error.name === 'AbortError') throw new Error('응답 시간이 초과됐습니다. 로컬 API 실행 상태를 확인하세요.'); throw error; }
  finally { clearTimeout(timer); }
}
export const loadEvents = () => request<{ events: CareEvent[] }>('/events');
export const loadEvent = (id: string) => request<CareEvent>(`/events/${encodeURIComponent(id)}`);
export const prepareDemo = () => request<CareEvent>('/dev/prepare-demo', {});
export const sendFeedback = (eventId: string, label: FeedbackLabel, requestId: string) => request<Receipt>('/feedback', { eventId, label, requestId });
// 폰의 FCM 토큰(알림 받는 주소)을 서버에 등록한다. 공식 경로는 계정 서버와 확정 전이라 모의 API 경로를 쓴다.
export const registerPushToken = (token: string) => request<{ registered: boolean }>('/devices/push-token', { token, platform: 'android' });
