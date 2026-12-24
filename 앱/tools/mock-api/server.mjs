import http from 'node:http';
import { mkdir, readFile, appendFile } from 'node:fs/promises';
import { dirname, resolve } from 'node:path';
import { pathToFileURL, fileURLToPath } from 'node:url';

export const demoEvents = () => [
  { id: 'demo-001', title: '낙상 의심 알림', location: '모의 가정 · 거실', occurredAt: '2026-12-14T10:10:00+09:00', severity: '긴급', description: '모의 데이터입니다. 높이가 낮아진 뒤 바닥 자세가 이어지는 상황입니다.', observation: '충분', replay: '준비 중', modelVersion: 'demo-model-v0' },
  { id: 'demo-002', title: '바닥에 앉은 상황', location: '모의 가정 · 거실', occurredAt: '2026-12-14T09:30:00+09:00', severity: '확인', description: '오탐 피드백을 연습하기 위한 모의 사건입니다.', observation: '충분', replay: '모의 자료 준비됨', modelVersion: 'demo-model-v0' },
  { id: 'demo-003', title: '관측 불가', location: '모의 가정 · 침실', occurredAt: '2026-12-14T09:00:00+09:00', severity: '주의', description: '가림으로 관절 정보가 부족한 모의 상황입니다. 안전 여부를 판단할 수 없습니다.', observation: '부족', replay: '사용 불가', modelVersion: 'demo-model-v0' },
];

export async function createMockServer({ dataFile = fileURLToPath(new URL('../../.local/mock-feedback.jsonl', import.meta.url)) } = {}) {
  const events = demoEvents();
  const receipts = new Map();
  const pushTokens = new Set();
  try { for (const line of (await readFile(dataFile, 'utf8')).split('\n').filter(Boolean)) { const row = JSON.parse(line); receipts.set(row.requestId, row); } }
  catch (error) { if (error.code !== 'ENOENT') throw error; }
  return http.createServer(async (req, res) => {
    const reply = (status, body) => { res.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8', 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'Content-Type', 'Access-Control-Allow-Methods': 'GET, POST, OPTIONS', 'Cache-Control': 'no-store' }); res.end(JSON.stringify(body)); };
    try {
      if (req.method === 'OPTIONS') return reply(204, {});
      const path = new URL(req.url, 'http://localhost').pathname;
      if (req.method === 'GET' && path === '/health') return reply(200, { status: 'ok', mode: 'local-mock', officialContract: false });
      if (req.method === 'GET' && path === '/events') return reply(200, { events });
      if (req.method === 'GET' && path === '/feedback') return reply(200, { receipts: [...receipts.values()] });
      const selected = events.find(e => `/events/${e.id}` === path);
      if (req.method === 'GET' && selected) return reply(200, selected);
      if (req.method === 'POST' && path === '/dev/prepare-demo') { events[0].replay = '모의 자료 준비됨'; return reply(200, events[0]); }
      if (req.method === 'POST' && path === '/devices/push-token') {
        let raw = ''; for await (const chunk of req) { raw += chunk; if (Buffer.byteLength(raw) > 8192) return reply(413, { error: '요청이 너무 큽니다.' }); }
        let input; try { input = JSON.parse(raw); } catch { return reply(400, { error: 'JSON 형식을 확인하세요.' }); }
        if (typeof input.token !== 'string' || input.token.length < 20 || input.token.length > 4096 || input.platform !== 'android') return reply(400, { error: '토큰·플랫폼을 확인하세요.' });
        pushTokens.add(input.token); // 메모리에만 보관(모의). 토큰 값은 로그에 남기지 않는다.
        return reply(200, { registered: true, count: pushTokens.size, mode: 'local-mock' });
      }
      if (req.method === 'POST' && path === '/feedback') {
        let raw = ''; for await (const chunk of req) { raw += chunk; if (Buffer.byteLength(raw) > 8192) return reply(413, { error: '요청이 너무 큽니다.' }); }
        let input; try { input = JSON.parse(raw); } catch { return reply(400, { error: 'JSON 형식을 확인하세요.' }); }
        if (!events.some(e => e.id === input.eventId) || !['위험', '오탐', '판단 불가'].includes(input.label) || typeof input.requestId !== 'string' || !/^[a-zA-Z0-9-]{8,100}$/.test(input.requestId)) return reply(400, { error: '사건·피드백·요청 ID를 확인하세요.' });
        const previous = receipts.get(input.requestId);
        if (previous) return previous.eventId === input.eventId && previous.label === input.label ? reply(200, { ...previous, duplicate: true }) : reply(409, { error: '다른 피드백에 사용된 요청 ID입니다.' });
        const row = { requestId: input.requestId, eventId: input.eventId, label: input.label, modelVersion: events.find(e => e.id === input.eventId).modelVersion, receivedAt: new Date().toISOString(), mode: 'local-mock' };
        await mkdir(dirname(dataFile), { recursive: true }); await appendFile(dataFile, JSON.stringify(row) + '\n', 'utf8'); receipts.set(row.requestId, row);
        return reply(201, row);
      }
      return reply(404, { error: '대상을 찾을 수 없습니다.' });
    } catch (error) { console.error(error.message); return reply(500, { error: '로컬 API 처리에 실패했습니다.' }); }
  });
}
if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  const port = Number(process.env.MOCK_API_PORT || 4100);
  const server = await createMockServer(); server.listen(port, '127.0.0.1', () => console.log(`ViewOps mock API: http://127.0.0.1:${port} (로컬 모의 데이터 전용)`));
}
