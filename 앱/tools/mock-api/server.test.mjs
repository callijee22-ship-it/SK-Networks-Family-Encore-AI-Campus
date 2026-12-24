import test from 'node:test';
import assert from 'node:assert/strict';
import { mkdtemp, readFile, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createMockServer } from './server.mjs';

test('사건 조회, 미관측 구분, 상태 갱신, 피드백 검증·재시도·재시작 보존', async () => {
  const folder = await mkdtemp(join(tmpdir(), 'viewops-api-'));
  const dataFile = join(folder, 'feedback.jsonl');
  let server;
  async function start() { server = await createMockServer({ dataFile }); await new Promise(resolve => server.listen(0, '127.0.0.1', resolve)); return `http://127.0.0.1:${server.address().port}`; }
  async function stop() { server.closeAllConnections(); await new Promise(resolve => server.close(resolve)); }
  try {
    let base = await start();
    const post = (path, data) => fetch(base + path, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
    const list = await (await fetch(base + '/events')).json(); assert.equal(list.events.length, 3);
    assert.equal(list.events.find(e => e.id === 'demo-003').observation, '부족');
    assert.equal((await fetch(base + '/events/not-an-event')).status, 404);
    assert.equal((await post('/feedback', { eventId: 'unknown', label: '오탐', requestId: 'test-request-01' })).status, 400);
    const malformed = await fetch(base + '/feedback', { method: 'POST', body: '{broken' }); assert.equal(malformed.status, 400);
    const updated = await (await post('/dev/prepare-demo', {})).json(); assert.equal(updated.id, 'demo-001'); assert.equal(updated.replay, '모의 자료 준비됨');
    const feedback = { eventId: 'demo-001', label: '오탐', requestId: 'test-request-01' };
    assert.equal((await post('/feedback', feedback)).status, 201);
    const retry = await post('/feedback', feedback); assert.equal(retry.status, 200); assert.equal((await retry.json()).duplicate, true);
    assert.equal((await post('/feedback', { ...feedback, label: '위험' })).status, 409);
    assert.equal((await readFile(dataFile, 'utf8')).trim().split('\n').length, 1);
    await stop(); base = await start();
    const receipts = await (await fetch(base + '/feedback')).json(); assert.equal(receipts.receipts.length, 1); assert.equal(receipts.receipts[0].eventId, 'demo-001');
    assert.equal((await post('/feedback', feedback)).status, 200);
  } finally { if (server?.listening) await stop(); await rm(folder, { recursive: true, force: true }); }
});

test('푸시 토큰 등록: 형식 검사, 같은 토큰 중복 없음', async () => {
  const folder = await mkdtemp(join(tmpdir(), 'viewops-api-'));
  const server = await createMockServer({ dataFile: join(folder, 'feedback.jsonl') });
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  const base = `http://127.0.0.1:${server.address().port}`;
  const post = (data) => fetch(base + '/devices/push-token', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
  try {
    assert.equal((await post({ token: 'short', platform: 'android' })).status, 400);
    assert.equal((await post({ token: 'x'.repeat(40), platform: 'ios' })).status, 400);
    const first = await (await post({ token: 'x'.repeat(40), platform: 'android' })).json();
    assert.equal(first.registered, true); assert.equal(first.count, 1);
    assert.equal((await (await post({ token: 'x'.repeat(40), platform: 'android' })).json()).count, 1);
  } finally { server.closeAllConnections(); await new Promise(resolve => server.close(resolve)); await rm(folder, { recursive: true, force: true }); }
});
