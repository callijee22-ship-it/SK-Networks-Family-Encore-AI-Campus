import fs from 'node:fs/promises';
import {Presentation,PresentationFile} from 'file:///C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root='C:/workspace/Ticket_Guard/output/presentation';
const p=Presentation.create({slideSize:{width:1280,height:720}}), meta={};
const C={ink:'#211C34',purple:'#7660D5',pale:'#F2EFFB',muted:'#686578',mint:'#078B83',mintp:'#EAF7F5',line:'#DED9EC',orange:'#AA6421',orangep:'#FFF3E3',red:'#BE4C55',redp:'#FFF0F0',white:'#FFFFFF'};
function sh(s,g,x,y,w,h,fill='none',stroke='none',lw=0){return s.shapes.add({geometry:g,position:{left:x,top:y,width:w,height:h},fill,line:{fill:stroke,width:lw},...(g==='roundRect'?{borderRadius:12}:{})});}
function t(s,txt,x,y,w,h,size=25,color=C.ink,bold=false,center=false){const q=sh(s,'textbox',x,y,w,h);q.text=txt;q.text.insets=0;q.text.style={typeface:'Malgun Gothic',fontSize:size,color,bold,lineSpacing:1.1,alignment:center?'center':'left',verticalAlignment:'middle'};return q;}
function rect(s,x,y,w,h,fill=C.pale,stroke=C.line){return sh(s,'roundRect',x,y,w,h,fill,stroke,1.3);}
function line(s,x,y,w,color=C.line,h=2){sh(s,'rect',x,y,w,h,color);}
function ar(s,x,y,w=38,color=C.purple){sh(s,'rightArrow',x,y,w,18,color);}
function down(s,x,y,h=33,color=C.purple){sh(s,'downArrow',x,y,18,h,color);}
function circle(s,label,x,y,color=C.purple){sh(s,'ellipse',x,y,34,34,color);t(s,label,x,y,34,34,21,C.white,true,true);}
function paper(s,head,body,x,y,w=240,h=135,color=C.purple){rect(s,x,y,w,h,C.white,color);sh(s,'rect',x,y,6,h,color);const narrow=w<100, inset=narrow?10:18;t(s,head,x+inset,y+12,w-inset-8,32,narrow?20:25,color,true);t(s,body,x+inset,y+48,w-inset-8,h-58,narrow?18:23,C.ink);}
function node(s,head,body,x,y,w=210,h=104,color=C.purple){rect(s,x,y,w,h,color===C.mint?C.mintp:C.pale,color);t(s,head,x+12,y+10,w-24,33,27,color,true,true);t(s,body,x+12,y+49,w-24,h-55,22,C.ink,false,true);}
function footer(s,txt){t(s,txt,72,626,1136,31,18,C.muted);}
function browser(s,x,y,w=245,h=210){rect(s,x,y,w,h,C.white,C.line);sh(s,'rect',x+1,y+1,w-2,28,C.pale);for(let i=0;i<3;i++)sh(s,'ellipse',x+12+i*15,y+10,7,7,C.purple);t(s,'BLUE HOUR · 좌석 선택',x+15,y+42,w-30,33,22,C.ink,true);for(let i=0;i<3;i++)for(let j=0;j<4;j++){const sel=i===1&&j===2;rect(s,x+24+j*47,y+90+i*33,35,25,sel?C.purple:C.pale,sel?C.purple:C.line);if(sel)t(s,'D7',x+24+j*47,y+90+i*33,35,25,16,C.white,true,true);}t(s,'선택한 좌석  D7',x+15,y+h-40,w-30,28,23,C.purple,true,true);}
function db(s,name,desc,x,y,w=260,h=95,color=C.mint){sh(s,'can',x,y,w,h,color===C.mint?C.mintp:C.pale,color,1.5);t(s,name,x+12,y+16,w-24,32,25,color,true,true);t(s,desc,x+12,y+51,w-24,29,20,C.ink,false,true);}
function page(n,title,section,explain,source){const s=p.slides.add();s.background.fill=C.white;t(s,section,72,98,1050,27,18,C.purple,true);t(s,String(n).padStart(2,'0'),1150,98,60,27,18,C.muted,false,true);t(s,title,72,145,1136,65,39,C.ink,true);meta[n]={title,explain,source};return s;}
let s;
s=page(3,'같은 “예매 성공”도, 과정은 다를 수 있습니다','서론 · 우리가 풀고 싶은 문제','두 사람 모두 예매했지만 한 명은 차례대로 진행했고 다른 한 명은 같은 행동을 반복했을 수 있습니다. 성공 여부만으로는 이 차이가 보이지 않습니다. 그래서 어떤 행동이 언제 일어났고 서버가 무엇이라고 답했는지 연결합니다. 두 줄은 원리를 설명하기 위한 예시이며 실제 탐지 결과가 아닙니다.','기획서; 실제 수집 데이터 목록.pdf; README 프로젝트 목적');
t(s,'일반적인 예매',80,252,220,40,29,C.mint,true);t(s,'반복 행동 예시',80,390,220,40,29,C.purple,true);
['로그인','좌석 선택','예매 성공'].forEach((a,i)=>{node(s,a,'',340+i*290,245,230,75,C.mint);if(i<2)ar(s,580+i*290,273,35,C.mint);});
for(let i=0;i<7;i++){paper(s,'진입','반복',340+i*75,383,66,92);}
ar(s,885,418,35);node(s,'예매 성공','결과만 보면 같음',950,383,230,92);
t(s,'“무엇을 샀나?”에 “어떻게 움직였나?”를 더합니다',80,535,1110,60,32,C.ink,true,true);footer(s,'두 행동은 설명용 예시 · 빠르다는 이유 하나만으로 매크로라고 판정하지 않음');

s=page(5,'좌석을 확정하는 길과, 기록을 보는 길을 나눴습니다','서론 · 서비스와 분석의 관계','사용자가 예매 버튼을 누르면 웹 서버가 남은 좌석과 순서를 확인하고 예매 DB에 확정 결과를 저장합니다. 이것이 티켓을 실제로 사는 길입니다. 한편 클릭과 서버 처리 결과를 기록해 분석 쪽으로 보냅니다. 분석은 기록을 읽는 별도 작업이며 좌석을 확정하는 주체가 아닙니다.','docs/architecture.md 업무·분석 분리; web/services.py; docs/mongodb-state.md');
browser(s,80,285,245,235);t(s,'사용자',80,240,245,35,26,C.ink,true,true);
ar(s,347,348,45);line(s,392,356,22,C.line,3);line(s,412,329,3,C.line,200);ar(s,414,329,30,C.mint);ar(s,414,520,30,C.purple);
t(s,'① 실제 예매',445,232,250,36,27,C.mint,true);node(s,'웹 서버','좌석이 남았는지 확인',445,285,285,107,C.mint);ar(s,750,329,38,C.mint);db(s,'예매 DB','좌석·재고·확정 결과',810,287,340,105,C.mint);
t(s,'② 행동 기록 분석',445,424,330,36,27,C.purple,true);node(s,'기록 만들기','D7 선택 / 확정 성공',445,474,285,107);ar(s,750,517,38);node(s,'전달 → 계산 → 화면','예매 과정을 나중에 확인',810,474,340,107);
footer(s,'예매 성공은 웹 서버와 예매 DB가 결정 · Kafka와 Spark는 행동 기록의 전달·분석을 담당');

s=page(6,'파이프라인은 “기록이 이동하고 바뀌는 길”입니다','과정 · 전체 구조를 한눈에','좌석 선택과 예매 성공은 기록이 되어 웹 서버를 거쳐 Kafka에 도착합니다. Kafka 뒤에서는 원본 보관 담당과 분석 담당이 같은 기록을 각각 읽습니다. 원본은 당시 받은 내용을 보관하고 분석은 사용할 정보를 추려 단계와 요청 상태를 계산합니다. 계산 결과는 DB에 저장한 뒤 관리자 화면에서 읽습니다. 아래 원본은 Spark를 통과한 결과가 아니라 별도 경로로 보관됩니다.','db구성 분기 로직.png; kafka-spark 파이프라인.png; pipeline/docs/user_flow.md 최신 변경 반영');
node(s,'예매 화면','D7 선택',76,262,165,110);ar(s,252,304,30);node(s,'웹 서버','기록 접수·확인',294,262,187,110);ar(s,490,304,30);node(s,'Kafka','기록을 순서대로 보관',535,262,235,110);
line(s,784,308,3,C.purple,252);line(s,770,308,15,C.purple,3);ar(s,787,301,37);node(s,'분석 담당 · Spark','정리 / 단계·오류 계산',840,262,350,110);
ar(s,787,550,37,C.mint);node(s,'원본 보관 → 원본 DB','받은 원문 + Kafka 위치',840,510,350,95,C.mint);
// Keep the outcome next to its producing path, while original storage is a separate branch.
down(s,1005,379,25);db(s,'결과 DB','계산된 값',840,414,155,80,C.purple);ar(s,1006,445,29);node(s,'관리자','화면 조회',1046,414,145,80,C.mint);
paper(s,'이동하는 것은 “기록”','D7 선택 · 발생 시각 · 예매 시도 번호',76,462,670,115);
footer(s,'위는 분석, 아래는 원본 보관 · 둘이 같은 기록을 각각 읽음 · DB는 정보를 저장하는 장소');

s=page(7,'한 번의 D7 클릭이, 이런 기록으로 남습니다','과정 · 실제 수집 자료로 확대','첨부 통신 기록에서 실제로 D7 좌석을 선택한 장면을 확인했습니다. 화면에서 클릭하면 좌석 선택이라는 행동 이름과 D7이라는 값, 행동이 일어난 시각이 기록됩니다. 예매 진행은 같은 시도 번호로 연결하고, 서버의 확정 성공 응답과 예매 내역으로 결과를 확인합니다. 클릭 기록만으로 구매 성공을 단정하지 않습니다.','실제 수집 데이터 목록.pdf 1~5쪽 · 2026-11-05 HAR 관측; 입력-kafka 데이터 형태.pdf');
browser(s,78,265,285,245);ar(s,385,370,50);paper(s,'클릭 기록 · 실제 자료','행동  seat_select\n좌석  D7\n시각  11:26:41.809',460,263,350,247);
ar(s,830,370,38);paper(s,'서버에서 결과 확인','예매 시도  96b624c9…\n좌석  D7 · 인원 1명\n예매번호  TG-C86B…',889,263,320,247,C.mint);
t(s,'클릭했다고 구매된 것은 아닙니다. 서버의 확정 결과까지 연결합니다.',78,548,1130,47,27,C.ink,true,true);footer(s,'실제 관측 예시: 2026-11-05 · 긴 식별자는 화면에서 축약 · 클릭과 확정은 서로 다른 기록');

s=page(8,'같은 기록을, 보관 담당과 분석 담당이 각각 읽습니다','과정 · Kafka에서 갈라지는 두 길','Kafka는 기록을 받은 순서대로 보관합니다. 여기의 101번과 102번은 설명용 번호입니다. 보관 담당은 원문을 DB에 넣고 어디까지 저장했는지 표시합니다. 분석 담당은 자기 진행 위치를 따로 관리합니다. 보관 담당이 읽었다고 분석 담당이 읽을 기록이 사라지는 방식은 아닙니다. 실제 Kafka 위치는 파티션과 offset으로 나뉩니다.','db구성 분기 로직.png; raw_consumer/README.md; pipeline/user_flow/runtime.py 별도 소비 그룹');
t(s,'Kafka 안의 기록',78,235,300,35,27,C.purple,true);['101 · D7 선택','102 · 확정 성공','103 · 다음 행동'].forEach((a,i)=>paper(s,a,'원문과 순서가 남음',80+i*374,287,335,104));
line(s,245,419,574,C.line);line(s,637,393,2,C.line,26);down(s,245,419,30,C.mint);down(s,810,419,30);
node(s,'원본 보관 담당','원문 → 종류별 원본 DB',80,462,490,108,C.mint);node(s,'분석 담당 · Spark','같은 기록 → 단계·오류 계산',680,462,490,108);
t(s,'자기 저장 위치를 따로 표시',85,577,480,30,21,C.mint,false,true);t(s,'자기 분석 위치를 따로 표시',685,577,480,30,21,C.purple,false,true);footer(s,'기록 번호 101~103은 설명용 · 실제 위치는 partition + offset · 서로 다른 소비 그룹으로 읽음');

s=page(9,'분석 담당은 같은 기록에서 세 가지 답을 찾습니다','과정 · 입력이 어떤 결과로 바뀌나','정리 담당은 정보가 제대로 들어왔는지 확인하고 이상한 형식의 자료는 별도로 보관합니다. 사용자 흐름 담당은 같은 예매 시도의 대기열 진입과 확정 성공 기록으로 완료 여부를 계산합니다. 네트워크 담당은 서버 요청과 응답 기록으로 오류나 지연을 셉니다. 이들은 한 줄로 차례차례 통과하는 세 공정이 아니라 Kafka를 읽는 별도 작업입니다.','pipeline/main.py; pipeline/docs/user_flow.md; pipeline/docs/network_status.md');
const rows=[['좌석 선택 기록','정리 · ingest','형식 확인 → 분석용 보관','행동·시각·D7이 들어 있음'],['진입 기록 + 확정 기록','사용자 흐름 · flow','그 예매 시도는 “완료”','예매 시도 번호가 같음'],['서버 요청 기록','요청 상태 · network','서버 오류로 집계','서버가 오류로 응답한 예시']];
rows.forEach((d,i)=>{let y=251+i*117;paper(s,d[0],d[3],80,y,350,90);ar(s,443,y+34,35);node(s,d[1],'',495,y,280,90);ar(s,790,y+34,35);t(s,d[2],845,y+9,350,73,25,i===1?C.mint:C.ink,true);});
footer(s,'모든 행은 Kafka에서 각각 입력 · flow는 받은 기록으로 계산 · network는 원본 대조 후 계산');

s=page(10,'관리자 화면은 “계산을 마친 결과”를 읽습니다','과정 · 결과를 저장하고 보여주는 방법','분석은 먼저 새로운 결과를 만들어 DB에 저장합니다. 필요한 검사와 저장이 끝난 뒤 현재 보여줄 결과를 바꿉니다. 관리자는 이 공개된 결과를 읽습니다. 예를 들어 같은 예매 시도의 진입과 확정 성공 기록이 연결되면 완료로 계산할 수 있습니다. 화면은 이 결과들을 합쳐 보여줍니다. 그림 속 수치는 설명용이며 실제 운영 수치가 아닙니다.','pipeline/user_flow/store.py publish/read_public; 관리자 사용자 흐름 조회 · 표시값은 설명용');
paper(s,'같은 예매 시도','대기열 진입\nD7 좌석 선택\n서버 확정 성공',80,270,265,237);ar(s,366,373,38);node(s,'분석 결과 저장','이 시도 → 완료',427,285,310,101);down(s,571,396,35);node(s,'검사·저장 완료','화면이 읽을 결과로 지정',427,445,310,101,C.mint);ar(s,758,481,38,C.mint);
rect(s,820,262,370,290,C.white,C.purple);sh(s,'rect',821,263,368,38,C.pale);t(s,'관리자 화면 · 설명용',838,268,332,28,22,C.purple,true);t(s,'이 예매 시도의 진행',843,329,320,38,26,C.ink,true);t(s,'진입 → 좌석 선택 → 완료',843,388,320,43,25,C.mint,true);t(s,'관련 기록을 눌러 원인 확인',843,478,320,40,22,C.muted);
footer(s,'계산 중인 임시 결과와 공개 결과를 분리 · 관리자 화면의 DB 저장·조회는 Kafka 도착과 다른 단계');

s=page(11,'시험용 사용자를 만들어, 행동을 직접 비교합니다','과정 · 정상 역할과 매크로 역할','사람이 20개의 화면을 직접 조작하는 대신 시험용 프로그램이 예매합니다. 정상 역할은 로그인부터 확정까지 일반적인 과정을 진행합니다. 매크로 역할은 짧은 시간에 재진입하거나 여러 창을 사용하는 행동을 시험합니다. 그림의 횟수와 시간은 차이를 보여주기 위한 예시입니다. 현재 첫 설정은 20명, 10명씩 진입이며 시험 조건에 따라 바꿉니다.','QA 대시보드 작업 프로세스_20261106.png; QA 구현결과보고; PR #80 설정 기본값');
t(s,'정상 역할',80,251,210,40,28,C.mint,true);t(s,'반복 행동 역할',80,409,230,40,28,C.purple,true);
['로그인','공연 선택','대기열','좌석 선택','확정'].forEach((a,i)=>{node(s,a,'',330+i*174,248,147,77,C.mint);if(i<4)ar(s,482+i*174,276,17,C.mint);});
for(let i=0;i<8;i++)paper(s,'진입','반복',330+i*82,399,70,96);t(s,'여러 창',1010,407,175,40,26,C.purple,true);for(let i=0;i<3;i++)rect(s,1020+i*15,467+i*10,85,46,C.pale,C.purple);
t(s,'둘 다 같은 웹을 사용합니다. 다른 점은 “움직이는 방식”입니다.',80,553,1115,48,28,C.ink,true,true);footer(s,'행동 패턴은 설명용 · 첫 설정 20명 / 10명씩 진입은 검증한 최대 인원이 아니라 기본값');

s=page(12,'시험은 정답을 숨긴 채 풀고, 나중에 채점합니다','과정 · QA 검증을 쉽게 보기','시험 담당만 A가 정상 역할이고 B가 봇 역할이라는 정답을 알고 있습니다. 분석 시스템에는 이 정답표를 주지 않고 행동 기록만 줍니다. 시스템이 내린 판단과 정답을 나중에 비교합니다. 봇을 놓치면 미탐, 정상을 잘못 의심하면 오탐입니다. 정책이 막은 차단과 예매 전 브라우저가 응답하지 않은 탈락도 따로 봐야 합니다. PASS 하나로 전원이 예매했다고 말할 수 없습니다.','QA 정답표·판정 비교 구조; PR #77 차단·탈락 분리 · 인물 A/B와 판정은 설명용');
paper(s,'시험 담당의 정답표','A = 정상 역할\nB = 봇 역할',80,259,310,160,C.mint);paper(s,'시스템이 받는 자료','A와 B의 행동 기록만\n역할 정답은 전달하지 않음',470,259,350,160);ar(s,835,325,36);node(s,'시스템 판단','정상인가? 의심스러운가?',895,275,300,126);
down(s,217,432,45,C.mint);down(s,1033,432,45);rect(s,80,492,1115,100,C.pale,C.line);t(s,'나중에 비교',100,507,205,60,28,C.purple,true);t(s,'봇을 놓침 = 미탐\n정상을 잘못 의심 = 오탐',330,502,430,78,25,C.ink);t(s,'차단 ≠ 시험 탈락\n상태를 나눠 확인',845,502,320,78,25,C.mint,true);
footer(s,'정답표는 QA 내부에만 보관 · PASS여도 완료·매진·차단·탈락·오류를 함께 확인');

s=page(13,'“의심스러움”과 “실제로 막힘”은 따로 봅니다','과정 · 관찰과 조치의 차이','그림은 같은 계정이 직전 2초 동안 새 예매 시도를 10개 만드는 정책 조건을 보여줍니다. 서버는 해당 규칙에 따라 300초 제한할 수 있습니다. 별도로 분석 시스템은 행동 기록에서 관찰 근거를 남깁니다. 관리자는 무엇이 관찰됐는지와 실제 어떤 조치가 있었는지를 구분해서 확인합니다. 그림은 현재 규칙 설명이며 차단 성공을 측정한 결과가 아닙니다.','pipeline/docs/prevention.md; pipeline/docs/anomaly.md; 서버 정책 조건 예시');
t(s,'같은 계정 · 직전 2초',80,245,500,40,29,C.ink,true);for(let i=0;i<10;i++){circle(s,String(i+1),82+i*108,315,C.purple);t(s,'새 시도',68+i*108,357,65,31,18,C.muted,false,true);}line(s,80,403,1100,C.line);
node(s,'서버 정책','조건 충족 → 300초 제한',80,449,490,112,C.mint);node(s,'분석 시스템','반복 시도 → 관찰 근거 저장',700,449,490,112);t(s,'실제로 적용된 제한',80,574,490,30,23,C.mint,true,true);t(s,'관리자가 확인할 증거',700,574,490,30,23,C.purple,true,true);footer(s,'10회 / 2초 / 300초는 서버 정책 조건 · 규칙 예시와 실제 차단 성과를 구분');

s=page(14,'늦게 온 기록도, 실제 행동한 시각으로 연결합니다','과정 · 늦게 도착한 기록','실제로 10시 00분 01초에 좌석을 골랐고 03초에 예매했는데 통신 지연으로 확정 기록이 먼저 도착할 수 있습니다. 도착 순서만 보면 이상하지만 기록에 적힌 발생 시각을 보면 올바른 순서로 연결할 수 있습니다. 이 그림의 시간은 설명용입니다. 처리 범위를 벗어나거나 시각과 형식에 문제가 있으면 집계에서 제외하고 이유를 남깁니다.','실제 수집 데이터의 occurredAt; pipeline/docs/user_flow.md 지연·미래·형식 오류 처리');
t(s,'도착한 순서',80,247,225,40,28,C.orange,true);paper(s,'먼저 도착','예매 확정\n발생 시각 10:00:03',330,243,360,126,C.orange);ar(s,710,298,35,C.orange);paper(s,'나중에 도착','D7 좌석 선택\n발생 시각 10:00:01',770,243,420,126,C.orange);
t(s,'발생 시각으로 연결',80,433,240,65,27,C.mint,true);paper(s,'10:00:01','D7 좌석 선택',330,427,360,117,C.mint);ar(s,710,475,35,C.mint);paper(s,'10:00:03','예매 확정',770,427,420,117,C.mint);
t(s,'“언제 받았나?”와 “언제 일어났나?”를 구분합니다.',80,561,1110,43,28,C.ink,true,true);footer(s,'시각은 설명용 · flow 기본 1시간 + 유예 300초 · 범위 밖·미래 시각·형식 오류는 사유별 건수 기록');

s=page(15,'처리 위치를 남겨두면, 멈춘 뒤 다시 찾을 수 있습니다','과정 · 장애 복구를 실제 기록으로 보기','101번과 102번은 원리를 설명하는 기록 번호입니다. 원본을 101번까지 저장했다면 저장 성공 뒤 그 위치를 남깁니다. 102번 저장 중 멈췄다면 재시작할 때 완료 표시를 보고 다시 받습니다. 102번이 이미 저장됐어도 같은 Kafka 위치라면 중복 보관하지 않습니다. 분석 쪽도 별도 진행 정보를 사용합니다. 일부 서버 이벤트의 전송 대기함은 따로 있으며 모든 장애의 무손실을 뜻하지 않습니다.','raw_consumer/VALIDATION.md 부분 저장·재수신 시험; pipeline checkpoint; web Outbox; compose.flow.yml');
const boxes=[{x:80,h:'① 정상 처리',c:C.mint,body:'101 저장 성공\n→ 완료 위치 101 표시'},{x:470,h:'② 다음 기록에서 중단',c:C.orange,body:'102 저장 중 실패\n→ 완료 위치는 그대로'},{x:860,h:'③ 재시작 후 확인',c:C.purple,body:'101 다음부터 다시 받기\n→ 같은 위치는 중복 방지'}];
boxes.forEach(d=>{circle(s,d.h[0],d.x,248,d.c);t(s,d.h.slice(2),d.x+45,247,290,38,27,d.c,true);paper(s,'저장할 기록',d.body,d.x,315,335,174,d.c);});ar(s,427,393,30);ar(s,817,393,30);
line(s,80,520,1110,C.line);t(s,'보내기',80,548,180,33,25,C.purple,true);t(s,'실패 기록 재전송',80,587,280,31,23,C.ink);t(s,'원본 저장',470,548,180,33,25,C.mint,true);t(s,'저장 완료 위치 확인',470,587,320,31,23,C.ink);t(s,'분석',860,548,180,33,25,C.purple,true);t(s,'별도 진행 정보로 재처리',860,587,335,31,23,C.ink);footer(s,'101·102는 설명용 · 원본 부분 저장·재수신 표본 시험 확인 · 모든 장애의 무손실 복구를 보장하지 않음');

s=page(16,'한꺼번에 몰려온 기록은, 나눠 받고 묶어서 저장합니다','과정 · 튜닝이 실제로 바꾸는 것','튜닝은 기록을 처리하는 작업 단위를 조정하는 것입니다. 현재 1초마다 작업을 시작하도록 하고 Kafka에서 한 번에 읽는 양에 1000건 상한을 둡니다. ingest의 DB 쓰기는 200건씩 묶습니다. 그림은 설정을 보여주는 예시이며 실제 속도나 처리량을 측정한 결과가 아닙니다. 1초마다 시작한다고 화면까지 1초가 걸리는 것은 아닙니다.','pipeline 설정: trigger 1초, maxOffsetsPerTrigger 1000, ingest bulk 200 · 이전 비교 그래프는 이전 측정 기록');
node(s,'① 작업 시작 간격','1초마다 작업 시도',80,259,320,105);node(s,'② 이번에 받을 양','최대 1,000건',470,259,320,105);node(s,'③ DB에 쓰는 단위','200건씩 묶어 쓰기',860,259,335,105,C.mint);ar(s,418,303,32);ar(s,808,303,32);
for(let i=0;i<5;i++){paper(s,'200건','한 묶음',80+i*226,427,198,94,i<4?C.purple:C.mint);if(i<4)t(s,'+',282+i*226,455,25,34,27,C.muted,true,true);}
t(s,'작업 간격 · 입력량 · 저장 단위를 나눠 조정합니다.',80,555,1110,45,29,C.ink,true,true);footer(s,'설정 예시이며 성능 측정값이 아님 · 1초는 작업 시작 주기 · 화면까지의 전체 지연은 별도 측정 필요');

s=page(18,'기록을 따라가며, 무엇을 더 검증할지 알 수 있습니다','마무리 · 만든 것과 다음 단계','이번에 만든 것은 행동이 일어난 지점부터 원본 보관, 분석 결과, 관리자 확인, 시험 비교까지 이어지는 구조입니다. 이제 같은 조건으로 봇을 얼마나 찾고 정상 사용자를 얼마나 잘못 의심하는지 측정해야 합니다. 사용자 행동부터 관리자 화면까지 걸리는 시간과 더 긴 부하·장애 상황도 검증할 계획입니다.','현재 구현과 QA 결과·제한; 최신 성능 수치는 별도 재검증 필요');
['D7 클릭','기록 보관','계산·조회','시험으로 비교'].forEach((a,i)=>{node(s,a,'',80+i*290,263,245,88,i===3?C.mint:C.purple);if(i<3)ar(s,335+i*290,298,25);});
t(s,'이번에 연결한 것',80,398,440,44,29,C.purple,true);t(s,'행동 → 근거 → 확인 → 검증',80,465,570,65,34,C.ink,true);t(s,'다음에 확인할 것',730,398,460,44,29,C.mint,true);t(s,'봇을 얼마나 잘 찾는가?\n화면까지 얼마나 걸리는가?\n오래 실행하고 멈춰도 괜찮은가?',730,456,470,135,27,C.ink);footer(s,'프로젝트 가치: 판단의 근거를 남기고, 시험으로 확인하며 개선할 기반');

// Remove the zero-height explanatory placeholder from overview; use only the explicit outcome label.
const out=root+'/build/concrete-diagrams.pptx';
await (await PresentationFile.exportPptx(p)).save(out);
await fs.writeFile(root+'/build/concrete-diagrams-meta.json',JSON.stringify(meta,null,2));
console.log(JSON.stringify({path:out,slides:p.slides.items.length}));
