import fs from 'node:fs/promises';
import {Presentation,PresentationFile} from 'file:///C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const dir='C:/workspace/Ticket_Guard/output/presentation/build/final15/visual';await fs.mkdir(dir,{recursive:true});
const p=Presentation.create({slideSize:{width:1280,height:720}});
const C={bg:'#FAF9FD',ink:'#242034',violet:'#7650D6',green:'#00857E',muted:'#716A84',line:'#DED8ED',pale:'#EEE8FA'};
function text(s,t,x,y,w,h,size=24,color=C.ink,bold=false){const a=s.shapes.add({geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0},text:{text:t,style:{fontFamily:'Malgun Gothic',fontSize:size,bold,color,verticalAlignment:'middle'}}});a.text.insets=0;return a;}
function line(s,x,y,w,h,color=C.line){s.shapes.add({geometry:'rect',position:{left:x,top:y,width:w,height:h},fill:color,line:{fill:'none',width:0}});}
function slide(n,title,subtitle){const s=p.slides.add();s.background.fill=C.bg;text(s,'TICKETGUARD',76,29,170,30,15,C.violet,true);text(s,'2. 과정 · 설계',230,29,300,30,15,C.muted);text(s,String(n).padStart(2,'0'),1186,29,40,30,15,C.muted);text(s,title,76,85,1130,65,40,C.ink,true);text(s,subtitle,76,155,1130,40,22,C.green,true);return s;}
function box(s,title,desc,x,y,w,h,accent=C.green){s.shapes.add({geometry:'rect',position:{left:x,top:y,width:w,height:h},fill:'#FFFFFF',line:{fill:accent,width:1.3}});text(s,title,x+14,y+10,w-28,34,23,accent,true);text(s,desc,x+14,y+49,w-28,h-58,19,C.ink);}
function arrow(s,x,y,w=45){s.shapes.add({geometry:'rightArrow',position:{left:x,top:y,width:w,height:20},fill:C.green,line:{fill:'none',width:0}});}
function table(s,values,widths,x,y,h,size=20){const t=s.tables.add({rows:values.length,columns:values[0].length,left:x,top:y,width:widths.reduce((a,b)=>a+b,0),height:h,columnWidths:widths,values});t.borders.assign({fill:C.line,width:.6});for(let r=0;r<values.length;r++)for(let c=0;c<values[r].length;c++){const a=t.getCell(r,c);a.fill=r===0?C.pale:C.bg;a.text.style={fontFamily:'Malgun Gothic',fontSize:r===0?20:size,color:r===0?C.violet:C.ink,bold:r===0};}return t;}

// Replacement for 6: all stages and the destination database on the same page.
{
const s=slide(6,'웹 기록의 수집·처리·저장 흐름','동일한 Kafka 입력을 원본 보관과 분석 작업에서 독립적으로 조회');
box(s,'예매 웹','페이지 이동\n좌석 선택\n확정 요청·응답',76,290,175,190,C.violet);
arrow(s,263,370,38);box(s,'Kafka','이벤트 전달\n읽기 위치 관리',315,310,185,150,C.violet);
line(s,515,260,2,331,C.green);line(s,500,382,17,2,C.green);
const rows=[['원본 보관','기록 종류별 분류','ticketguard_raw','원문·전달 위치'],['ingest','정제·격리','ticketguard','정리된 기록·격리 사유'],['flow','사용자 진행 계산','ticketguard_flow','인원·체류·이동·예매 지표'],['network','서버 요청 집계','ticketguard','요청 수·오류·지연']];
rows.forEach((r,i)=>{const y=225+i*102;arrow(s,528,y+31,30);text(s,r[0],572,y+5,180,34,25,C.green,true);text(s,r[1],572,y+41,180,34,19,C.muted);arrow(s,755,y+31,32);text(s,r[2],805,y+3,390,35,25,C.violet,true);text(s,r[3],805,y+42,390,32,20);if(i<3)line(s,570,y+87,627,1);});
text(s,'관리자 화면: MongoDB에 공개된 분석 결과의 읽기 전용 조회',76,665,1120,30,23,C.green,true);
}
// Replacement for 7: real names and destinations, not another abstract diagram.
{
const s=slide(7,'저장 목적별 MongoDB 구성','예매 업무·원본·분석 결과·QA 정답의 분리');
const values=[['목적','가져오는 곳','기본 논리 DB 이름','저장 내용'],['예매 업무','예매 웹','ticketguard_web_state','좌석·예매 시도·확정 내역'],['원본 보관','Kafka → 원본 저장기','ticketguard_raw','종류별 원문·Kafka 전달 위치'],['정제·요청 집계','Kafka → ingest·network','ticketguard','정제·격리·요청·오류·지연'],['사용자 흐름','Kafka → flow','ticketguard_flow','단계별 인원·이동·예매·관찰'],['시험과 평가','QA 실행·판정 조회','ticketguard_qa','실행 설정·정답표·평가 결과']];
const t=table(s,values,[134,235,320,435],76,225,366,21);for(let r=1;r<6;r++)t.getCell(r,2).text.style={fontFamily:'Malgun Gothic',fontSize:20,color:C.violet,bold:true};
text(s,'분석 복구 상태: ticketguard_pipeline_state에 재시작용 관측값·상태 보관',76,617,1124,37,21,C.muted);
text(s,'실시간 flow: Kafka 입력으로 계산    원본 대조: 사후 검토로 분리',76,665,1124,30,22,C.green,true);
}
// Replacement for 9: show where labels stay and where the decision comes from.
{
const s=slide(9,'QA 요청 전송과 판정 조회','시험의 정답은 QA DB에 보관 · 시스템 판정은 읽기 전용 조회');
s.shapes.items[1].text='2. 과정 · QA 흐름';
box(s,'QA 시험 실행','정상 1종·매크로 7종\n실행 조건과 봇 프로필 선택',76,240,360,148,C.violet);
box(s,'예매 시스템','일반 사용자와 같은 경로에서 처리\n행동·응답·판정 기록',804,240,400,148,C.green);
arrow(s,465,282,305);text(s,'① HTTP 요청·브라우저 조작',467,240,305,34,20,C.green,true);
box(s,'ticketguard_qa','실행 설정·정상/봇 정답표\n수집한 판정과 평가 결과',76,460,360,148,C.violet);
box(s,'시스템 MongoDB','해당 예매 시도의 판정 기록\nQA 계정의 읽기 전용 접근',804,460,400,148,C.green);
s.shapes.add({geometry:'leftArrow',position:{left:465,top:500,width:305,height:20},fill:C.green,line:{fill:'none',width:0}});text(s,'② 시스템 판정 조회',465,457,305,34,20,C.green,true);
line(s,254,388,2,72,C.violet);line(s,1003,388,2,72,C.green);
text(s,'③ QA 내부에서 정답표와 판정 비교 후 탐지율·오탐률 계산',76,657,1128,40,25,C.green,true);
}
// Replacement for 18: actual collection names alongside the extraction counts.
{
const s=slide(18,'원본 저장 위치와 실행 연결 결과','스캔 원본 95,755건에서 특정 실행과 연결된 기록 1,863건 추출');
s.shapes.items[1].text='2. 과정 · 검증 결과';
[['95,755건','스캔한 원본 전체'],['1,863건','해당 실행의 연결 기록'],['453건','식별자 없는 미연계 기록']].forEach((r,i)=>{text(s,r[0],76+385*i,217,350,57,42,i===1?C.violet:C.ink,true);text(s,r[1],76+385*i,277,350,35,21,C.muted);});
const values=[['저장 DB','원본 컬렉션','건수','데이터 예시'],['ticketguard_raw','behavior_events','352','페이지 이동·좌석 선택'],['ticketguard_raw','booking_events','408','대기열·보안문자·확정 결과'],['ticketguard_raw','auth_events','44','로그인 성공'],['ticketguard_raw','http_events','417','서버 요청 관측'],['ticketguard_raw','raw_chunks','104','큰 이벤트의 분할 전송 조각'],['ticketguard_raw','unclassified_events','538','정책 평가·요청 수신']];
table(s,values,[245,300,85,494],76,340,312,21);
text(s,'원본 저장 분류 9개 중 이번 연결 표본은 6개 분류·18종 이벤트',76,668,1128,30,21,C.green,true);
}
await (await PresentationFile.exportPptx(p)).save(dir+'/replacement-slides.pptx');
for(let i=0;i<4;i++){const blob=await p.export({slide:p.slides.items[i],format:'png',scale:1});await fs.writeFile(dir+`/replacement-${i+1}.png`,new Uint8Array(await blob.arrayBuffer()));}
console.log('Created four visibly revised native slides');
