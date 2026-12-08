import fs from 'node:fs/promises';
import {Presentation,PresentationFile} from 'file:///C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root='C:/workspace/Ticket_Guard/output/presentation';
const p=Presentation.create({slideSize:{width:1280,height:720}}),meta={};
const light={bg:'#FAF9FC',ink:'#201D33',purple:'#7552D9',pale:'#F0ECFB',muted:'#655F77',mint:'#087C76',mintp:'#E7F4F1',line:'#DCD6E8',paper:'#FFFFFF',orange:'#A4601E'};
const dark={bg:'#0F1017',ink:'#F4F2FA',purple:'#B59BFF',pale:'#211D30',muted:'#B6B0C6',mint:'#50DDCF',mintp:'#142B2A',line:'#383344',paper:'#17151F',orange:'#F3BF79'};let C=light;
const sections={intro:'1. 서론',process:'2. 과정',closing:'3. 마무리',appendix:'참고 자료 · 원본 근거'};
function sh(s,g,x,y,w,h,fill='none',stroke='none',lw=0){return s.shapes.add({geometry:g,position:{left:x,top:y,width:w,height:h},fill,line:{fill:stroke,width:lw}});}
function tx(s,v,x,y,w,h,size=26,color=C.ink,bold=false,center=false){const q=sh(s,'textbox',x,y,w,h);q.text=v;q.text.insets=0;q.text.style={typeface:'Malgun Gothic',fontSize:size,color,bold,lineSpacing:1.1,alignment:center?'center':'left',verticalAlignment:'middle'};return q;}
function line(s,x,y,w,color=C.line,h=1){sh(s,'rect',x,y,w,h,color);}
function rect(s,x,y,w,h,fill=C.pale,stroke=C.line){sh(s,'rect',x,y,w,h,fill,stroke,1.1);}
function ar(s,x,y,w=35,color=C.purple){sh(s,'rightArrow',x,y,w,17,color);}
function down(s,x,y,h=30,color=C.purple){sh(s,'downArrow',x,y,17,h,color);}
function node(s,a,b,x,y,w=230,h=100,color=C.purple){rect(s,x,y,w,h,color===C.mint?C.mintp:C.pale,color);tx(s,a,x+12,y+10,w-24,36,27,color,true,true);if(b)tx(s,b,x+12,y+48,w-24,h-53,23,C.ink,false,true);}
function paper(s,a,b,x,y,w=300,h=150,color=C.purple){rect(s,x,y,w,h,C.paper,color);sh(s,'rect',x,y,5,h,color);tx(s,a,x+16,y+10,w-30,36,27,color,true);tx(s,b,x+16,y+51,w-30,h-61,24,C.ink);}
function db(s,a,b,x,y,w=300,h=100,color=C.mint){sh(s,'can',x,y,w,h,color===C.mint?C.mintp:C.pale,color,1.4);tx(s,a,x+12,y+14,w-24,36,26,color,true,true);tx(s,b,x+12,y+52,w-24,h-57,21,C.ink,false,true);}
function foot(s,v){tx(s,v,72,645,1136,30,16,C.muted);}
async function pic(s,path,x,y,w,h){s.images.add({blob:new Uint8Array(await fs.readFile(root+'/'+path)),contentType:/\.jpe?g$/i.test(path)?'image/jpeg':'image/png',fit:'contain',position:{left:x,top:y,width:w,height:h},alt:'출처 자료: '+path});}
function page(n,title,section,seconds,explain,sources,scope,point='왼쪽에서 오른쪽으로 그림을 짚으며 설명.',isDark=false){C=isDark?dark:light;const s=p.slides.add();s.background.fill=C.bg;sh(s,'rect',0,0,1280,720,C.bg);tx(s,'TICKETGUARD',64,34,270,29,19,C.purple,true);tx(s,sections[section],380,34,700,29,19,C.muted);tx(s,n>=20?'A'+String(n-19).padStart(2,'0'):String(n).padStart(2,'0'),1150,34,70,29,18,C.muted,false,true);line(s,64,80,1152);tx(s,title,72,113,1136,75,37,C.ink,true);line(s,72,683,1136);if(n<20)line(s,72,683,1136*n/19,C.purple,3);tx(s,n>=20?'원본 확대 · 세부 수치 · 출처 확인용 참고 자료':section==='intro'?'시작 배경 · 기획 · 팀':section==='process'?'아키텍처 · 기록 처리 · QA · 검증':'현실적인 확장 · 한계 · 프로젝트 가치',72,692,1136,21,14,C.muted);meta[n]={generatedIndex:p.slides.items.length,title,section,seconds,explain,sources,scope,point};return s;}
let s;

const prior=JSON.parse(await fs.readFile(root+'/build/integrated-notes.json','utf8'));
function evidence(n,title,scope,point){const old=prior.find(q=>q.slide===n);return page(n,title,old.section,old.seconds,old.explain,old.sources,scope,point);}
function caption(s,v){tx(s,v,76,198,1120,37,23,C.mint,true);}
function note(s,title,text,x,y,w=270){tx(s,title,x,y,w,35,27,C.purple,true);tx(s,text,x,y+43,w,116,23,C.ink);}
s=page(3,'예매 결과만으로는, 그 과정의 차이를 설명하기 어렵습니다','intro',35,'정상 사용자와 프로그램이 모두 예매에 성공할 수 있습니다. 그래서 성공 여부만 보지 않고 어떤 행동을 언제 얼마나 반복했고 서버가 어떻게 답했는지 연결하기로 했습니다. 저희는 모의 예매 웹을 만들고 행동 기록을 전달·분석하는 파이프라인과 별도의 시험용 봇을 구현했습니다. 목표는 공정한 예매를 위한 판단 근거와 검증 기반을 만드는 것입니다. 실제 서비스 범죄를 모두 막았다는 의미는 아닙니다.',['S02','S04'],'프로젝트 목적·구현 범위 / 행동 그림은 설명용');
tx(s,'예매 성공',80,258,380,100,67,C.purple,true);tx(s,'결과는 같아 보여도',80,375,410,45,31,C.ink);tx(s,'그 과정은 다를 수 있습니다.',80,432,440,57,31,C.ink,true);
paper(s,'정상적인 진행','로그인 → 대기 → 좌석 선택 → 확정',570,247,620,125,C.mint);paper(s,'관찰할 행동','짧은 반복 · 재진입 · 여러 창의 요청',570,404,620,125);foot(s,'목표: 예매 웹에서 만든 행동·서버 응답을 연결하고, 별도 QA로 판단과 처리 결과를 확인');

s=page(5,'전체 아키텍처: 실제 배포 문서에서 연결 구조를 봅니다','process',50,'이것은 팀의 QA 인프라 해설서에 수록된 AWS 스테이징 구조입니다. 사용자는 공통 입구인 Nginx를 거쳐 예매 웹에 접근합니다. 서버 안에는 Kafka와 Spark, 시스템 MongoDB와 QA MongoDB가 역할별로 실행됩니다. 예매를 확정하는 업무와 그 행동을 분석하는 작업은 구분됩니다. 자료에 기록된 배포 구조이며 현재 서버를 실시간 점검한 것은 아닙니다.',['S03','S05'],'원본 배포 구조도 / 현재 가동 상태의 실시간 검증 아님','사용자 → 공통 입구 → 웹 → 처리·DB, QA DB 분리를 짚기.');
await pic(s,'build/source-aws-architecture-original.png',80,218,1110,399);foot(s,'S03 · QA 인프라 해설서 14쪽 원본 · 한 서버 안의 역할 분리이며 물리 서버를 여러 대 둔 구조는 아님');


s=evidence(6,'실제 통신 기록에서, 좌석 요청과 예매 결과를 연결했습니다','실제 HAR 문서 발췌 / DB 저장 확인과 구분','왼쪽 요청의 D7 → 오른쪽 예매내역의 D7과 예매번호.');
caption(s,'요청에 적힌 좌석과, 서버가 돌려준 예매내역을 함께 확인합니다.');
await pic(s,'build/evidence-har-request.png',72,260,570,335);
await pic(s,'build/evidence-har-result.png',675,255,530,280);
tx(s,'보낸 요청',85,604,530,34,24,C.purple,true);tx(s,'돌아온 예매내역',690,554,500,34,24,C.mint,true);
foot(s,'실제 수집 데이터 목록 2·5쪽 원문 · 2026-11-05 HAR 관측 · DB 적재·탐지 성공 증거와 구분');

s=evidence(7,'파이프라인은 이 구조입니다: 기록이 이동하고 결과가 공개됩니다','팀 원본 파이프라인 본문 배치 / 작성 이후 변경 표시','입력 → Kafka → 병렬 처리 → MongoDB → 관리자 순서로 짚기.');
tx(s,'팀 원본 구조도 · 2026-11-24',76,194,435,35,21,C.purple,true);tx(s,'현재 변경: flow 원본 대조 분리 · ingest/network 1초',520,194,690,35,20,C.mint,true);
await pic(s,'build/evidence-pipeline-main.png',64,234,1152,391);
foot(s,'현재 main 변경: flow 실시간 원본 대조 분리 / ingest·network 기본 주기 1초 · 다음 장에서 처리 구간 확대');

s=evidence(8,'원본 구조도를 확대하면, Spark의 역할이 보입니다','원본 ingest·network 구간 확대 / 5초 표기는 작성 당시 설정','각 행의 입력 담당·처리·저장 컬렉션을 차례로 짚기.');
caption(s,'같은 기록에서 “사용할 수 있는가”와 “요청이 잘 처리됐는가”를 따로 계산합니다.');
await pic(s,'build/evidence-ingest.png',70,257,835,160);
await pic(s,'build/evidence-network.png',70,455,835,160);
note(s,'ingest · 기록 정리','사용 가능한 기록은 정제\n문제가 있으면 격리\n이상행동 근거도 저장',935,259,280);
note(s,'network · 요청 상태','요청·오류·지연을 집계\n원본과 대조한 결과를\n확인 후 공개',935,457,280);
foot(s,'원본 파이프라인 확대 · 원본의 5초는 작성 당시 설정 / 현재 두 작업 기본 주기는 1초');

s=evidence(9,'분석 결과가 저장되면, 관리자는 이 화면에서 확인합니다','실제 관리자 UI + 원본 DB 관계도 / 공개 결과 없음 상태','DB 공개 버전 관계를 짚은 뒤 실제 UI 빈 값의 의미 설명.');
caption(s,'검사를 마친 같은 버전의 결과를 읽습니다. 없는 값을 정상 0으로 만들지 않습니다.');
await pic(s,'build/source-admin-ui.jpeg',70,260,770,369);
await pic(s,'build/evidence-flow-erd.png',875,267,330,177);
tx(s,'원본 DB 관계도 · 사용자 흐름',875,454,330,44,23,C.purple,true);
tx(s,'결과 저장 → 공개 버전 지정\n→ 화면에서 조회',875,510,330,77,24,C.ink,true);
foot(s,'실제 구현 UI: 공개 결과 없음 / 운영 지표 반영 완료 화면은 아님 · DB ERD는 2026-11-25 코드 기준');

s=evidence(10,'매크로 행동은, 실제 QA 화면에서 설정하고 실행합니다','QA 설명서 원본 UI / 최근 비율은 탐지 성과로 인용하지 않음','왼쪽 실행 조건 → 오른쪽 봇 종류와 행동.');
caption(s,'빠른 요청·반복·여러 창·대기열 재진입을 각각 만들어 같은 예매 웹에 보냅니다.');
await pic(s,'build/source-qa-p34-1.png',70,255,595,359);
await pic(s,'build/source-qa-p38-1.png',685,255,525,359);
foot(s,'QA 및 매크로 봇 34·38쪽 원본 UI · 화면 설정값·최근 비율은 운영 탐지율이나 최대 처리 인원 증거가 아님');

s=evidence(11,'정답을 시스템에 보내지 않는 구조로 시험했습니다','QA 인프라 원본 검증 구조 + QA DB 원본 ERD','행동은 시스템으로, 정답은 QA DB로 분리되는 원본 화살표.');
caption(s,'정상·봇 정답은 QA에 보관하고, 시스템이 행동만 보고 내린 판단과 비교합니다.');
await pic(s,'build/evidence-qa-boundary.png',70,254,780,345);
await pic(s,'build/evidence-qa-erd.png',880,270,325,214);
tx(s,'QA DB 원본 관계도',880,493,325,40,24,C.purple,true);
tx(s,'정답표 · Run · 봇 설정\n시스템 결과는 읽기만',880,545,325,70,24);
foot(s,'QA 인프라 해설서 3쪽 그림 2-1 / DB 전체구조 ERD 원본 · 정답은 시스템 분석 입력에 섞지 않음');

s=evidence(12,'늦게 온 기록도, 실제 발생 시각을 기준으로 처리합니다','원본 flow DB 관계도 + 현재 runtime.py 기준 처리 범위','저장 버전과 시계열을 짚고, 받은 순서 대신 발생 시각을 설명.');
caption(s,'확정 기록이 먼저 도착해도, 같은 예매 시도와 발생 시각으로 연결합니다.');
await pic(s,'build/evidence-flow-erd.png',70,265,790,342);
tx(s,'flow 처리 범위',905,268,295,42,28,C.purple,true);
tx(s,'기본 1시간\n+ 늦은 도착 여유 5분',905,324,295,85,28,C.ink,true);
tx(s,'너무 오래됨 · 미래 시각\n잘못된 형식은\n건너뛴 사유를 기록',905,454,295,119,24);
foot(s,'DB 관계도 원본 / 최신 runtime.py: 미래 +30초 초과 제외 · 지연 범위 밖 제외 · 미완성·상태 실패는 공개 보류');

s=evidence(13,'장애 복구는, 이 저장·확인 순서에서 시작합니다','원본 저장 시퀀스 + 실제 부분 저장·재수신 검증 기록','MongoDB 저장 확인 → Kafka 다음 위치 기록 순서와 실패 분기.');
caption(s,'DB에 저장됐다는 확인을 받은 뒤, 다음에 읽을 위치를 남깁니다.');
await pic(s,'build/evidence-raw-sequence.png',70,249,745,359);
tx(s,'실제 시험 기록',860,252,350,42,28,C.purple,true);
tx(s,'3개 파티션 · 표본 14건\n일부 저장 후 오류 주입\n→ 완료 위치 갱신 안 함\n→ 다시 받아 중복 없음',860,309,350,176,25);
tx(s,'분석 복구는 별도\n진행 위치 + 상태 DB 사용',860,524,350,82,23,C.mint,true);
foot(s,'원본 파이프라인 설계서 11쪽 / raw_consumer/VALIDATION.md 2026-11-06 · 모든 장애의 무손실 보장은 아님');

s=evidence(14,'튜닝 설정과 실제 측정 결과는, 이 화면처럼 구분했습니다','실제 Live Run 측정 기준 화면 + 현재 코드 설정 / 개선률 그래프 삭제','이번 Run의 빈 측정값과 측정불가, 코드 설정의 차이를 짚기.');
caption(s,'작업 간격을 1초로 바꿨지만, 화면까지의 지연 개선률은 아직 입증하지 못했습니다.');
await pic(s,'build/evidence-run-measurements.png',70,264,825,345);
tx(s,'현재 코드 설정',930,263,280,43,27,C.purple,true);
tx(s,'작업 시작 간격  1초\n입력 상한  1,000건\nDB 묶음 쓰기  200건',930,323,280,139,25);
tx(s,'1초는 처리 시작 간격\n전체 지연 측정값 아님',930,504,280,82,24,C.mint,true);
foot(s,'QA 원본 Live Run 화면: 목표와 측정불가 구분 / SPARK_TRIGGER_SECONDS·MAX_OFFSETS·BULK_SIZE 기본값');

s=evidence(15,'탐지 규칙 원문에는, 제한과 관찰이 구분돼 있습니다','이상현상 정의 문서 4쪽 원본 규칙표 / 현재 구현 역할 구분','오른쪽 출력 열의 제한·관찰·분석 신호를 비교.');
caption(s,'웹은 즉시 제한하고, Spark는 여러 기록을 비교해 이상 신호와 근거를 남깁니다.');
tx(s,'① 웹 서버 · 반복 진입 제한',80,254,1120,42,30,C.purple,true);
await pic(s,'build/evidence-rule-s3.png',80,313,1120,62);
tx(s,'2초 안에 새 예매 시도 10개 → 웹 서버가 5분 동안 제한',80,389,1120,45,27,C.ink,true);
tx(s,'② Spark flow · 확정 요청 관찰',80,465,1120,42,30,C.purple,true);
await pic(s,'build/evidence-rule-e1.png',80,518,1120,62);
tx(s,'3초 안에 확정 요청 10회 → 신호 기록 / Spark로 예매를 중단하는 연결은 후속',80,593,1120,39,24,C.mint,true);
foot(s,'이상현상 정의와 탐지로직 4쪽 원본 · 설정 없는 분석 규칙은 평가하지 않음 · 신호와 실제 차단 성과는 구분');

s=evidence(16,'실제 Live 실행 화면으로, 통과와 실패를 확인했습니다','2026-11-24 과거 Live Run 원본 / 최신 탐지 성능 아님','좌석 동시성 PASS·부하 FAIL·차단 0건을 원본 화면에서 짚기.');
caption(s,'좌석 동시성은 통과했고, 속도 제한 미적용·서버 오류는 개선 항목으로 남았습니다.');
await pic(s,'build/evidence-run-verdict.png',70,254,490,248);
await pic(s,'build/evidence-run-suites.png',590,254,620,375);
tx(s,'좌석 동시성 통과',80,519,475,42,30,C.mint,true);
tx(s,'부하 시험 실패 · 30건 중 차단 0건',80,576,475,54,25,C.purple,true);
foot(s,'QA 및 매크로 봇 36쪽 원본 · run-20261124-003145-f7ac · 판정·집계 연결이 없던 항목은 미측정');
s=page(17,'다음 단계는, 현재 자원에서 검증 가능한 것부터 합니다','closing',45,'첫째 연결된 기록과 판정이 충분히 수신되는지부터 확인합니다. 둘째 같은 봇과 자원, 정책 버전으로 반복 시험하며 탐지율과 오탐률, 화면까지의 지연을 비교합니다. 셋째 한 서버의 자원 경합을 줄이기 위해 브라우저 동시 실행 수와 단계별 진입을 조정하고 컨테이너 메모리 상한을 검증합니다. 그래도 병목이 남으면 QA나 처리 역할부터 서버 분리를 검토합니다. 모두 현재 구조에서 순서대로 수행할 수 있는 개선안이며 완료된 성과로 표시하지 않습니다.',['S14','S06','S08'],'현실적인 후속 실행안 / 미수행 계획');
const next=[['먼저 · 연결과 측정','누락·미수신을 먼저 확인','동일 조건의 Run 반복\n탐지율·오탐률·전체 지연 측정'],['다음 · 자원 경합 완화','기존 서버에서 우선 조정','브라우저 동시 실행·진입 조절\n컨테이너 메모리 상한 검증'],['그다음 · 필요한 역할 확장','병목이 확인된 곳부터','QA 또는 처리 작업 분리 검토\n여러 공연·회차로 범위 확대']];next.forEach((d,i)=>{let x=80+i*385;line(s,x,250,340,C.purple,3);tx(s,d[0],x,275,340,70,31,C.purple,true);tx(s,d[1],x,388,340,70,28,C.ink,true);tx(s,d[2],x,500,340,110,25);});foot(s,'S14 · 단일 4GiB 서버의 자원 경합은 문서에 보고된 한계 · 역할 분리·확대는 검증 후 단계적으로 추진');

s=page(18,'가치는 “판단의 근거를 남기고, 다시 검증할 수 있음”입니다','closing',35,'TicketGuard는 예매 웹의 행동부터 원본 보관, 분석과 관리자 확인, 독립 시험을 연결했습니다. 운영자는 어떤 행동이 의심스러웠는지 근거를 보고 개발자는 같은 조건으로 다시 시험할 수 있습니다. 현재 가치는 모든 매크로 차단을 입증한 것이 아니라 공정한 예매를 위한 분석과 검증 기반을 만들었다는 점입니다. 이후 개선도 이 근거와 시험 결과를 기준으로 판단하겠습니다.',['S02','S07','S08','S13'],'구현 가치와 확인 범위 / 범죄 예방 효과·매크로 완전 차단 성과 아님');
tx(s,'행동',80,260,220,80,62,C.purple,true);ar(s,302,293,44);tx(s,'근거',365,260,220,80,62,C.purple,true);ar(s,585,293,44);tx(s,'확인',650,260,220,80,62,C.purple,true);ar(s,870,293,44);tx(s,'검증',935,260,250,80,62,C.mint,true);line(s,80,397,1110);tx(s,'운영자에게는 판단의 이유를,',80,441,1110,68,43,C.ink,true);tx(s,'개발자에게는 반복해 개선할 기준을 남깁니다.',80,525,1110,68,39,C.ink,true);foot(s,'구현한 연결 구조와 확인된 시험 범위를 중심으로 설명 · 탐지 효과·대규모 성능은 별도 검증');

// Appendices: sources, precise contracts, earlier runs and reproducible answers.


const speechUpdates={
7:'이 그림은 팀에서 만든 파이프라인 원본입니다. 왼쪽에서 예매 행동과 서버 응답이 들어오고 Kafka에 모입니다. 가운데는 같은 기록을 각각 읽는 원본 보관과 Spark 분석입니다. 결과는 MongoDB에 저장하고 오른쪽 관리자 화면이 읽습니다. Kafka에 보냈다는 사실과 DB에 저장됐다는 사실, 화면에 보였다는 사실은 각각 다릅니다. 원본은 11월24일 기준이라 최신 flow의 원본 대조 분리와 ingest·network 1초 변경은 위에 따로 표시했습니다. 다음 장에서 처리 부분을 확대하겠습니다.',
8:'전체 구조에서 처리와 저장 부분을 확대했습니다. 위쪽 ingest는 받은 기록이 쓸 수 있는 형태인지 확인합니다. 사용할 수 있으면 clean_events, 문제가 있으면 quarantine_events에 나누고 이상행동 관측도 남깁니다. 아래쪽 network는 서버가 받은 요청과 응답을 이용해 오류와 지연을 집계하고 확인한 결과를 공개합니다. 둘은 차례로 통과하는 공정이 아니라 같은 기록을 각자 읽는 작업입니다. 원본에 적힌 5초는 작성 당시 값이고 현재 기본값은 1초입니다.',
11:'이것은 팀 자료에 있는 독립 QA 구조입니다. 위 화살표로 정상과 봇의 예매 행동을 시스템에 보냅니다. 아래 점선은 시스템이 남긴 판단을 QA가 읽어오는 방향입니다. 정상과 봇을 적은 정답은 왼쪽 QA DB에만 남깁니다. 오른쪽 원본 DB 관계도에도 정답표와 실행 기록, 봇 설정이 분리돼 있습니다. 시스템이 정답 표시를 미리 보고 맞히는 시험을 피하고, 실제 행동에 대한 판단과 정답을 나중에 비교하기 위한 구성입니다.',
14:'왼쪽은 실제 Live Run에서 사용한 측정 화면입니다. 목표와 이번 Run의 측정값이 다른 열로 나뉘고, 연결이 없어 재지 못한 항목은 측정 불가로 표시합니다. 오른쪽은 현재 코드의 설정입니다. 작업 시작 간격은 기존 원본 도식의 5초에서 1초로 바뀌었고 입력은 한 번에 최대 천 건, ingest DB 쓰기는 이백 건씩입니다. 하지만 1초마다 시작한다고 화면까지 1초인 것은 아닙니다. 이전 측정도 조건이 달라 개선률로 쓰지 않았습니다. 같은 조건에서 입력부터 화면까지 다시 측정해야 합니다.',
15:'원본 규칙표에서 실제 두 행을 확대했습니다. 위 S3는 웹 서버 정책입니다. 집계 대상 새 예매 시도가 2초 안에 열 개면 서버가 5분 동안 제한합니다. 아래 E1은 Spark flow 관찰입니다. 같은 예매 시도에서 3초 안에 확정 요청이 열 번 모이는지 보고 신호를 기록합니다. 출력이 제한과 관찰로 다릅니다. ingest의 추가 분석도 반복이나 요청 관계를 근거로 남깁니다. 현재 Spark 판단으로 예매 확정을 중단시키는 연결은 후속 과제라 발견과 차단을 구분해서 설명합니다.',
16:'이것은 11월24일 실제 환경에서 실행한 결과 화면을 확대한 것입니다. 왼쪽 최종 결과는 실패입니다. 오른쪽을 보면 좌석 동시성은 통과했고, 부하 시험은 속도 제한 미적용과 서버 오류로 실패했습니다. 연속 요청 서른 건 중 차단은 영 건이었습니다. 판정 정확도와 집계 지연은 연결이 없어 측정하지 못했습니다. 따라서 이 자료가 입증하는 것은 실행한 기능별 결과와 개선할 항목입니다. 최신 탐지율이나 전체 성능을 증명하는 화면으로 사용하지 않습니다.'
};
for(const [n,speech] of Object.entries(speechUpdates)) meta[n].explain=speech;
await (await PresentationFile.exportPptx(p)).save(root+'/build/source-main-authored.pptx');
await fs.writeFile(root+'/build/source-main-meta.json',JSON.stringify(meta,null,2));
console.log('Authored main presentation using original architecture and real screenshots; no charts, no appendix.');
