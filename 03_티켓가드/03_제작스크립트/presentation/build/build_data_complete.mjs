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
const order=[1,2,3,4,5,6,101,102,103,104,105,7,8,9,10,11,12,13,14,15,16,17,18,19];
const displayed=n=>order.indexOf(n)+1;
function page(n,title,section,seconds,explain,sources,scope,point='왼쪽에서 오른쪽으로 그림을 짚으며 설명.',isDark=false){C=isDark?dark:light;const s=p.slides.add();s.background.fill=C.bg;sh(s,'rect',0,0,1280,720,C.bg);tx(s,'TICKETGUARD',64,34,270,29,19,C.purple,true);tx(s,sections[section],380,34,700,29,19,C.muted);tx(s,String(displayed(n)).padStart(2,'0'),1150,34,70,29,18,C.muted,false,true);line(s,64,80,1152);tx(s,title,72,113,1136,75,37,C.ink,true);line(s,72,683,1136);line(s,72,683,1136*displayed(n)/24,C.purple,3);tx(s,section==='intro'?'시작 배경 · 기획 · 팀':section==='process'?'아키텍처 · 기록 처리 · QA · 검증':'현실적인 확장 · 한계 · 프로젝트 가치',72,692,1136,21,14,C.muted);meta[n]={generatedIndex:p.slides.items.length,title,section,seconds,explain,sources,scope,point};return s;}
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
caption(s,'규칙값은 구현 기준입니다. 최적 임계값과 오탐률은 정상·봇 반복 시험으로 검증해야 합니다.');
tx(s,'① 웹 서버 · 반복 진입 제한',80,254,1120,42,30,C.purple,true);
await pic(s,'build/evidence-rule-s3.png',80,313,1120,62);
tx(s,'2초 안에 새 예매 시도 10개 → 웹 서버가 5분 동안 제한',80,389,1120,45,27,C.ink,true);
tx(s,'② Spark flow · 확정 요청 관찰',80,465,1120,42,30,C.purple,true);
await pic(s,'build/evidence-rule-e1.png',80,518,1120,62);
tx(s,'3초 안에 확정 요청 10회 → 신호 기록 / Spark로 예매를 중단하는 연결은 후속',80,593,1120,39,24,C.mint,true);
foot(s,'이상현상 정의와 탐지로직 4쪽 원본 · 설정 없는 분석 규칙은 평가하지 않음 · 신호와 실제 차단 성과는 구분');

s=evidence(16,'실제 Live 실행 화면으로, 통과와 실패를 확인했습니다','2026-11-24 과거 Live Run 원본 / 최신 탐지 성능 아님','좌석 동시성 PASS·부하 FAIL·차단 0건을 원본 화면에서 짚기.');
caption(s,'이 화면은 11월24일 Live Run입니다. 앞의 11월27일 CSV와 다른 실행입니다.');
await pic(s,'build/evidence-run-verdict.png',70,254,490,248);
await pic(s,'build/evidence-run-suites.png',590,254,620,375);
tx(s,'좌석 동시성 통과',80,519,475,42,30,C.mint,true);
tx(s,'부하 시험 실패 · 30건 중 차단 0건',80,576,475,54,25,C.purple,true);
foot(s,'QA 및 매크로 봇 36쪽 원본 · run-20261124-003145-f7ac · 판정·집계 연결이 없던 항목은 미측정');
s=page(17,'다음 단계는, 현재 자원에서 검증 가능한 것부터 합니다','closing',45,'첫째 연결된 기록과 판정이 충분히 수신되는지부터 확인합니다. 둘째 같은 봇과 자원, 정책 버전으로 반복 시험하며 탐지율과 오탐률, 화면까지의 지연을 비교합니다. 셋째 한 서버의 자원 경합을 줄이기 위해 브라우저 동시 실행 수와 단계별 진입을 조정하고 컨테이너 메모리 상한을 검증합니다. 그래도 병목이 남으면 QA나 처리 역할부터 서버 분리를 검토합니다. 모두 현재 구조에서 순서대로 수행할 수 있는 개선안이며 완료된 성과로 표시하지 않습니다.',['S14','S06','S08'],'현실적인 후속 실행안 / 미수행 계획');
const next=[['먼저 · 연결과 측정','누락·미수신을 먼저 확인','동일 조건의 Run 반복\n탐지율·오탐률·전체 지연 측정'],['다음 · 자원 경합 완화','기존 서버에서 우선 조정','브라우저 동시 실행·진입 조절\n컨테이너 메모리 상한 검증'],['그다음 · 필요한 역할 확장','병목이 확인된 곳부터','QA 또는 처리 작업 분리 검토\n여러 공연·회차로 범위 확대']];next.forEach((d,i)=>{let x=80+i*385;line(s,x,250,340,C.purple,3);tx(s,d[0],x,275,340,70,31,C.purple,true);tx(s,d[1],x,388,340,70,28,C.ink,true);tx(s,d[2],x,500,340,110,25);});caption(s,'현재 flow는 local[2] 로컬 계산입니다. 데이터·차원 증가와 단일 서버 자원 경합을 먼저 측정합니다.');foot(s,'단일 4GiB 서버 자원 경합은 문서에 보고된 한계 · 대규모 분산 집계·최대 부하 검증은 미완료');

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
function dataTable(s,values,x,y,width,height,widths,size=22){
 const t=s.tables.add({rows:values.length,columns:values[0].length,left:x,top:y,width,height,columnWidths:widths,values});
 t.borders.assign({fill:'#DDD7E8',width:0.5,style:'solid'});
 for(let r=0;r<values.length;r++) for(let c=0;c<values[0].length;c++){
  const q=t.getCell(r,c);q.fill=r===0?'#EEE9FA':r%2===0?'#F4F2F8':'#FFFFFF';
  q.text.style={typeface:'Malgun Gothic',fontSize:size,color:r===0?'#594098':'#201D33',bold:r===0,lineSpacing:1.05,verticalAlignment:'middle'};
 }
 return t;
}
const audit=JSON.parse(await fs.readFile(root+'/build/data-audit.json','utf8'));
const scope='11월27일 run-20261127-080252-911a / 첨부 CSV 직접 집계 / 서비스 전체 성과와 구분';
const collectionLabels={behavior_events:'사용자 행동',booking_events:'예매 진행',auth_events:'인증',http_events:'HTTP 관측',raw_chunks:'분할 전송 조각',unclassified_events:'원본 미분류'};
const samples={behavior_events:'페이지 진입·이탈 / 좌석 선택',booking_events:'대기열 / 보안문자 / 예매 확정',auth_events:'로그인 성공',http_events:'서버 요청 관측',raw_chunks:'큰 이벤트를 나눈 전송 조각',unclassified_events:'정책 평가 / 요청 수신'};
s=page(101,'이번 실행에서 연결된 데이터는 1,863건입니다','process',40,'먼저 숫자의 범위를 구분하겠습니다. 11월27일 추출 작업이 스캔한 원본은 9만5755건이고, 해당 실행과 연결된 기록은1863건입니다. 실행과의 연결을 확정하지 못한453건은 따로 분리했습니다. 표는 연결된 기록을 직접 집계한 것으로6개 저장 분류에서18종 이벤트가 나왔습니다. 설계된 저장 분류는9개이지만 이 표본에서 전부 관측된 것은 아닙니다. 분할 전송104건은 사용자 행동104번이라는 뜻도 아닙니다.',['S16','S05'],scope,'위의 스캔·연계·미연계를 구분한 뒤 표의 종류와 합계를 확인.');
caption(s,'설계는 9개 저장 분류 · 이번 연계 표본은 6개 분류에서 18종의 이벤트');
for(const [i,a,b] of [[0,'95,755건','스캔한 원본'],[1,'1,863건','실행과 연결'],[2,'453건','연결 미확정 · 별도']]){
 tx(s,a,80+i*385,247,340,63,48,i===1?C.purple:C.ink,true);tx(s,b,80+i*385,309,340,34,22,C.muted);
}
const cv=[['저장 분류','기록 수','확인된 데이터 예시'],...Object.keys(collectionLabels).map(k=>[collectionLabels[k],audit.collections[k].toLocaleString()+'건',samples[k]])];
dataTable(s,cv,76,355,1128,264,[285,145,698],21);
foot(s,'11/27 추출 JSON·CSV 집계 · 미관측 분류: 성능·브라우저 오류·수집기 · 스캔 수와 연계 수는 다른 범위');
meta[101].explain+=' 전체 이벤트 종류는 '+Object.keys(audit.event_types).join(', ')+'.';

s=page(102,'44개 계정이 여러 번 행동해서, 기록은 더 많아집니다','process',40,'연결된 계정은44개지만 대기열 진입은56개의 예매 시도에서 발생했습니다. 같은 계정이 여러 번 시도할 수 있기 때문입니다. 좌석 선택158건과 확정 요청79건도44개 계정의 반복 행동을 포함합니다. 성공42건과 실패37건은 사람 수가 아니라 이벤트 수이고, 실패 기록이 있는 계정29개는 성공 계정과 겹칠 수 있습니다. 취소14건도6개 계정에서 발생했습니다. 따라서 이 표의 기록 수를 이어서 사람의 이탈률로 계산하지 않습니다.',['S16'],scope,'이벤트 수·고유 계정·고유 예매 시도 세 열을 비교.');
caption(s,'연결 계정 44개 ≠ 전체 참가자 수 · 이벤트 건수 ≠ 사람 수 · 취소 14건은 6개 계정에서 발생');
const evOrder=[['login_success','로그인 성공'],['queue_enter','대기열 진입'],['seat_select','좌석 선택'],['booking_confirm_request','확정 요청'],['booking_confirm_success','확정 성공'],['booking_confirm_fail','확정 실패']];
dataTable(s,[['행동·결과','이벤트 수','고유 계정','고유 예매 시도'],...evOrder.map(([k,l])=>{const e=audit.event_types[k];return[l,e.records+'건',e.accounts+'개',e.attempts?e.attempts+'개':'해당 없음'];})],76,266,1128,314,[360,240,240,288],24);
tx(s,'성공·실패 계정은 겹칩니다. 단계별 전환율은 같은 집계 단위로 계산해야 합니다.',80,597,1120,39,24,C.mint,true);
foot(s,'booking-flow.csv eventType별 집계 / userId·bookingAttemptId 고유값 계산 · 로그인은 예매 시도 연결 전');

s=page(103,'실패 원인은 좌석 선점, 27개 계정은 이후 성공했습니다','process',45,'확정 요청79건은 성공42건과 실패37건으로 나뉩니다. 실패37건의 오류 코드는 모두SEAT_SOLD, 즉 이미 선점된 좌석입니다. 실패한 계정은29개이고 이 중27개는 실패 뒤에 성공했습니다. 나머지2개는 이 추출 범위에서 성공 기록이 확인되지 않았습니다. 아래는 실제 같은 계정과 예매 시도에서 약1초 간격으로 좌석 선점 실패 뒤 성공한 두 기록입니다. 따라서 실패37건을37명의 최종 실패나 매크로 차단37건으로 해석하면 안 됩니다.',['S16'],scope,'오류 코드 전체 집계 → 실패 계정의 후속 성공 → 같은 계정·시도의 실제 두 행.');
caption(s,'확정 요청 79건 = 성공 42건 + 실패 37건 · 실패 원인은 모두 SEAT_SOLD');
for(const [i,a,b] of [[0,'29개','실패 기록이 있는 계정'],[1,'27개','실패 뒤 성공도 확인'],[2,'2개','성공 기록 미확인']]){
 tx(s,a,80+i*385,254,340,72,56,i===1?C.mint:C.purple,true);tx(s,b,80+i*385,329,340,35,24);
}
tx(s,'CSV 원문에서 확인한 같은 계정·시도의 두 기록 (시각 UTC)',80,390,1120,37,25,C.ink,true);
const ex=audit.example;
dataTable(s,[['계정 / 예매 시도 (축약)','발생 시각','기록','오류 코드'],...ex.map(x=>[x.userId+' / '+x.bookingAttemptId.slice(0,8)+'…',x.occurredAt.slice(11,23),x.eventType.endsWith('_fail')?'확정 실패':'확정 성공',x.errorCode||'없음'])],76,440,1128,127,[430,245,190,263],22);
tx(s,'업무상 좌석 경쟁의 결과입니다. 서버 장애나 매크로 차단 성과로 세지 않습니다.',80,588,1120,42,25,C.mint,true);
foot(s,'11/27 CSV 오류 코드·계정별 발생 시각 비교 · 2개 계정의 이후 결과는 이 추출 범위 밖에서 단정하지 않음');

s=page(104,'미분류와 미연계는, 데이터가 사라졌다는 뜻이 아닙니다','process',40,'미분류538건과 미연계453건은 다른 문제입니다. 왼쪽538건은 정책 평가277건과 요청 수신261건으로, 원본 저장 라우팅의 명시적 목록에 없는 이벤트입니다. 전부 잘못된JSON이라고 볼 수 없습니다. 오른쪽453건은 이벤트 자체는 있으나 사용자와 예매 시도ID가 모두 비어 있어 이번 실행과 연결하지 못한 기록입니다. HTTP345건, 미분류46건, 성능40건, 행동22건입니다. 이 숫자만으로 데이터 유실을 주장하지 않고, 라우팅 계약과 실행 연결 식별자를 각각 보완해야 합니다.',['S16','S05'],scope,'왼쪽 원본 저장 분류 문제와 오른쪽 실행 귀속 문제를 분리해 설명.');
caption(s,'연계된 1,863건 안의 미분류 538건 / 별도 미연계 453건은 서로 다른 범위');
tx(s,'538건 · 저장 분류를 못 붙임',80,254,540,46,31,C.purple,true);
dataTable(s,[['이벤트 이름','건수'],['prevention_evaluated','277'],['ticketing_action_received','261']],76,319,548,151,[445,103],20);
tx(s,'현재 원본 라우팅 목록에 없는 이름\n→ 분류 계약 보완 대상\n→ 모두 형식 오류라는 뜻은 아님',80,492,540,112,24);
tx(s,'453건 · 실행 연결을 못 정함',672,254,540,46,31,C.purple,true);
dataTable(s,[['기록 종류','건수'],['HTTP 관측','345'],['미분류','46'],['성능','40'],['사용자 행동','22']],670,319,534,205,[414,120],22);
tx(s,'userId·예매 시도 ID 모두 없음\n이벤트 ID는 존재 · 유실로 단정 불가',675,545,530,77,24,C.mint,true);
foot(s,'연계 CSV / unattributed.csv / raw_consumer 라우팅 대조 · 추출 상태의 decode·직렬화 실패는 각각 0건');

s=page(105,'같은 42건도, 무엇으로 나누는지에 따라 의미가 다릅니다','process',45,'성공42건을 요청79건으로 나누면53.2퍼센트로 요청 이벤트 기준 비율입니다. 성공 기록이 있는42개 계정을 연결된44개 계정으로 나누면95.5퍼센트로 계정 기준 관측 비율입니다. 둘 다 전체 서비스 성공률이나 탐지율은 아닙니다. 실제 flow 예매율은 최근 한 시간에 시작한 고유 예매 시도 중 서버 성공이 확인된 비율입니다. 아래 지표도 접속은 브라우저 활동, 체류는 종료 표본, 이동은 예매 시도를 기준으로 합니다. 탐지율에는 같은 실행의 정상·봇 정답과 판정 연결이 추가로 필요합니다.',['S16','S06','S13'],scope,'두 분모를 먼저 비교하고, 표의 집계 단위와 해석 경계를 짚기.');
caption(s,'아래 두 값은 11/27 추출 범위의 관측값입니다. 전체 서비스 성공률·탐지율이 아닙니다.');
tx(s,'42 / 79 = 53.2%',80,251,545,52,39,C.purple,true);tx(s,'확정 요청 이벤트 기준',80,307,545,33,23);
tx(s,'42 / 44 = 95.5%',675,251,535,52,39,C.mint,true);tx(s,'연결된 계정 중 성공 기록 계정',675,307,535,33,23);
dataTable(s,[['결과물','계산 기준','해석 경계'],['접속·단계','브라우저 ID + 최근 활동','사람·소켓 연결 수와 다름'],['체류 시간','종료가 관측된 단계 방문','진행 중 방문은 제외'],['이동률','예매 시도별 연결된 단계 이동','같은 방향 반복은 한 번'],['flow 예매율','최근 1시간 시작 시도 중 서버 성공','위 두 비율과 다른 기준'],['오류·지연','서버 요청·응답 관측','예매 전체 소요시간과 구분'],['이상 신호','반복·중첩·구매 관계','신호 수 ≠ 계정 수 ≠ 차단 수']],76,355,1128,270,[185,495,448],21);
foot(s,'현재 flow 지표 정의와 CSV 관측 비율 분리 · 탐지율에는 같은 Run의 정상·봇 정답표와 시스템 판정이 필요');
// Rebalance narration for 24 presented slides, retaining the fifteen-minute ceiling.
const oldSeconds={3:25,5:35,6:30,7:35,8:35,9:30,10:35,11:30,12:35,13:40,14:45,15:40,16:40,17:40,18:30};
for(const [n,sec] of Object.entries(oldSeconds))meta[n].seconds=sec;
// Original preserved slides contribute 75s; prior authored pages 525s; five data pages 210s.
// A ten-second reduction on architecture balances the complete narration at 800 seconds.
meta[5].seconds=25;

const concise={
3:'정상 사용자와 매크로가 모두 예매에 성공할 수 있어 결과만으로는 과정을 구분하기 어렵습니다. 그래서 행동·시각·서버 응답을 연결하고, 별도 봇으로 판단과 결과를 시험하는 구조를 만들었습니다. 목표는 판단 근거와 검증 기반을 만드는 것입니다.',
5:'팀 배포 문서의 원본 구조입니다. 공통 입구 Nginx 뒤에 예매 웹, Kafka와 Spark, 시스템 DB와 QA DB가 있습니다. 예매 처리와 분석, 시험 정답 저장은 역할이 다릅니다. 한 서버 안의 역할 분리이며 현재 가동 상태를 직접 점검한 화면은 아닙니다.',
7:'팀의 원본 파이프라인입니다. 예매 기록이 Kafka에 모이고 원본 저장과 Spark 분석이 각자 읽습니다. MongoDB에 결과를 저장한 뒤 관리자가 조회합니다. 전달·저장·공개·화면 표시는 서로 다른 완료입니다. 원본 작성 이후 flow의 실시간 원본 대조는 분리됐고 ingest·network 기본 주기는1초로 바뀌었습니다.',
8:'원본 처리 구간을 확대했습니다. ingest는 사용할 기록과 격리할 기록을 나누고 이상 근거를 저장합니다. network는 요청·오류·지연을 집계하고 확인한 결과를 공개합니다. 두 작업은 순서대로 통과하는 공정이 아닙니다. 원본에 적힌5초는 작성 당시 값이며 현재는 기본1초입니다.',
11:'팀 자료의 독립 QA 구조입니다. 정상과 봇의 행동만 시스템에 보내고, 판단은 읽기 전용으로 가져옵니다. 정답은 QA DB에만 둡니다. 오른쪽 원본 관계도에도 정답표·실행 기록·봇 설정이 분리돼 있습니다. 정답을 보고 맞히는 시험을 피하고 행동에 대한 판단을 나중에 비교하기 위한 구성입니다.',
18:'행동부터 원본과 분석 근거, 관리자 확인, 독립 시험을 연결했습니다. 운영자는 판단의 이유를 확인하고 개발자는 같은 조건으로 다시 검증할 수 있습니다. 모든 매크로를 막았다는 성과가 아니라, 근거를 남기고 개선을 반복할 기반을 만들었다는 가치입니다.'
};
for(const [n,v] of Object.entries(concise))meta[n].explain=v;
const details=meta[101].explain.split(' 전체 이벤트 종류는 ');
meta[101].explain=details[0];meta[101].scope+=' / 이벤트 유형 집계 상세: '+details[1];
const remapped={};for(const [key,m] of Object.entries(meta))remapped[displayed(+key)]={...m,sourceSlide:+key<100?+key:18};
await (await PresentationFile.exportPptx(p)).save(root+'/build/data-complete-authored.pptx');
await fs.writeFile(root+'/build/data-complete-meta.json',JSON.stringify(remapped,null,2));
console.log(JSON.stringify({authored:p.slides.items.length,visibleSlides:24,newDataPages:'7–11'}));
