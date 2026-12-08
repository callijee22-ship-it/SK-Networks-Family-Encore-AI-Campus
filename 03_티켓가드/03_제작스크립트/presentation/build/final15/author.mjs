import fs from 'node:fs/promises';
import {FileBlob,PresentationFile} from 'file:///C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root='C:/workspace/Ticket_Guard/output/presentation/build/final15';
const data=JSON.parse(await fs.readFile(root+'/content.json','utf8'));
const p=await PresentationFile.importPptx(await FileBlob.load('C:/Users/Playdata/Downloads/TicketGuard_발표자료_최종_v4.pptx'));
const stamp=s=>`${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`;
for(let i=0;i<p.slides.items.length;i++){
 const s=data.slides[i];
 const refs=s.n>=18&&s.n<=20?'추출 상태 JSON / Drive_booking-flow.csv / Drive_users.csv / Drive_unattributed.csv':s.n===1||s.n===2?'공유 기획서 / 최종 v4 배경 화면':s.n===7?'main 5a945314d1f4b2babe226e085e65d9cb41633229:pipeline/docs/user_flow.md / network_status.md':'최종 v4의 해당 장 / 공유 파이프라인·DB·QA 설계 자료 / main 5a945314d1f4b2babe226e085e65d9cb41633229';
 const q=data.qa.filter(q=>q[2].split('·').some(x=>parseInt(x)===s.n)).map(q=>`Q. ${q[0]}\nA. ${q[1]}`).join('\n\n');
 const db=s.n===6?'\n\n[DB 설명 메모 · 본문에서 추가로 읽지 않음]\n'+data.db.map(x=>`${x[0]}: ${x[1]} → ${x[2]} / ${x[3]}`).join('\n'):'';
 const note=`${String(s.n).padStart(2,'0')} · ${s.title}\n시작 ${stamp(s.start)} · 본문 ${s.seconds}초 · 종료 ${stamp(s.end)} · 전환 ${s.n===22?0:3}초\n\n[발표 본문 · 이 부분만 읽기]\n${s.script}\n\n[화면 짚기 · 읽지 않음]\n${s.cue}\n\n[핵심 기억]\n${s.key}${db}\n\n[예상 질문 · 읽지 않음]\n${q||'별도 발표 준비자료의 질문·답변 참조'}\n\n[근거]\n${refs}`;
 p.slides.items[i].speakerNotes.text=note;
 s.note=note;
}
await fs.writeFile(root+'/content.json',JSON.stringify(data,null,2));
await (await PresentationFile.exportPptx(p)).save(root+'/authored-notes.pptx');
console.log('Authored 22 speaker notes');
for(let i=0;i<p.slides.items.length;i++){
 const b=await p.export({slide:p.slides.items[i],format:'png',scale:1});
 await fs.writeFile(root+`/slide-${String(i+1).padStart(2,'0')}.png`,new Uint8Array(await b.arrayBuffer()));
 console.log('Rendered '+(i+1));
}
