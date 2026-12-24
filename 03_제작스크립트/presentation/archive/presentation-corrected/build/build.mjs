import fs from 'node:fs/promises';
import {Presentation,PresentationFile} from 'file:///C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root='C:/workspace/Ticket_Guard/output/presentation-corrected';
const C={purple:'#7162D9',light:'#B4AFF6',pale:'#F0EEFC',ink:'#16171E',muted:'#5A5C6B',blue:'#2768CA',mint:'#0A8E83',line:'#D8D7E5'};
const p=Presentation.create({slideSize:{width:1280,height:720}});
const items=[];
const old=JSON.parse(await fs.readFile('C:/workspace/Ticket_Guard/output/presentation-15min/build/slides.json','utf8'));
function pg(title,section){let q=old[items.length];return base(title,section,q.seconds,q.script,q.source,q.qa);}
async function pic(s,path,x,y,w,h){s.images.add({blob:new Uint8Array(await fs.readFile(path)),contentType:'image/png',fit:'contain',position:{left:x,top:y,width:w,height:h},alt:path.split('/').pop()});}
function note(s,t,y=605){txt(s,t,78,y,1120,39,21,C.muted);}
function row(s,label,text,y){txt(s,label,82,y,280,42,26,C.purple,true);txt(s,text,385,y,805,72,26,C.ink);}

function shape(s,g,x,y,w,h,fill='none',stroke='none',sw=0){return s.shapes.add({geometry:g,position:{left:x,top:y,width:w,height:h},fill,line:{fill:stroke,width:sw},...(g==='roundRect'?{borderRadius:22}:{})});}
function txt(s,t,x,y,w,h,size=27,color=C.ink,bold=false){let sh=shape(s,'textbox',x,y,w,h);sh.text=t;sh.text.insets=0;sh.text.style={typeface:'Malgun Gothic',fontSize:size,color,bold,lineSpacing:1.16};return sh;}
function line(s,x,y,w,h,color=C.line){return shape(s,'rect',x,y,w,h,color);}
function base(title,section,sec,script,source,qa=false){const s=p.slides.add();s.background.fill=C.light;shape(s,'roundRect',28,42,1224,650,'#FFFFFF',C.ink,2);for(const x of [110,1154]){shape(s,'ellipse',x-5,57,26,26,'#F7F7FB',C.ink,2);shape(s,'roundRect',x,10,16,64,C.ink);shape(s,'roundRect',x+4,12,8,58,'#DBDCEC');}
const i=items.length+1;txt(s,section,78,92,1070,24,16,C.purple,true);txt(s,title,78,128,1120,68,36,C.ink,true);line(s,78,205,1120,2);txt(s,'TicketGuard',78,650,600,22,15,C.muted);txt(s,String(i).padStart(2,'0'),1132,646,60,28,20,C.purple,true);
items.push({slide:i,title,section,seconds:sec,script,source,qa});s.speakerNotes.text=`발표 권장 시간: ${sec}초\n\n${script}\n\n출처: ${source}\n기준: main ec3201e / README.md. 이번 제작은 정적 자료 구성이며 새 시스템 시험은 수행하지 않음.${qa?'\n편집 메모: README 2.10~2.11은 팀원 수정 예정. 이 슬라이드와 대본을 담당자 최신 내용으로 교체.':''}\n디자인 참고: https://www.miricanvas.com/ko/templates/presentation/1lezl 의 연보라 프레임·링 제본·흰 본문·검은 제목을 편집 가능한 도형으로 재구성.`;return s;}
function statement(s,t,y=584){line(s,78,y-14,1120,2);txt(s,t,78,y,1120,46,26,C.purple,true);}
function node(s,title,sub,x,y,w=225,h=100,color=C.purple){shape(s,'roundRect',x,y,w,h,C.pale,color,1.6);txt(s,title,x+18,y+16,w-36,35,26,color,true);txt(s,sub,x+18,y+57,w-36,h-58,20,C.muted);}
function arrow(s,x,y,w=42){shape(s,'rightArrow',x,y,w,20,C.purple);}
function columns(s,data,y=250){data.forEach((d,i)=>{const w=340,x=78+i*389;txt(s,d[0],x,y,w,46,30,C.purple,true);line(s,x,y+61,w,3,C.light);txt(s,d[1],x,y+88,w,190,25,C.ink);});}
function table(s,values,x=78,y=250,w=1120,h=270,widths){const tb=s.tables.add({rows:values.length,columns:values[0].length,left:x,top:y,width:w,height:h,values,...(widths?{columnWidths:widths}:{})});for(let r=0;r<values.length;r++)for(let c=0;c<values[0].length;c++){let cell=tb.getCell(r,c);cell.text.insets={left:14,right:14,top:10,bottom:10};cell.text.verticalAlignment='middle';cell.fill=r===0?C.purple:(r%2?C.pale:'#FFFFFF');cell.text.style={typeface:'Malgun Gothic',fontSize:24,bold:r===0,color:r===0?'#FFFFFF':C.ink,alignment:'left',verticalAlignment:'middle',lineSpacing:1.10};}tb.borders.assign({fill:C.line,width:1,style:'solid'});return tb;}
const A='C:/workspace/Ticket_Guard/output/presentation-final-hq/assets/', S='C:/workspace/Ticket_Guard/output/presentation-rebuild/sources/';let s;
s=pg('TicketGuard','1. 서론 / 프로젝트 소개');
txt(s,'예매 행동을 분석하고\n판단 근거를 확인하는 시스템',82,264,830,150,46,C.ink,true);txt(s,'예매 웹  /  Kafka · Spark · MongoDB  /  독립 QA',84,461,1080,55,27,C.purple,true);txt(s,'류지예    설호현    홍석환',84,567,850,40,25,C.muted);await pic(s,'C:/workspace/Ticket_Guard/docs/images/ticketguard-logo.png',962,272,215,215);
s=pg('구매 중 행동과 서버 결과를 함께 확인','1. 서론 / 기획 배경과 목표');
txt(s,'오픈 직후 요청 집중과 반복 행동',82,241,1100,57,35,C.purple,true);
[['예매 전','로그인과 사용자 인증'],['예매 중','대기열, 보안문자, 좌석 선택'],['예매 후','확정 결과와 조치 기록']].forEach((d,i)=>{let x=82+i*382;shape(s,'roundRect',x,338,352,131,i===1?C.pale:'#FAFAFD',i===1?C.purple:C.line,1.5);txt(s,d[0],x+18,354,316,43,29,C.purple,true);txt(s,d[1],x+18,411,316,50,22);if(i<2)arrow(s,x+357,389,22)});
txt(s,'구현 목표',82,520,250,42,28,C.purple,true);txt(s,'단계와 요청을 연결하고, 이상 신호의 사유와 조치를 조회',302,520,885,90,29,C.ink,true);
s=pg('예매 서비스와 분석·검증 환경을 함께 구현','1. 서론 / 구현 범위와 팀 역할');
row(s,'예매 웹','회원가입과 로그인, 공연 탐색, 대기열, 보안문자, 예매 확정',240);row(s,'데이터와 운영','이벤트 수집, 원본 보관, 정제와 분석, 관리자 결과 조회',340);row(s,'독립 QA','정상·매크로 트래픽, 정답표 대조, 전달·지연·복구 시험',440);
line(s,80,537,1120,2);txt(s,'류지예  웹·UI·문서     홍석환  DB·분석     설호현  봇·QA·배포',80,560,1120,50,24,C.purple,true);note(s,'Django · FastAPI · Kafka · Spark Structured Streaming · MongoDB · Docker Compose',613);
s=pg('전체 아키텍처: 수집부터 저장·공개·조회까지','2. 본론 / 전체 아키텍처');
node(s,'예매 웹','행동과 서버 이벤트',78,341,178,115);arrow(s,265,387,28);node(s,'Kafka','공통 이벤트 토픽',302,341,180,115);line(s,507,271,3,296,C.purple);line(s,482,396,25,3,C.purple);
const lanes=[['Raw Consumer','원문과 전송 위치 보관','ticketguard_raw','종류별 원본',C.mint],['Spark ingest','정제, 격리, 이상 관측','ticketguard','정제·이상 결과',C.purple],['Spark flow','원본 대조, 흐름 계산','ticketguard_flow','흐름·사전 모니터링',C.purple],['Spark network','원본 대조, 요청 집계','ticketguard','요청·오류·지연',C.purple]];
lanes.forEach((d,i)=>{const y=236+i*96;line(s,509,y+39,26,3,C.purple);shape(s,'roundRect',535,y,290,79,C.pale,d[4],1.5);txt(s,d[0],551,y+9,258,32,25,d[4],true);txt(s,d[1],551,y+45,258,27,20);arrow(s,838,y+30,30);shape(s,'roundRect',880,y,318,79,'#FAFAFD',d[4],1.5);txt(s,d[2],896,y+9,286,32,24,d[4],true);txt(s,d[3],896,y+45,286,27,20);});
line(s,166,457,3,41,C.purple);node(s,'업무 상태','예매·정책·Outbox',78,499,208,94);txt(s,'관리자: 공개 결과 조회     QA: 정답표와 결과 대조',330,611,867,35,24,C.purple,true);
s=pg('브라우저와 서버 기록을 예매 시도로 연결','2. 본론 / 수집 데이터와 식별 구조');
row(s,'브라우저 관측','화면 이동, 클릭과 선택, 요청·응답, 성능과 오류',235);row(s,'서버 기록','로그인·예매 결과, 정책 적용, HTTP 요청 처리',327);
node(s,'행동 이벤트','eventId / pageInstanceId',80,436,330,105);node(s,'서버 요청','observationRequestId',475,436,330,105);node(s,'예매 결과','bookingAttemptId',870,436,330,105);arrow(s,425,477,34);arrow(s,820,477,34);note(s,'발생·수신·정제 시각과 Kafka 전송 위치를 함께 기록해 구간별 처리 이력 추적');
s=pg('원본 보관과 분석의 소비 위치를 분리','2. 본론 / Kafka와 원본 적재');
await pic(s,S+'db구성 분기 로직.png',75,230,805,355);
txt(s,'원본 보관',910,243,288,48,29,C.purple,true);txt(s,'원문과 전송 위치 보존\n종류별 컬렉션 라우팅',910,301,288,100,24);txt(s,'저장 확인 후 커밋',910,424,288,48,28,C.purple,true);txt(s,'부분 실패는 재수신\n같은 위치는 멱등 저장',910,484,288,100,24);note(s,'검증 결과: 독립 3파티션·14건 표본에서 라우팅과 부분 실패 후 중복 없는 재수신 확인');
s=pg('Spark의 세 처리 경로와 저장 결과','2. 본론 / 정제·집계 파이프라인');
await pic(s,A+'pipeline-process.png',72,226,495,410);
const py=[235,365,495];[['ingest','정제·격리·이상 관측','clean / quarantine / anomaly'],['flow','사용자 흐름·사전 모니터링','flow_versions / flow_series / early_*'],['network','서버 요청·오류·지연 집계','network_versions / network_series']].forEach((d,i)=>{txt(s,d[0],605,py[i],190,38,29,C.purple,true);txt(s,d[1],605,py[i]+43,585,42,26,C.ink,true);txt(s,d[2],605,py[i]+86,585,38,20,C.muted)});
s=pg('6개 논리 DB로 업무·분석·QA를 분리','2. 본론 / DB 구조와 공개 계약');
await pic(s,A+'erd-overview.png',78,223,408,399);
[['업무 상태','web_state: 계정, 예매, 재고, 정책, Outbox'],['원본과 분석','raw: 원문 / ticketguard: 정제·이상·요청'],['흐름과 복구','flow: 지표·공개 / pipeline_state: 복구'],['독립 시험','qa: 정답표, 봇 버전, Run과 결과']].forEach((d,i)=>{txt(s,d[0],540,235+i*88,640,35,25,C.purple,true);txt(s,d[1],540,275+i*88,640,46,22)});note(s,'버전별 결과 저장 후 공개 포인터 선택 / 선택적 QA 전달 DB 별도 / 전체 ERD는 부록 수록',623);
s=pg('관리자 화면: 지표에서 개별 판단 근거까지','2. 본론 / 운영 조회 기능');
await pic(s,S+'대시보드 시안1.png',77,230,730,387);
txt(s,'현재 구현한 조회',850,235,348,48,29,C.purple,true);txt(s,'사용자 흐름\n단계별 활동과 예매 결과',850,300,348,86,25);txt(s,'네트워크 상태\n요청, 오류, 구간별 변화',850,402,348,86,25);txt(s,'이상탐지\n대상, 사유, 타임라인, 조치',850,504,348,86,25);note(s,'왼쪽은 첨부된 초기 화면 설계 시안(예시값) / 현재 구현은 공개 지표를 30초마다 재조회',623);
s=pg('즉시 제한과 스트리밍 관찰을 연결','2. 본론 / 이상탐지와 서버 정책');
table(s,[['판단 위치','구현 기능','남기는 결과'],['웹 서버','로그인 실패, 반복 진입, 잘못된 선택, 구매 한도','요청 제한과 정책 이벤트'],['Spark flow','사전 관찰, 탐지·조치 집계','대상과 관측값, 공개 결과'],['Spark ingest','요청 중첩, 재요청, 구매 횟수·수량 분석','규칙 버전과 이상 근거']],78,240,1120,299,[195,565,360]);txt(s,'탐지 목록에서 계정별 타임라인과 실제 조치까지 조회',80,574,1110,50,29,C.purple,true);
s=pg('예매 경로는 같게, 행동 패턴은 다르게','2. 본론 / QA 봇과 매크로 이동');
const st=['로그인','공연 조회','대기열','보안문자','좌석 선택','예매 확정'];st.forEach((t,i)=>{let x=78+i*188;shape(s,'roundRect',x,241,174,62,C.pale,C.purple,1);const label=txt(s,t,x,241,174,62,24,C.purple,true);label.text.style={typeface:'Malgun Gothic',fontSize:24,bold:true,color:C.purple,alignment:'center',verticalAlignment:'middle',lineSpacing:1};label.text.verticalAlignment='middle';if(i<5)arrow(s,x+174,263,14)});
row(s,'정상 1종','시작 시각과 클릭 간격을 분산한 예매',340);row(s,'매크로 7종','고속·정주기, 브라우저 자동화, 다중 창, 반복 시도와 정보 변경',428);row(s,'미학습 4종','규칙 설계에 쓰지 않은 행동 조합의 결과 확인',516);note(s,'정상·봇 여부와 행동 버전은 QA DB에 보관 / HTTP 요청과 브라우저 자동화로 실행',625);
s=pg('QA는 정답을 분리하고 시스템 결과를 채점','2. 본론 / QA 구조와 시험 체계');
await pic(s,A+'qa-workflow.png',77,221,1125,373);
txt(s,'12종 행동 유형',82,592,348,44,28,C.purple,true);txt(s,'12개 시험 항목',482,592,348,44,28,C.purple,true);txt(s,'7개 합격 기준',882,592,315,44,28,C.purple,true);
s=pg('지연·역순 이벤트를 다시 계산하고 근거 갱신','2. 본론 / 지연 이벤트 처리');
node(s,'원본 적재 지연','최대 10초 재대조',80,252,330,112);node(s,'지연·역순 도착','발생 시각 기준 재계산',475,252,330,112);node(s,'추가 근거 확인','신호 정정과 철회 이력',870,252,330,112);arrow(s,426,298,32);arrow(s,821,298,32);
table(s,[['관리 대상','처리와 결과'],['청크와 미완료 상태','조각과 복구 상태를 보관하고 공개 여부 관리'],['늦게 도착한 요청','완료된 네트워크 구간도 다음 버전에 반영'],['좌석 경쟁·재고 부족','추가 근거로 기존 신호를 정정하고 이력 유지']],78,407,1120,202,[350,770]);
s=pg('재처리 기준을 보관해 실패 구간부터 복구','2. 본론 / 장애 복구와 검증');
table(s,[['실패 지점','복구 기준','처리 결과'],['Kafka 전송','웹 Outbox','대기 이벤트 재전송'],['원본 저장','전송 위치와 미커밋 오프셋','중복 없는 재수신'],['Spark 처리','체크포인트와 MongoDB 복구 상태','배치·청크 재처리'],['결과 공개','버전과 health, 공개 포인터','미완료 공개 보류']],78,237,1120,290,[230,500,390]);txt(s,'확인한 결과',80,558,285,44,29,C.purple,true);txt(s,'부분 저장 후 재수신 시 중복 없음\n실제 Kafka·Spark·인증 DB에서 지표 저장과 공개 확인',370,558,820,78,25);
s=pg('설정과 저장 구조를 개선하고 지연을 기록','2. 본론 / 개선 전후와 측정');
txt(s,'원본 대기 약 1초에서 최대 10초로 분리 / 토픽 준비 선행 / 요약·시계열 저장 분리',80,230,1120,55,25,C.purple,true);
s.charts.add('bar',{position:{left:80,top:303,width:1110,height:271},title:'구성별 공개 관측 시간 (초)',titleTextStyle:{typeface:'Malgun Gothic',fontSize:21,bold:true},categories:['1회차','2회차','3회차'],series:[{name:'초기 소규모 시험',values:[2.649,1.147,1.136],fill:C.purple},{name:'저장 구조 반영 후 재시작',values:[6.349,1.248,1.654],fill:C.mint}],barOptions:{direction:'column',grouping:'clustered',gapWidth:120},hasLegend:true,legend:{position:'bottom',textStyle:{typeface:'Malgun Gothic',fontSize:17}},xAxis:{textStyle:{typeface:'Malgun Gothic',fontSize:19},majorGridlines:null},yAxis:{min:0,max:7,majorUnit:2,textStyle:{typeface:'Malgun Gothic',fontSize:16},majorGridlines:{fill:C.line,width:1}},dataLabels:{showValue:true,position:'outEnd',numberFormatCode:'0.000',textStyle:{typeface:'Malgun Gothic',fontSize:18,bold:true}}});note(s,'회차당 40개 이벤트, local[2]. 재시작 첫 회차에 준비·재처리 포함. 두 실행의 구성 조건은 다름.',608);
s=pg('실제 예매·이벤트 전달 시험에서 확인한 결과','2. 본론 / 검증 결과');
s.charts.add('bar',{position:{left:78,top:229,width:642,height:349},title:'정상 35명과 봇 15명의 예매 결과',titleTextStyle:{typeface:'Malgun Gothic',fontSize:22,bold:true},categories:['정상 사용자','봇 E·F·G'],series:[{name:'예매 확정',values:[27,15],fill:C.purple},{name:'선호 좌석 소진',values:[8,0],fill:'#C8C3E6'}],barOptions:{direction:'column',grouping:'stacked',gapWidth:140},hasLegend:true,legend:{position:'bottom',textStyle:{typeface:'Malgun Gothic',fontSize:17}},xAxis:{textStyle:{typeface:'Malgun Gothic',fontSize:21},majorGridlines:null},yAxis:{min:0,max:40,majorUnit:10,textStyle:{typeface:'Malgun Gothic',fontSize:16},majorGridlines:{fill:C.line,width:1}},dataLabels:{showValue:true,position:'center',numberFormatCode:'0;-0;;',textStyle:{typeface:'Malgun Gothic',fontSize:24,bold:true}}});
[['441 / 441건','좌석 클릭 이벤트 도착'],['누락·중복 0건','서버 이벤트 799건'],['36ms','Kafka 전달 지연 p95']].forEach((d,i)=>{txt(s,d[0],760,246+i*118,438,52,36,C.purple,true);txt(s,d[1],760,303+i*118,438,38,23)});note(s,'동일 좌석 중복 판매 0건 / 봇 15명도 예매 완료한 실행 결과를 바탕으로 이후 정책·Live 연결 보완',612);
s=pg('예매 기록과 판단 근거를 검증하는 운영 기반','3. 결론 / 프로젝트 가치와 확장');
txt(s,'예매 → 원본 보관 → 분석 → 근거 조회 → 독립 QA',80,246,1120,62,34,C.purple,true);
row(s,'만든 가치','운영자가 이상 신호의 대상·사유와 실제 조치를 확인',348);row(s,'다음 검증','같은 조건의 탐지·오탐·튜닝 비교와 화면까지의 종단 관측',442);row(s,'확장 방향','장시간·고부하 상태 관리, 기획사 리포트와 운영 정책 연결',536);
// Append the original source figures for readable zooming during review and questions.
s=base('첨부 원본: 전체 Kafka·Spark 파이프라인','부록 / 상세 아키텍처',0,'질의응답용 상세 원본입니다.','4주차 kafka-spark 파이프라인.png');await pic(s,S+'kafka-spark 파이프라인.png',65,219,1150,390);note(s,'첨부 원본을 수록. 본문에서는 주요 처리 경로와 현재 README의 구현 설명을 함께 사용.',622);
s=base('첨부 원본: DB 전체 ERD','부록 / DB 전체 구조',0,'질의응답용 전체 ERD입니다.','4주차 DB 전체구조 ERD.png');await pic(s,root+'/assets/erd-overview.png',73,220,530,390);await pic(s,root+'/assets/erd-web.png',649,230,543,370);note(s,'왼쪽 전체 논리 구조 / 오른쪽 웹 업무 영역 확대. 계정·예매·구매·정책·Outbox 관계 확인.',623);
s=base('예매 시도·확정·구매의 컬렉션 관계','부록 / README 웹 업무 구조',0,'질의응답용 웹 업무 컬렉션 참조 관계입니다.','README 2.5 / docs/images/03-web-relations.png');await pic(s,A+'web-relations.png',74,230,1130,405);
s=base('첨부 시안: 탐지 목록에서 사용자 상세로','부록 / 초기 화면 기획',0,'초기 화면 설계 시안입니다. 화면의 수치는 예시값입니다.','1주차 대시보드시안2.png·대시보드시안3.png');await pic(s,S+'대시보드시안2.png',75,237,551,374);await pic(s,S+'대시보드시안3.png',650,237,551,374);note(s,'기획 당시 화면 설계 시안. 표시된 예시 수치는 실제 시험 결과와 구분.',623);
await fs.writeFile(root+'/build/slides.json',JSON.stringify(items,null,2));
await(await PresentationFile.exportPptx(p)).save(root+'/build/TicketGuard_candidate.pptx');
for(let i=0;i<items.length;i++){if(i!==10&&i!==18)continue;const blob=await p.export({slide:p.slides.getItem(i),format:'png',scale:i===18?6:3});await fs.writeFile(root+'/build/slide-'+String(i+1).padStart(2,'0')+'.png',new Uint8Array(await blob.arrayBuffer()));}
console.log(JSON.stringify({slides:items.length,speakingSeconds:items.reduce((a,b)=>a+b.seconds,0)}));
