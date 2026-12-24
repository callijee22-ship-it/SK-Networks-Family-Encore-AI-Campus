import React, { useCallback, useEffect, useRef, useState } from 'react';
import { ActivityIndicator, Pressable, SafeAreaView, ScrollView, type ScrollViewInstance, StyleSheet, Switch, Text, View } from 'react-native';
import { StatusBar } from 'expo-status-bar';
import { API_URL, CareEvent, FeedbackLabel, Receipt, loadEvent, loadEvents, prepareDemo, sendFeedback } from './src/services/api';
import { savePendingEvent } from './src/notifications/pendingEvent';
import { PushState, usePushNotifications } from './src/notifications/usePushNotifications';

// 화면 흐름(기획서 시안 3): 알림 탭 → 사건 상세(요약 → 3D 모델링 뷰·원본 20초 → 피드백).
// 사건 목록은 다른 기록을 보는 보조 화면이다. 119 신고는 이 화면에 넣지 않는다(2026-12-17 결정).

const C = { bg: '#F1E5F6', card: '#FFFFFF', ink: '#28304B', sub: '#4F5870', accent: '#48578F', accentSoft: '#ABABDC', view: '#B7D3F4', cream: '#FFF3D6', pink: '#F1CFED', line: '#E2DCEB', urgentBg: '#FBE3DC', urgentInk: '#9C3A22' };
type ViewMode = '3d' | 'original';

function formatTime(iso: string) {
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return iso;
  return `${d.getMonth() + 1}월 ${d.getDate()}일 ${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`;
}

function pushStatusText(state: PushState) {
  switch (state.status) {
    case 'ready': return '푸시 준비됨 (토큰 등록 완료)';
    case 'starting': return '푸시 준비 중…';
    case 'denied': return '알림 권한이 꺼져 있어요';
    case 'error': return `푸시 준비 실패: ${state.message}`;
    default: return `실제 푸시 없음: ${state.reason}`;
  }
}

export default function App() {
  const [events, setEvents] = useState<CareEvent[]>([]);
  const [selected, setSelected] = useState<CareEvent | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [openError, setOpenError] = useState<{ eventId: string; message: string } | null>(null);
  const [viewMode, setViewMode] = useState<ViewMode>('3d');
  const [label, setLabel] = useState<FeedbackLabel | null>(null);
  const [receipt, setReceipt] = useState<Receipt | null>(null);
  const [sending, setSending] = useState(false);
  const [failSend, setFailSend] = useState(false);
  const [feedbackError, setFeedbackError] = useState('');
  const [newPushNotice, setNewPushNotice] = useState('');
  const pending = useRef<{ eventId: string; label: FeedbackLabel; id: string } | null>(null);
  const scrollRef = useRef<ScrollViewInstance>(null);

  const refresh = useCallback(async () => {
    setLoading(true); setError('');
    try { const result = await loadEvents(); setEvents(result.events); }
    catch { setError('사건 목록을 불러오지 못했어요. 개발용 API(npm run mock)가 켜져 있는지 확인하세요.'); }
    finally { setLoading(false); }
  }, []);
  useEffect(() => { void refresh(); }, [refresh]);

  function showEvent(event: CareEvent) {
    setSelected(event); setViewMode('3d'); setLabel(null); setReceipt(null); setFeedbackError(''); setOpenError(null); pending.current = null;
    scrollRef.current?.scrollTo({ y: 0, animated: false });
  }

  // 알림 탭(실제 푸시·모의 알림 모두)이 이 함수로 들어온다. 알림 내용을 믿지 않고 사건 번호로 다시 조회한다.
  const openEvent = useCallback(async (eventId: string) => {
    setOpenError(null);
    try { showEvent(await loadEvent(eventId)); }
    catch (e) { setSelected(null); setOpenError({ eventId, message: e instanceof Error ? e.message : '사건 정보를 불러오지 못했어요.' }); }
  }, []);
  const onPushReceived = useCallback(() => { setNewPushNotice('새 알림이 도착했어요. 위쪽 알림을 눌러 확인하세요.'); void refresh(); }, [refresh]);
  const push = usePushNotifications(openEvent, onPushReceived);

  async function submit() {
    if (!selected || !label || sending || receipt) return;
    setSending(true); setFeedbackError('');
    if (!pending.current || pending.current.eventId !== selected.id || pending.current.label !== label) pending.current = { eventId: selected.id, label, id: `fb-${Date.now()}-${Math.random().toString(36).slice(2, 10)}` };
    try {
      if (failSend) throw new Error('전송 실패 시험입니다. 시험 스위치를 끄고 다시 보내세요.');
      setReceipt(await sendFeedback(selected.id, label, pending.current.id));
    } catch (e) { setFeedbackError(e instanceof Error ? e.message : '접수되지 않았어요. 다시 시도하세요.'); }
    finally { setSending(false); }
  }

  const urgent = (sev: string) => sev === '긴급';
  const replayReady = selected?.replay === '모의 자료 준비됨';
  const observed = selected?.observation !== '부족';

  return <SafeAreaView style={s.safe}><StatusBar style="dark" /><ScrollView ref={scrollRef} contentContainerStyle={s.page}>
    <View style={s.top}><Text style={s.brand}>뷰엉이</Text><Text style={s.tag}>보호자 앱 · 개발 버전</Text></View>

    {push.emergencyBlocked && <View accessibilityRole="alert" style={[s.notice, { backgroundColor: C.urgentBg }]}>
      <Text style={s.noticeTitle}>긴급 알림이 꺼져 있어요</Text>
      <Text style={s.body}>휴대폰 설정에서 긴급 알림을 꺼 두면 위험 상황을 놓칠 수 있어요.</Text>
      <Pressable accessibilityRole="button" onPress={push.openSettings} style={s.primary}><Text style={s.white}>알림 설정 열기</Text></Pressable>
    </View>}
    {push.state.status === 'denied' && <View accessibilityRole="alert" style={[s.notice, { backgroundColor: C.urgentBg }]}>
      <Text style={s.noticeTitle}>알림 권한이 필요해요</Text>
      <Text style={s.body}>휴대폰 설정 → 앱 → 뷰엉이 → 알림에서 허용해 주세요.</Text>
    </View>}
    {!!newPushNotice && <Pressable accessibilityRole="button" onPress={() => setNewPushNotice('')} style={[s.notice, { backgroundColor: C.pink }]}><Text style={s.body}>{newPushNotice}</Text></Pressable>}
    {!!openError && <View accessibilityRole="alert" style={[s.notice, { backgroundColor: C.urgentBg }]}>
      <Text style={s.noticeTitle}>알림의 사건을 열지 못했어요</Text>
      <Text style={s.body}>{openError.message}</Text>
      <Pressable accessibilityRole="button" onPress={() => void openEvent(openError.eventId)} style={s.secondary}><Text style={s.btnText}>다시 시도</Text></Pressable>
    </View>}

    {selected ? <>
      <Pressable accessibilityRole="button" onPress={() => setSelected(null)} style={[s.secondary, s.back]}><Text style={s.btnText}>← 다른 알림 기록</Text></Pressable>

      {/* 1. 요약: 무엇이·언제·어디서 */}
      <View style={[s.card, urgent(selected.severity) && { borderColor: C.urgentInk, borderWidth: 2 }]}>
        <Text style={[s.badge, urgent(selected.severity) && s.badgeUrgent]}>{selected.severity}</Text>
        <Text style={s.title}>{selected.title}</Text>
        <Text style={s.body}>{formatTime(selected.occurredAt)} · {selected.location}</Text>
        <View style={s.divider} />
        <Text style={s.sectionLabel}>상황 설명</Text>
        <Text style={s.body}>{selected.description || '설명을 기다리고 있어요. 도착하면 이 자리에 바로 보여 드려요.'}</Text>
      </View>

      {/* 2. 위험 순간 앞뒤 10초(총 20초) 보기: 3D 모델링 뷰 ↔ 원본 영상 */}
      <View style={s.card}>
        <Text style={s.sectionTitle}>그때 상황 다시 보기 (20초)</Text>
        <View accessibilityRole="tablist" style={s.segment}>
          {([['3d', '3D 모델링'], ['original', '원본 영상']] as [ViewMode, string][]).map(([mode, text]) =>
            <Pressable key={mode} accessibilityRole="tab" accessibilityState={{ selected: viewMode === mode }} onPress={() => setViewMode(mode)} style={[s.segmentItem, viewMode === mode && s.segmentOn]}>
              <Text style={viewMode === mode ? s.white : s.btnText}>{text}</Text>
            </Pressable>)}
        </View>
        <View style={[s.viewer, !replayReady && { backgroundColor: C.cream }]}>
          {!observed ? <><Text style={s.sectionTitle}>관측 불가</Text><Text style={s.body}>카메라에 가려져 자세를 확인할 수 없어요. 없는 모습을 만들어 보여 주지 않아요.</Text></>
            : !replayReady ? <><Text style={s.sectionTitle}>재생 자료 준비 중</Text><Text style={s.body}>알림이 먼저 도착하고, 20초 자료는 조금 뒤에 붙어요. 준비되면 여기서 바로 볼 수 있어요.</Text></>
            : <><Text style={s.sectionTitle}>{viewMode === '3d' ? '3D 모델링 뷰' : '원본 영상'}</Text><Text style={s.body}>{viewMode === '3d' ? '3D 뷰어(WebView)가 들어갈 자리예요.' : '기기에서 복호화한 원본 영상이 재생될 자리예요.'}</Text></>}
        </View>
        <View accessibilityLabel="재생 구간: 사건 10초 전부터 10초 후까지" style={s.timeline}>
          <View style={s.track}><View style={s.marker} /></View>
          <View style={s.row}><Text style={s.muted}>-10초</Text><Text style={[s.muted, { fontWeight: '700', color: C.ink }]}>사건 순간</Text><Text style={s.muted}>+10초</Text></View>
        </View>
      </View>

      {/* 3. 피드백: 위험·오탐·판단 불가 (기획서 MOB-05) */}
      <View style={s.card}>
        <Text style={s.sectionTitle}>확인한 상황을 알려 주세요</Text>
        <Text style={s.muted}>보내 주신 의견은 알림 정확도를 높이는 데 쓰여요.</Text>
        <View style={s.choices}>{(['위험', '오탐', '판단 불가'] as FeedbackLabel[]).map(item => {
          const text = item === '위험' ? '실제 위험' : item === '오탐' ? '잘못된 알림' : '판단 어려움';
          return <Pressable key={item} accessibilityRole="radio" accessibilityState={{ checked: label === item, disabled: sending || !!receipt }} disabled={sending || !!receipt} onPress={() => { setLabel(item); setFeedbackError(''); }} style={[s.choice, label === item && s.choiceOn]}><Text style={label === item ? s.white : s.btnText}>{text}</Text></Pressable>;
        })}</View>
        {!!feedbackError && <Text accessibilityRole="alert" style={s.errorText}>{feedbackError}</Text>}
        {receipt ? <View accessibilityRole="alert" style={s.success}><Text style={s.sectionTitle}>의견이 접수됐어요</Text><Text style={s.muted}>접수 시각: {formatTime(receipt.receivedAt)}</Text></View>
          : <Pressable accessibilityRole="button" accessibilityState={{ disabled: !label || sending }} disabled={!label || sending} onPress={submit} style={[s.primary, (!label || sending) && s.disabled]}><Text style={s.white}>{sending ? '보내는 중…' : feedbackError ? '다시 보내기' : '의견 보내기'}</Text></Pressable>}
      </View>
    </> : <>
      <Text style={s.title}>알림 기록</Text>
      <Text style={s.subtitle}>알림을 누르면 해당 사건 화면이 바로 열려요. 지난 알림은 여기서 다시 볼 수 있어요.</Text>
      <Pressable accessibilityRole="button" onPress={refresh} style={[s.secondary, s.back]}><Text style={s.btnText}>새로고침</Text></Pressable>
      {loading && <ActivityIndicator accessibilityLabel="불러오는 중" color={C.accent} />}
      {!!error && <View accessibilityRole="alert" style={[s.notice, { backgroundColor: C.urgentBg }]}><Text style={s.body}>{error}</Text></View>}
      {events.map(event => <Pressable key={event.id} accessibilityRole="button" accessibilityLabel={`${event.title} 열기`} onPress={() => showEvent(event)} style={s.card}>
        <Text style={[s.badge, urgent(event.severity) && s.badgeUrgent]}>{event.severity}</Text>
        <Text style={s.cardTitle}>{event.title}</Text>
        <Text style={s.body}>{formatTime(event.occurredAt)} · {event.location}</Text>
        <Text style={s.muted}>다시 보기: {event.replay}</Text>
      </Pressable>)}
    </>}

    {/* 개발 확인 영역: 보호자 화면이 아닌 시험용 */}
    <View style={s.dev}>
      <Text style={s.devTitle}>개발 확인</Text>
      <Text style={s.muted}>{pushStatusText(push.state)}</Text>
      <Text style={s.muted}>API: {API_URL} · 모의 데이터</Text>
      <Pressable accessibilityRole="button" onPress={() => savePendingEvent('demo-001')} style={s.secondary}><Text style={s.btnText}>모의 알림 누르기 (demo-001)</Text></Pressable>
      {selected?.id === 'demo-001' && <Pressable accessibilityRole="button" style={s.secondary} onPress={async () => { try { const updated = await prepareDemo(); setSelected(updated); setEvents(items => items.map(e => e.id === updated.id ? updated : e)); } catch { setError('모의 상태 갱신에 실패했어요.'); } }}><Text style={s.btnText}>재생 자료 도착 시험</Text></Pressable>}
      {selected && <View style={s.row}><Text style={s.muted}>의견 전송 실패 시험</Text><Switch accessibilityLabel="의견 전송 실패 시험" disabled={sending || !!receipt} value={failSend} onValueChange={setFailSend} /></View>}
    </View>
  </ScrollView></SafeAreaView>;
}

const s = StyleSheet.create({
  safe: { flex: 1, backgroundColor: C.bg },
  page: { padding: 20, paddingTop: 44, paddingBottom: 48, maxWidth: 620, width: '100%', alignSelf: 'center' },
  top: { flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between', marginBottom: 18 },
  brand: { fontSize: 26, fontWeight: '800', color: C.accent }, tag: { fontSize: 13, color: C.sub },
  notice: { borderRadius: 16, padding: 16, gap: 8, marginBottom: 14 }, noticeTitle: { fontSize: 17, fontWeight: '800', color: C.ink },
  title: { fontSize: 26, fontWeight: '800', color: C.ink, lineHeight: 36 }, subtitle: { fontSize: 16, color: C.sub, lineHeight: 25, marginTop: 6, marginBottom: 14 },
  card: { backgroundColor: C.card, borderRadius: 20, padding: 20, borderWidth: 1, borderColor: C.line, marginBottom: 14, gap: 10 },
  cardTitle: { fontSize: 21, fontWeight: '800', color: C.ink }, sectionTitle: { fontSize: 19, fontWeight: '800', color: C.ink }, sectionLabel: { fontSize: 14, fontWeight: '700', color: C.sub },
  body: { fontSize: 17, lineHeight: 26, color: C.ink }, muted: { fontSize: 14, lineHeight: 21, color: C.sub },
  badge: { alignSelf: 'flex-start', paddingVertical: 5, paddingHorizontal: 12, borderRadius: 8, backgroundColor: C.accentSoft, color: C.ink, fontWeight: '800', fontSize: 14 },
  badgeUrgent: { backgroundColor: C.urgentBg, color: C.urgentInk },
  divider: { height: 1, backgroundColor: C.line },
  segment: { flexDirection: 'row', backgroundColor: C.bg, borderRadius: 12, padding: 4, gap: 4 },
  segmentItem: { flex: 1, paddingVertical: 12, borderRadius: 10, alignItems: 'center' }, segmentOn: { backgroundColor: C.accent },
  viewer: { backgroundColor: C.view, borderRadius: 14, padding: 20, minHeight: 190, justifyContent: 'center', gap: 8 },
  timeline: { gap: 6 }, track: { height: 8, borderRadius: 4, backgroundColor: C.accentSoft, justifyContent: 'center' },
  marker: { position: 'absolute', left: '50%', marginLeft: -2, width: 4, height: 18, borderRadius: 2, backgroundColor: C.urgentInk },
  row: { flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between', gap: 8 },
  choices: { flexDirection: 'row', gap: 8, marginVertical: 6 },
  choice: { flex: 1, paddingVertical: 15, borderWidth: 1.5, borderColor: C.accentSoft, borderRadius: 12, alignItems: 'center' }, choiceOn: { backgroundColor: C.accent, borderColor: C.accent },
  primary: { backgroundColor: C.accent, borderRadius: 14, padding: 17, alignItems: 'center', marginTop: 4 },
  secondary: { backgroundColor: '#FFFFFF', borderWidth: 1, borderColor: C.accentSoft, borderRadius: 12, paddingVertical: 12, paddingHorizontal: 16, alignItems: 'center' },
  back: { alignSelf: 'flex-start', marginBottom: 14 },
  btnText: { color: C.ink, fontWeight: '700', fontSize: 16 }, white: { color: '#fff', fontWeight: '800', fontSize: 16 }, disabled: { opacity: 0.45 },
  errorText: { color: C.urgentInk, fontSize: 15, lineHeight: 22 }, success: { backgroundColor: C.cream, padding: 16, borderRadius: 12, gap: 6 },
  dev: { marginTop: 26, padding: 16, borderRadius: 14, borderWidth: 1, borderStyle: 'dashed', borderColor: C.accentSoft, gap: 10 }, devTitle: { fontSize: 13, fontWeight: '800', color: C.sub, letterSpacing: 1 },
});
