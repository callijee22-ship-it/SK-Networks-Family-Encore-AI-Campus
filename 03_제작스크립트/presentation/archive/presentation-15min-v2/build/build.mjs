import fs from 'node:fs/promises';
import {Presentation,PresentationFile} from 'file:///C:/Users/Playdata/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root='C:/workspace/Ticket_Guard/output/presentation-15min-v2';
const C={purple:'#7162D9',light:'#B4AFF6',pale:'#F0EEFC',ink:'#16171E',muted:'#5A5C6B',blue:'#2768CA',mint:'#0A8E83',line:'#D8D7E5'};
const p=Presentation.create({slideSize:{width:1280,height:720}});
const items=[];
const original=JSON.parse(await fs.readFile('C:/workspace/Ticket_Guard/output/presentation-15min/build/slides.json','utf8'));
function page(title,section){const q=original[items.length];return base(title,section,q.seconds,q.script,q.source,q.qa);}
function pair(s,label,result,y){txt(s,label,88,y,300,48,29,C.purple,true);txt(s,result,420,y,760,82,31,C.ink,true);}
function trio(s,data){data.forEach((d,i)=>{let x=80+i*389;txt(s,d[0],x,260,340,76,39,C.purple,true);line(s,x,352,338,3,C.light);txt(s,d[1],x,383,340,150,30);});}

function shape(s,g,x,y,w,h,fill='none',stroke='none',sw=0){return s.shapes.add({geometry:g,position:{left:x,top:y,width:w,height:h},fill,line:{fill:stroke,width:sw},...(g==='roundRect'?{borderRadius:22}:{})});}
function txt(s,t,x,y,w,h,size=27,color=C.ink,bold=false){let sh=shape(s,'textbox',x,y,w,h);sh.text=t;sh.text.insets=0;sh.text.style={typeface:'Malgun Gothic',fontSize:size,color,bold,lineSpacing:1.28};return sh;}
function line(s,x,y,w,h,color=C.line){return shape(s,'rect',x,y,w,h,color);}
function base(title,section,sec,script,source,qa=false){const s=p.slides.add();s.background.fill=C.light;shape(s,'roundRect',28,42,1224,650,'#FFFFFF',C.ink,2);for(const x of [110,1154]){shape(s,'ellipse',x-5,57,26,26,'#F7F7FB',C.ink,2);shape(s,'roundRect',x,10,16,64,C.ink);shape(s,'roundRect',x+4,12,8,58,'#DBDCEC');}
const i=items.length+1;txt(s,section,78,92,1070,24,16,C.purple,true);txt(s,title,78,132,1120,72,42,C.ink,true);line(s,78,210,1120,2);txt(s,'TicketGuard',78,650,600,22,15,C.muted);txt(s,String(i).padStart(2,'0'),1132,646,60,28,20,C.purple,true);
items.push({slide:i,title,section,seconds:sec,script,source,qa});s.speakerNotes.text=`발표 권장 시간: ${sec}초\n\n${script}\n\n출처: ${source}\n기준: main ec3201e / README.md. 이번 제작은 정적 자료 구성이며 새 시스템 시험은 수행하지 않음.${qa?'\n편집 메모: README 2.10~2.11은 팀원 수정 예정. 이 슬라이드와 대본을 담당자 최신 내용으로 교체.':''}\n디자인 참고: https://www.miricanvas.com/ko/templates/presentation/1lezl 의 연보라 프레임·링 제본·흰 본문·검은 제목을 편집 가능한 도형으로 재구성.`;return s;}
function statement(s,t,y=584){line(s,78,y-14,1120,2);txt(s,t,78,y,1120,46,26,C.purple,true);}
function node(s,title,sub,x,y,w=225,h=100,color=C.purple){shape(s,'roundRect',x,y,w,h,C.pale,color,1.6);txt(s,title,x+18,y+16,w-36,35,26,color,true);txt(s,sub,x+18,y+57,w-36,h-58,20,C.muted);}
function arrow(s,x,y,w=42){shape(s,'rightArrow',x,y,w,20,C.purple);}
function columns(s,data,y=250){data.forEach((d,i)=>{const w=340,x=78+i*389;txt(s,d[0],x,y,w,46,30,C.purple,true);line(s,x,y+61,w,3,C.light);txt(s,d[1],x,y+88,w,190,25,C.ink);});}
function table(s,values,x=78,y=250,w=1120,h=270,widths){const tb=s.tables.add({rows:values.length,columns:values[0].length,left:x,top:y,width:w,height:h,values,...(widths?{columnWidths:widths}:{})});for(let r=0;r<values.length;r++)for(let c=0;c<values[0].length;c++){let cell=tb.getCell(r,c);cell.fill=r===0?C.purple:(r%2?C.pale:'#FFFFFF');cell.text.style={typeface:'Malgun Gothic',fontSize:r===0?23:23,bold:r===0,color:r===0?'#FFFFFF':C.ink};}tb.borders.assign({fill:C.line,width:1,style:'solid'});return tb;}
let s;
s=page('TicketGuard','예매 행동 분석과 운영 모니터링');
txt(s,'예매부터 이상 행동 확인까지',86,268,800,82,49,C.ink,true);txt(s,'예매 웹  ·  데이터 분석  ·  관리자 화면',88,383,795,105,31,C.purple,true);txt(s,'류지예    설호현    홍석환',88,560,780,42,26,C.muted);s.images.add({blob:new Uint8Array(await fs.readFile('C:/workspace/Ticket_Guard/docs/images/ticketguard-logo.png')),contentType:'image/png',fit:'contain',position:{left:930,top:285,width:230,height:230},alt:'TicketGuard 로고'});
s=page('반복 요청의 이유를 확인하는 서비스','1. 서론 / 시작 배경');
trio(s,[['어떤 행동인가','예매 단계와\n반복 요청 확인'],['무슨 결과인가','좌석 선택과\n예매 결과 연결'],['왜 탐지했는가','대상과 사유\n실제 조치 조회']]);statement(s,'사용자 행동과 서버 결과를 연결해 판단 근거 제공');
s=page('예매 웹, 분석 시스템, QA를 구현','1. 서론 / 완성한 기능');
trio(s,[['예매 웹','로그인부터 예매 확정\n사용자 화면과 관리자 UI'],['분석 시스템','이벤트 수집과 분석\n운영 지표 및 이상 신호'],['QA 프로그램','정상 사용자와 매크로\n자동 실행 및 결과 대조']]);
txt(s,'류지예  웹과 UI     홍석환  DB와 분석     설호현  봇과 QA',80,586,1120,46,25,C.muted);
s=page('수집한 이벤트를 분석과 조회에 활용','2. 과정 / 전체 아키텍처');
node(s,'예매 웹','행동 이벤트',78,300,190,105);arrow(s,278,340,35);node(s,'Kafka','이벤트 전달',325,300,190,105);line(s,537,270,3,240,C.purple);line(s,515,348,22,3,C.purple);
node(s,'원본 보관','Raw Consumer',573,244,272,85,C.mint);line(s,540,282,33,3,C.purple);node(s,'분석 결과 생성','Spark',573,389,272,100);line(s,540,431,33,3,C.purple);node(s,'MongoDB','원본과 분석 결과',902,309,296,114);line(s,845,282,30,3,C.purple);line(s,873,282,3,159,C.purple);line(s,845,439,30,3,C.purple);arrow(s,876,354,26);statement(s,'관리자 화면에서 조회하고 QA로 결과 대조');
s=page('한 번의 예매를 끝까지 추적','2. 과정 / 기록 조회 기능');
node(s,'사용자 행동','클릭과 단계 진행',80,275,300,130);node(s,'서버 요청','요청과 응답',490,275,300,130);node(s,'예매 결과','좌석과 확정 상태',900,275,298,130);arrow(s,408,326,50);arrow(s,818,326,50);
line(s,230,439,817,3,C.purple);line(s,230,420,3,22,C.purple);line(s,1045,420,3,22,C.purple);txt(s,'예매 시도 ID로 관련 기록 연결',275,470,800,52,34,C.purple,true);statement(s,'이벤트 ID와 발생 시각으로 전송 및 처리 이력 추적');
s=page('재수신한 원본을 중복 없이 복구','2. 과정 / 원본 저장 결과');
txt(s,'중복 문서 0건',88,250,1100,105,66,C.purple,true);txt(s,'부분 저장 실패 후 재수신 시험',88,378,1100,56,33,C.ink,true);line(s,88,461,1100,2);txt(s,'저장 확인 후 진행 위치 확정\n같은 전송 위치는 같은 기록으로 저장',88,496,1100,108,29);
s=page('분석 결과를 세 가지로 제공','2. 과정 / Spark 산출물');
trio(s,[['정제 데이터','정상 이벤트와 격리 기록\n이상 관측 근거'],['사용자 흐름','단계별 활동과 예매 결과\n사전 모니터링 신호'],['서버 요청 지표','요청 건수와 오류\n구간별 변화']]);statement(s,'ingest, flow, network가 각각의 결과 생성');
s=page('공개한 결과의 버전과 상태를 확인','2. 과정 / DB 조회 기능');
pair(s,'버전별 결과 저장','요약, 시계열, 판단 근거 보관',254);pair(s,'공개 버전 선택','관리자가 조회할 결과 지정',372);pair(s,'기준 시각과 상태','현재 지표의 갱신 상태 확인',490);
s=page('관리자 화면에서 운영 상태를 한눈에','2. 과정 / 관리자 대시보드');
trio(s,[['사용자 흐름','어느 단계에 있는가\n예매가 얼마나 완료됐는가'],['네트워크 상태','요청이 얼마나 들어오는가\n어디에서 오류가 나는가'],['이상탐지','누가 왜 탐지됐는가\n어떤 조치를 적용했는가']]);statement(s,'30초마다 공개 지표 갱신');
s=page('이상 신호와 실제 조치를 함께 조회','2. 과정 / 이상탐지 기능');
line(s,636,248,2,280);txt(s,'웹 서버에서 제한',80,260,510,52,36,C.purple,true);txt(s,'로그인 누적 실패\n반복 재입장과 잘못된 선택\n구매 한도 초과',80,353,510,165,30);txt(s,'Spark에서 관찰',688,260,510,52,36,C.purple,true);txt(s,'요청 중첩과 재요청\n여러 페이지의 구매 시도\n반복 확정 요청',688,353,510,165,30);statement(s,'탐지 대상, 판단 사유, 관련 이벤트와 조치 연결');
s=page('정상과 매크로를 자동 실행하는 QA','2. 과정 / 완성한 QA 기능');
trio(s,[['정상 사용자','시작 시각과 클릭 분산\n실제 예매 단계 수행'],['매크로 패턴','빠른 반복과 재진입\n다중 창 및 정보 변경'],['자동 실행','HTTP와 브라우저 자동화\n시험 계정별 행동 기록']]);statement(s,'같은 예매 서비스에서 서로 다른 행동 데이터 생성');
s=page('정답표와 대조한 QA 결과를 제공','2. 과정 / QA 산출물');
pair(s,'판정 결과','정상과 봇의 판정 결과 대조',250);pair(s,'전달과 저장','Kafka 도착과 DB 반영 확인',368);pair(s,'지연과 복구','처리 시간 및 복구 상태 기록',486);
s=page('늦게 도착한 근거도 판단에 반영','2. 과정 / 지연 이벤트 처리 결과');
node(s,'기존 판단','반복 요청 신호',80,275,310,128);node(s,'추가 근거','좌석 경쟁과 재고 부족',480,275,310,128);node(s,'판단 갱신','신호 철회 이력',880,275,318,128);arrow(s,413,326,44);arrow(s,813,326,44);
txt(s,'지연과 역순 입력도 발생 시각으로 다시 연결',80,468,1120,64,34,C.ink,true);statement(s,'최종 상태와 판단을 수정한 근거를 함께 보관');
s=page('실패한 구간부터 다시 처리','2. 과정 / 장애 복구 기능');
table(s,[['실패 구간','구현한 복구 기능'],['이벤트 전송','Outbox에 보관한 이벤트 재전송'],['원본 저장','재수신한 입력을 중복 없이 저장'],['분석과 결과 저장','체크포인트로 재처리, 공개 상태 관리']],78,250,1120,290,[350,770]);statement(s,'부분 저장 실패 시험에서 중복 없이 복구 확인',584);
s=page('기동 순서와 결과 저장 구조 개선','2. 과정 / 개선 내용과 측정 결과');
txt(s,'토픽 준비 선행    원본 대기 분리    요약과 시계열 분리',80,231,1120,50,27,C.purple,true);
s.charts.add('bar',{position:{left:80,top:298,width:1110,height:273},title:'구성별 공개 관측 시간 (초)',titleTextStyle:{typeface:'Malgun Gothic',fontSize:20,bold:true},categories:['1회차','2회차','3회차'],series:[{name:'초기 소규모 시험',values:[2.649,1.147,1.136],fill:C.purple},{name:'구조 반영 후 재시작',values:[6.349,1.248,1.654],fill:C.mint}],barOptions:{direction:'column',grouping:'clustered',gapWidth:120},hasLegend:true,legend:{position:'bottom',textStyle:{typeface:'Malgun Gothic',fontSize:17}},xAxis:{textStyle:{typeface:'Malgun Gothic',fontSize:19},majorGridlines:null},yAxis:{min:0,max:7,majorUnit:2,textStyle:{typeface:'Malgun Gothic',fontSize:16},majorGridlines:{fill:'#E3E1ED',width:1}},dataLabels:{showValue:true,position:'outEnd',numberFormatCode:'0.000',textStyle:{typeface:'Malgun Gothic',fontSize:18,bold:true}}});
txt(s,'각 회차 40개 이벤트, local[2]. 재시작 첫 회차는 준비와 재처리 포함.\n두 실행은 구성 조건이 다른 관측 기록.',80,584,1120,58,21,C.muted);
s=page('시험에서 확인한 전달과 예매 결과','2. 과정 / 실측 결과');
s.charts.add('bar',{position:{left:78,top:240,width:635,height:340},title:'50명 시험의 예매 결과 (명)',titleTextStyle:{typeface:'Malgun Gothic',fontSize:23,bold:true},categories:['정상 사용자','봇'],series:[{name:'예매 확정',values:[27,15],fill:C.purple},{name:'선호 좌석 소진',values:[8,0],fill:'#C8C3E6'}],barOptions:{direction:'column',grouping:'stacked',gapWidth:140},hasLegend:true,legend:{position:'bottom',textStyle:{typeface:'Malgun Gothic',fontSize:17}},xAxis:{textStyle:{typeface:'Malgun Gothic',fontSize:22},majorGridlines:null},yAxis:{min:0,max:40,majorUnit:10,textStyle:{typeface:'Malgun Gothic',fontSize:16},majorGridlines:{fill:'#E3E1ED',width:1}},dataLabels:{showValue:true,position:'center',numberFormatCode:'0;-0;;',textStyle:{typeface:'Malgun Gothic',fontSize:24,bold:true}}});
txt(s,'441 / 441건 도착',755,260,440,56,36,C.purple,true);txt(s,'좌석 클릭 이벤트',755,321,440,40,25);txt(s,'누락과 중복 0건',755,386,440,56,36,C.purple,true);txt(s,'서버 이벤트 799건',755,446,440,40,25);txt(s,'36ms',755,506,440,60,46,C.purple,true);txt(s,'Kafka 전달 지연 p95',755,570,440,40,25);txt(s,'예매 확정 42명. 해당 실행에서 봇 15명도 예매 완료.',80,609,650,30,20,C.muted);
s=page('판단 근거를 확인하는 예매 운영 기반','3. 마무리 / 가치와 확장');
txt(s,'예매 기록, 분석 결과, QA를 연결',80,250,1120,72,44,C.purple,true);trio(s,[['운영 가치','대상과 사유 확인\n원본부터 조치까지 추적'],['검증 확장','같은 조건에서 탐지 비교\n화면까지의 반영 시간 측정'],['서비스 확장','장시간 및 고부하 대응\n리포트와 운영 정책 연결']]);
// Move conclusion columns lower while keeping the original script.
for(const sh of s.shapes.items.slice(-9)){if(sh.position?.top>=260&&sh.position?.top<=533)sh.position={...sh.position,top:sh.position.top+95};}
await fs.writeFile(root+'/build/slides.json',JSON.stringify(items,null,2));
await(await PresentationFile.exportPptx(p)).save(root+'/build/TicketGuard_15min_candidate.pptx');
for(let i=0;i<items.length;i++){const blob=await p.export({slide:p.slides.getItem(i),format:'png',scale:1});await fs.writeFile(root+'/build/slide-'+String(i+1).padStart(2,'0')+'.png',new Uint8Array(await blob.arrayBuffer()));}
console.log(JSON.stringify({slides:items.length,seconds:items.reduce((a,b)=>a+b.seconds,0)}));
