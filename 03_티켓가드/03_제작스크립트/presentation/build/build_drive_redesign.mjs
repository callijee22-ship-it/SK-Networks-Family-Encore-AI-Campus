import fs from 'node:fs/promises';
import {Presentation,PresentationFile} from 'file:///C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root='C:/workspace/Ticket_Guard/output/presentation';
const p=Presentation.create({slideSize:{width:1280,height:720}}), meta={};
let C={ink:'#211C34',purple:'#7660D5',pale:'#F2EFFB',muted:'#686578',mint:'#078B83',mintp:'#EAF7F5',line:'#DED9EC',orange:'#AA6421',orangep:'#FFF3E3',red:'#BE4C55',redp:'#FFF0F0',white:'#FFFFFF'};
function sh(s,g,x,y,w,h,fill='none',stroke='none',lw=0){return s.shapes.add({geometry:g,position:{left:x,top:y,width:w,height:h},fill,line:{fill:stroke,width:lw},...(g==='roundRect'?{borderRadius:12}:{})});}
function t(s,txt,x,y,w,h,size=25,color=C.ink,bold=false,center=false){const q=sh(s,'textbox',x,y,w,h);q.text=txt;q.text.insets=0;q.text.style={typeface:'Malgun Gothic',fontSize:size,color,bold,lineSpacing:1.1,alignment:center?'center':'left',verticalAlignment:'middle'};return q;}
function rect(s,x,y,w,h,fill=C.pale,stroke=C.line){return sh(s,'rect',x,y,w,h,fill,stroke,1.1);}
function line(s,x,y,w,color=C.line,h=2){sh(s,'rect',x,y,w,h,color);}
function ar(s,x,y,w=38,color=C.purple){sh(s,'rightArrow',x,y,w,18,color);}
function down(s,x,y,h=33,color=C.purple){sh(s,'downArrow',x,y,18,h,color);}
function circle(s,label,x,y,color=C.purple){sh(s,'ellipse',x,y,34,34,color);t(s,label,x,y,34,34,21,C.white,true,true);}
function paper(s,head,body,x,y,w=240,h=135,color=C.purple){rect(s,x,y,w,h,C.white,color);sh(s,'rect',x,y,6,h,color);const narrow=w<100, inset=narrow?10:18;t(s,head,x+inset,y+12,w-inset-8,32,narrow?20:25,color,true);t(s,body,x+inset,y+48,w-inset-8,h-58,narrow?18:23,C.ink);}
function node(s,head,body,x,y,w=210,h=104,color=C.purple){rect(s,x,y,w,h,color===C.mint?C.mintp:C.pale,color);t(s,head,x+12,y+10,w-24,33,27,color,true,true);t(s,body,x+12,y+49,w-24,h-55,22,C.ink,false,true);}
function footer(s,txt){t(s,txt,72,635,1136,33,17,C.muted);}
function browser(s,x,y,w=245,h=210){rect(s,x,y,w,h,C.white,C.line);sh(s,'rect',x+1,y+1,w-2,28,C.pale);for(let i=0;i<3;i++)sh(s,'ellipse',x+12+i*15,y+10,7,7,C.purple);t(s,'BLUE HOUR · 좌석 선택',x+15,y+42,w-30,33,22,C.ink,true);for(let i=0;i<3;i++)for(let j=0;j<4;j++){const sel=i===1&&j===2;rect(s,x+24+j*47,y+90+i*33,35,25,sel?C.purple:C.pale,sel?C.purple:C.line);if(sel)t(s,'D7',x+24+j*47,y+90+i*33,35,25,16,C.white,true,true);}t(s,'선택한 좌석  D7',x+15,y+h-40,w-30,28,23,C.purple,true,true);}
function db(s,name,desc,x,y,w=260,h=95,color=C.mint){sh(s,'can',x,y,w,h,color===C.mint?C.mintp:C.pale,color,1.5);t(s,name,x+12,y+16,w-24,32,25,color,true,true);t(s,desc,x+12,y+51,w-24,29,20,C.ink,false,true);}
const light={ink:'#201D33',purple:'#7552D9',pale:'#F1EDFC',muted:'#655F77',mint:'#087C76',mintp:'#E8F5F2',line:'#DCD6E8',orange:'#AA6421',orangep:'#FFF3E3',red:'#BE4C55',redp:'#FFF0F0',white:'#FFFFFF',bg:'#FAF9FC'};
const dark={ink:'#F4F2FA',purple:'#B59BFF',pale:'#201D30',muted:'#B6B0C6',mint:'#50DDCF',mintp:'#142B2A',line:'#383344',orange:'#F3BF79',orangep:'#35281B',red:'#FF98A3',redp:'#39212B',white:'#16151E',bg:'#0F1017'};
function page(n,title,section,explain,source){
 C=[6,8,9,13,15,16,20].includes(n)?dark:light;
 const s=p.slides.add();s.background.fill=C.bg;
 sh(s,'rect',0,0,1280,720,C.bg); // opaque foundation replaces the prior binder decoration
 t(s,'TICKETGUARD',64,35,270,28,19,C.purple,true);
 t(s,section,380,35,780,28,18,C.muted,false,false);
 t(s,String(n).padStart(2,'0'),1160,35,56,28,19,C.muted,false,true);
 line(s,64,81,1152,C.line,1);t(s,title,72,115,1136,91,42,C.ink,true);
 line(s,72,683,1136,C.line,1);line(s,72,683,1136*Math.min(n,18)/18,C.purple,3);
 t(s,n<5?'01  문제와 팀':n<11?'02  기록이 이동하는 길':n<18?'03  검증과 결과':n===18?'04  가치와 다음 단계':'부록  추가 근거',72,692,1090,21,14,C.muted);
 meta[n]={title,explain,source,generatedIndex:p.slides.items.length,dark:C===dark};return s;
}
let s;
s=page(3,'같은 “예매 성공”도, 과정은 다를 수 있습니다','서론 · 우리가 풀고 싶은 문제','두 사람 모두 예매했지만 한 명은 차례대로 진행했고 다른 한 명은 같은 행동을 반복했을 수 있습니다. 성공 여부만으로는 이 차이가 보이지 않습니다. 그래서 어떤 행동이 언제 일어났고 서버가 무엇이라고 답했는지 연결합니다. 두 줄은 원리를 설명하기 위한 예시이며 실제 탐지 결과가 아닙니다.','기획서; 실제 수집 데이터 목록.pdf; README 프로젝트 목적');
t(s,'일반적인 예매',80,252,220,40,29,C.mint,true);t(s,'반복 행동 예시',80,390,220,40,29,C.purple,true);
['로그인','좌석 선택','예매 성공'].forEach((a,i)=>{node(s,a,'',340+i*290,245,230,75,C.mint);if(i<2)ar(s,580+i*290,273,35,C.mint);});
for(let i=0;i<7;i++){paper(s,'진입','반복',340+i*75,383,66,92);}
ar(s,885,418,35);node(s,'예매 성공','결과만 보면 같음',950,383,230,92);
t(s,'“무엇을 샀나?”에 “어떻게 움직였나?”를 더합니다',80,535,1110,60,32,C.ink,true,true);footer(s,'두 행동은 설명용 예시 · 빠르다는 이유 하나만으로 매크로라고 판정하지 않음');

s=page(4,'만드는 사람 · 연결하는 사람 · 검증하는 사람','서론 · 팀원 소개','류지예 팀장은 웹과 관리자 화면, 웹 기능과 문서화를 맡았습니다. 홍석환 팀원은 MongoDB와 Kafka, Spark의 연결 및 이상탐지와 지표를 맡았습니다. 설호현 팀원은 QA와 매크로봇, QA DB와 AWS·Terraform 실행 환경을 맡았습니다. 기획과 전체 흐름을 함께 정하고 각 영역을 연결했습니다.','README 팀원 소개; Drive QA 인프라 해설서; 사용자 팀 역할 자료');
const members=[['류지예','웹 · 관리자 화면','예매 화면과 웹 기능\n관리자 UI · 문서화'],['홍석환','데이터 · 분석','Kafka · Spark · MongoDB\n이상탐지 · 관리자 지표'],['설호현','QA · 실행 환경','자동 시험 · 매크로봇\nQA DB · AWS · Terraform']];
members.forEach((m,i)=>{const x=80+i*385;t(s,String(i+1).padStart(2,'0'),x,245,100,65,55,C.purple,true);line(s,x,324,340,C.line);t(s,m[0],x,351,340,57,43,C.ink,true);t(s,m[1],x,424,340,40,27,C.purple,true);t(s,m[2],x,489,340,100,26,C.ink);});
footer(s,'전체 기획·서비스 흐름은 공동 논의 · 각 구현을 연결해 예매 → 분석 → 독립 시험으로 구성');

s=page(5,'좌석을 확정하는 길과, 기록을 보는 길을 나눴습니다','서론 · 서비스와 분석의 관계','사용자가 예매 버튼을 누르면 웹 서버가 남은 좌석과 순서를 확인하고 예매 DB에 확정 결과를 저장합니다. 이것이 티켓을 실제로 사는 길입니다. 한편 클릭과 서버 처리 결과를 기록해 분석 쪽으로 보냅니다. 분석은 기록을 읽는 별도 작업이며 좌석을 확정하는 주체가 아닙니다.','docs/architecture.md 업무·분석 분리; web/services.py; docs/mongodb-state.md');
browser(s,80,285,245,235);t(s,'사용자',80,240,245,35,26,C.ink,true,true);
ar(s,347,348,45);line(s,392,356,22,C.line,3);line(s,412,329,3,C.line,200);ar(s,414,329,30,C.mint);ar(s,414,520,30,C.purple);
t(s,'① 실제 예매',445,232,250,36,27,C.mint,true);node(s,'웹 서버','좌석이 남았는지 확인',445,285,285,107,C.mint);ar(s,750,329,38,C.mint);db(s,'예매 DB','좌석·재고·확정 결과',810,287,340,105,C.mint);
t(s,'② 행동 기록 분석',445,424,330,36,27,C.purple,true);node(s,'기록 만들기','D7 선택 / 확정 성공',445,474,285,107);ar(s,750,517,38);node(s,'전달 → 계산 → 화면','예매 과정을 나중에 확인',810,474,340,107);
footer(s,'예매 성공은 웹 서버와 예매 DB가 결정 · Kafka와 Spark는 행동 기록의 전달·분석을 담당');

s=page(6,'우리가 만든 프로그램은, AWS 서버 안에서 함께 움직입니다','과정 · 실제 실행 환경','사용자는 브라우저로 들어오고 서버의 입구인 Nginx가 예매 웹과 관리자·QA 화면으로 연결합니다. 문서 기준 AWS 서버 한 대 안에 웹, Kafka, Spark와 여러 MongoDB가 별도 프로그램 묶음으로 실행됩니다. 이 묶음을 컨테이너라고 부릅니다. QA도 같은 웹에 시험 요청을 보내지만 정답은 별도 QA DB에 보관합니다. 서버 한 대의 자원을 공유하므로 역할별 DB 분리가 곧 물리 서버 분리라는 뜻은 아닙니다.','Drive TicketGuard_QA인프라해설서.pdf 13~14쪽; compose 구성; 배포 문서 기준이며 현재 AWS 콘솔 실시간 조회 아님');
browser(s,72,277,220,225);t(s,'사용자 PC',72,230,220,35,27,C.ink,true,true);ar(s,303,361,34);
rect(s,355,229,850,380,C.white,C.line);t(s,'AWS 서버 한 대  /  내부 프로그램을 역할별로 분리',378,244,800,35,25,C.purple,true);
node(s,'공통 입구','Nginx · 요청을 분배',382,318,230,100,C.mint);ar(s,626,358,30,C.mint);node(s,'예매 웹','클릭 접수 · 예매 처리',674,318,240,100);node(s,'관리자 · QA','조회 / 시험 실행',950,318,230,100);
down(s,782,427,28);down(s,1053,427,28,C.mint);node(s,'Kafka → Spark','기록 전달 → 정리·계산',382,478,440,92);db(s,'MongoDB','업무 / 원본 / 분석 / QA 구분',850,476,330,96,C.mint);
footer(s,'문서 기준: AWS EC2 + Docker Compose · DB는 외부에 직접 공개하지 않음 · 현재 배포 상태 실시간 검증은 별도');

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

s=page(11,'매크로를 한 종류로 보지 않고, 행동별로 나눠 시험합니다','과정 · 실제 구현된 봇 7종','봇은 무조건 빠르기만 한 프로그램이 아닙니다. A는 빠른 요청, B는 사람처럼 느리지만 일정한 간격, C는 실제 브라우저 자동 클릭, D는 여러 창 동시 진입입니다. E는 보안문자 오답과 새로 받기, F는 대기열 취소와 재진입, G는 기기 정보 변경을 시험합니다. 아래 E·F·G는 행동 순서를 구체적으로 보여줍니다. 봇 유형과 행동은 시험 설정이지 탐지 성과가 아닙니다.','Drive TicketGuard_QA 및 매크로 봇.pdf; QA 인프라 해설서.pdf 5쪽; QA 구현.pdf 11쪽');
const botTypes=[['A','빠른 요청'],['B','일정한 간격'],['C','자동 클릭'],['D','여러 창']];
botTypes.forEach((a,i)=>{let x=80+i*285;circle(s,a[0],x,247);t(s,a[1],x+45,245,220,40,26,C.ink,true);});
const examples=[['E · 보안문자 반복','오답 → 새 문제 → 반복 → 정답','오답·새로 받기를 각 4회'],['F · 대기열 재진입','진입 → 취소 → 다시 진입','취소 3회 뒤 마지막 예매'],['G · 기기 정보 변경','실행마다 다른 브라우저 정보','접속 주소 분산과는 다름']];
examples.forEach((d,i)=>{let y=328+i*94;line(s,80,y,1110,C.line);t(s,d[0],80,y+15,285,40,27,C.purple,true);t(s,d[1],390,y+13,800,38,27,C.ink);t(s,d[2],390,y+53,800,30,21,C.muted);});
footer(s,'A·B·E·F·G는 HTTP 방식, C·D는 실제 브라우저 방식 · 세부 봇 설정은 QA에서만 관리');

s=page(12,'시험 담당은 정답을 갖고, 시스템은 행동만 보고 판단합니다','과정 · QA와 시스템의 독립 구조','시험 시작 전에 정상과 봇 역할을 정답표로 저장합니다. 정답표는 QA DB 안에만 남기고 시스템에는 보내지 않습니다. 시험용 사용자는 일반 사용자와 같은 웹을 이용합니다. 시스템이 남긴 판단을 QA가 읽기 전용으로 가져와 정답과 비교합니다. 정답이 봇인데 못 찾으면 미탐, 정상인데 잘못 의심하면 오탐입니다. 기록을 못 읽은 상태를 정상 0건으로 채우지 않습니다.','Drive TicketGuard_QA인프라해설서.pdf 3~4쪽; PR #77; QA 및 매크로 봇.pdf');
rect(s,80,248,420,260,C.white,C.purple);t(s,'시험 담당 · QA',100,263,380,40,29,C.purple,true);paper(s,'정답표는 여기만 보관','A = 정상 / B = 봇',105,329,365,105,C.mint);t(s,'시험할 행동을 실행',105,456,365,32,24,C.ink);
rect(s,790,248,400,260,C.white,C.mint);t(s,'TicketGuard 시스템',810,263,360,40,29,C.mint,true);t(s,'예매 웹 → Kafka → Spark\n행동으로 판단 → 결과 DB',813,337,350,90,27,C.ink);t(s,'정답표는 받지 않음',813,455,350,32,24,C.mint,true);
ar(s,526,324,230,C.purple);t(s,'예매 요청과 행동',520,278,245,34,23,C.purple,true,true);
sh(s,'leftArrow',526,441,230,18,C.mint);t(s,'판단 기록 읽기만',520,476,245,34,23,C.mint,true,true);
t(s,'나중에 채점',80,551,235,45,29,C.purple,true);t(s,'봇을 놓침 = 미탐     정상 사용자를 잘못 의심 = 오탐',325,551,870,45,27,C.ink,true);
footer(s,'정답·봇 설정은 QA DB에만 보관 · 차단과 예매 전 시험 탈락은 구분 · 판정 미수신은 정상으로 간주하지 않음');

s=page(13,'요청을 즉시 제한하는 규칙과, 행동을 분석하는 규칙이 있습니다','과정 · 서버 정책 / 관찰 / 분석','웹 서버는 예매 요청 시점에 정해진 정책을 검사하고 필요하면 제한합니다. 예를 들어 집계 대상 새 시도가 2초에 10개면 5분 제한 조건입니다. 별도로 flow는 같은 시도의 확정 요청이 기본 3초 안에 10번 들어오는지 관찰합니다. ingest는 요청 겹침, 짧은 재시도 간격, 다른 페이지 요청, 빠른 완료, 반복 구매와 수량을 분석합니다. 설정이 없는 분석 규칙은 평가하지 않으며 신호만으로 실제 사람의 의도를 확정하지 않습니다.','Drive 이상현상 정의와 탐지로직.pdf 4·7·10~17쪽; pipeline/docs/user_flow.md 최신 변경');
const rules=[['웹 서버','지금 이 요청을 허용할까?','새 예매 시도 2초 내 10개','조건 충족 시 5분 제한',C.mint],['flow 관찰','확정 요청이 몰리고 있나?','같은 시도에서 기본 3초 내 10회','신호·근거 기록, 직접 차단 안 함',C.purple],['ingest 분석','여러 행동의 관계가 이상한가?','요청 겹침 · 반복 · 빠른 구매','설정된 규칙으로 신호·근거 기록',C.orange]];
rules.forEach((d,i)=>{const x=80+i*385;line(s,x,248,340,d[4],4);t(s,d[0],x,268,340,43,34,d[4],true);t(s,d[1],x,331,340,75,27,C.ink,true);t(s,d[2],x,444,340,75,25,C.ink);t(s,d[3],x,546,340,57,23,d[4],true);});
footer(s,'정책 조건·기본 설정을 보여주는 예시 · 행동 신호와 실제 제한은 다른 결과 · 탐지 성공률 측정값이 아님');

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

s=page(17,'50명 시험에서는 예매 동작과 기록 전달을 확인했습니다','과정 · 이전 실제 시험 결과','이 페이지는 이전 4주차 50명 시험입니다. 정상 35명 중 27명과 봇 15명이 예매했고 정상 8명은 선호 좌석이 소진됐습니다. 좌석 클릭 441건과 서버 이벤트 799건의 전달을 확인했습니다. p95 36ms는 발생부터 Kafka 도착까지만의 지연입니다. 봇도 예매했으므로 탐지 성공률로 해석할 수 없습니다. 이번에 가져온 11월 27일 실험 CSV는 다른 자료여서 부록에서 별도로 보여줍니다.','Drive TicketGuard_QA구현.pdf 10~11쪽; 이전 50명 실행 / 새 CSV 추출과 구분');
footer(s,'이전 50명 시험 · 서버 이벤트 799건 누락·중복 0 · 봇 15명도 완료 · p95는 발생 → Kafka 도착 구간');

s=page(18,'다음 검증은 “더 정확하게 · 더 오래 · 더 넓게”입니다','마무리 · 가치와 현실적인 다음 단계','가치는 웹 행동과 기록 보관, 분석과 독립 시험을 하나로 연결한 점입니다. 자료에서는 한 대 서버의 자원 경합과 많은 브라우저 실행 시 무응답 문제가 보고돼 있습니다. 서버 자원을 나누고 역할을 분리하는 것이 다음 과제입니다. 동일 조건의 탐지율과 오탐률, 관리자 화면까지의 전체 지연, 다양한 공연과 회차의 부하·복구를 검증해야 합니다. 현재 문서의 구성과 실제 운영 상태, 표본 검증을 구분해 설명합니다.','Drive QA 인프라 해설서.pdf 18~20쪽; 최신 main의 한계; 추가 Live 검증 필요');
t(s,'행동을 남기고, 근거를 확인하고, 시험으로 비교합니다.',80,240,1100,73,36,C.purple,true);
const future=[['더 정확하게','같은 조건으로 탐지율·오탐률 비교','판정이 없으면 측정 불가로 구분'],['더 오래','서버 자원과 역할 분리 검증','많은 브라우저·작업의 자원 경합 완화'],['더 넓게','여러 공연·회차와 장애 상황 시험','화면까지의 전체 지연·복구 확인']];
future.forEach((d,i)=>{let x=80+i*385;line(s,x,369,340,C.purple,3);t(s,d[0],x,395,340,49,34,C.ink,true);t(s,d[1],x,467,340,80,26,C.ink);t(s,d[2],x,561,340,47,21,C.muted);});footer(s,'서버 자원 대응과 역할 분리는 개선 과제 · 현재 자료만으로 대규모 처리·완전한 장애 복구를 입증하지 않음');

s=page(20,'11월 27일 추출 파일에는, 무엇이 실제로 남아 있을까요?','부록 · 최신 실험 자료 확인','실험 결과 폴더의 추출 상태는 95755개를 스캔하고 예매 흐름에 1863개 기록을 연결했으며 미연계 기록은 453개라고 기록합니다. users.csv에는 연계 계정 44개가 있습니다. 아래 막대는 예매 흐름 CSV에서 센 이벤트 기록 수입니다. 좌석 클릭은 반복할 수 있고 확정 실패도 재시도마다 남으므로 사람 수나 단계별 통과 인원으로 해석하면 안 됩니다. 이 파일만으로 탐지율이나 미연계 원인을 계산할 수 없습니다.','Drive 매크로봇 실험 결과/booking-flow.csv, users.csv, extraction-status.json, unattributed.csv; 2026-11-27 추출');
t(s,'1,863',80,231,390,89,79,C.mint,true);t(s,'예매 흐름에 연결된 기록',85,328,410,39,26,C.ink);t(s,'453',80,403,390,83,70,C.purple,true);t(s,'식별자에 연결하지 못한 기록',85,496,420,39,25,C.ink);
s.charts.add('bar',{position:{left:550,top:236,width:650,height:347},title:'추출된 이벤트 기록 수 (건)',titleTextStyle:{typeface:'Malgun Gothic',fontSize:25,color:C.ink,bold:true},categories:['좌석 선택','확정 요청','확정 성공','확정 실패'],series:[{name:'기록',values:[158,79,42,37],fill:C.mint}],barOptions:{direction:'column',grouping:'clustered',gapWidth:120},hasLegend:false,xAxis:{textStyle:{typeface:'Malgun Gothic',fontSize:21,color:C.ink},majorGridlines:null},yAxis:{min:0,max:180,majorUnit:60,textStyle:{typeface:'Malgun Gothic',fontSize:18,color:C.muted},majorGridlines:{fill:C.line,width:1}},dataLabels:{showValue:true,position:'outEnd',textStyle:{typeface:'Malgun Gothic',fontSize:25,bold:true,color:C.ink}}});
footer(s,'스캔 95,755건에서 추출된 범위 · 연계 계정 44개 ≠ 전체 참가자 수 · 그래프는 기록 건수이며 탐지율·사람 수가 아님');

// Remove the zero-height explanatory placeholder from overview; use only the explicit outcome label.
const out=root+'/build/drive-redesign-diagrams.pptx';
await (await PresentationFile.exportPptx(p)).save(out);
await fs.writeFile(root+'/build/drive-redesign-meta.json',JSON.stringify(meta,null,2));
console.log(JSON.stringify({path:out,slides:p.slides.items.length}));
