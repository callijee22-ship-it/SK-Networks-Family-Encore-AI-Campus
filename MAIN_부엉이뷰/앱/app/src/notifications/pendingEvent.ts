// 알림을 누른 순간 화면 이동 준비가 안 됐을 수 있다(앱이 막 켜지는 중 등).
// 그때 들어온 사건 번호를 잠시 맡아 두었다가, 화면 쪽이 준비되면 넘겨준다.
import { isValidEventId } from './payload';

let pending: string | null = null;
let navigate: ((eventId: string) => void) | null = null;
const handled = new Set<string>();

function flush() {
  if (!pending || !navigate) return;
  const eventId = pending;
  pending = null;
  navigate(eventId);
}

/** 화면 쪽이 "이 함수로 사건 화면을 열어"라고 등록한다. 해제할 때는 null. */
export function setNavigator(fn: ((eventId: string) => void) | null) {
  navigate = fn;
  flush();
}

/** 알림 탭으로 들어온 사건 번호를 맡긴다. */
export function savePendingEvent(eventId: string) {
  if (!isValidEventId(eventId)) return;
  pending = eventId;
  flush();
}

/** 같은 탭이 두 경로(PRESS, 초기 알림)로 두 번 들어와도 한 번만 연다. key는 알림 id. */
export function openEventOnce(key: string, eventId: string) {
  if (handled.has(key)) return;
  handled.add(key);
  savePendingEvent(eventId);
}

/** 시험용: 상태 초기화 */
export function resetPendingForTest() {
  pending = null;
  navigate = null;
  handled.clear();
}
