from pathlib import Path
root=Path('C:/workspace/Ticket_Guard/output/presentation/build')
src=(root/'build_concrete.mjs').read_text(encoding='utf8')
src=src.replace("const C={ink:","let C={ink:")
start=src.index('function page(');end=src.index('\nlet s;',start)
src=src[:start]+'''const light={ink:'#201D33',purple:'#7552D9',pale:'#F1EDFC',muted:'#655F77',mint:'#087C76',mintp:'#E8F5F2',line:'#DCD6E8',orange:'#AA6421',orangep:'#FFF3E3',red:'#BE4C55',redp:'#FFF0F0',white:'#FFFFFF',bg:'#FAF9FC'};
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
}''' +src[end:]
src=src.replace("function rect(s,x,y,w,h,fill=C.pale,stroke=C.line){return sh(s,'roundRect',x,y,w,h,fill,stroke,1.3);}","function rect(s,x,y,w,h,fill=C.pale,stroke=C.line){return sh(s,'rect',x,y,w,h,fill,stroke,1.1);}")
src=src.replace("t(s,txt,72,626,1136,31,18,C.muted)","t(s,txt,72,635,1136,33,17,C.muted)")
team='''s=page(4,'만드는 사람 · 연결하는 사람 · 검증하는 사람','서론 · 팀원 소개','류지예 팀장은 웹과 관리자 화면, 웹 기능과 문서화를 맡았습니다. 홍석환 팀원은 MongoDB와 Kafka, Spark의 연결 및 이상탐지와 지표를 맡았습니다. 설호현 팀원은 QA와 매크로봇, QA DB와 AWS·Terraform 실행 환경을 맡았습니다. 기획과 전체 흐름을 함께 정하고 각 영역을 연결했습니다.','README 팀원 소개; Drive QA 인프라 해설서; 사용자 팀 역할 자료');
const members=[['류지예','웹 · 관리자 화면','예매 화면과 웹 기능\\n관리자 UI · 문서화'],['홍석환','데이터 · 분석','Kafka · Spark · MongoDB\\n이상탐지 · 관리자 지표'],['설호현','QA · 실행 환경','자동 시험 · 매크로봇\\nQA DB · AWS · Terraform']];
members.forEach((m,i)=>{const x=80+i*385;t(s,String(i+1).padStart(2,'0'),x,245,100,65,55,C.purple,true);line(s,x,324,340,C.line);t(s,m[0],x,351,340,57,43,C.ink,true);t(s,m[1],x,424,340,40,27,C.purple,true);t(s,m[2],x,489,340,100,26,C.ink);});
footer(s,'전체 기획·서비스 흐름은 공동 논의 · 각 구현을 연결해 예매 → 분석 → 독립 시험으로 구성');

'''
src=src.replace("s=page(5,",team+"s=page(5,",1)
st=src.index('s=page(6,');en=src.index('s=page(7,',st)
src=src[:st]+'''s=page(6,'우리가 만든 프로그램은, AWS 서버 안에서 함께 움직입니다','과정 · 실제 실행 환경','사용자는 브라우저로 들어오고 서버의 입구인 Nginx가 예매 웹과 관리자·QA 화면으로 연결합니다. 문서 기준 AWS 서버 한 대 안에 웹, Kafka, Spark와 여러 MongoDB가 별도 프로그램 묶음으로 실행됩니다. 이 묶음을 컨테이너라고 부릅니다. QA도 같은 웹에 시험 요청을 보내지만 정답은 별도 QA DB에 보관합니다. 서버 한 대의 자원을 공유하므로 역할별 DB 분리가 곧 물리 서버 분리라는 뜻은 아닙니다.','Drive TicketGuard_QA인프라해설서.pdf 13~14쪽; compose 구성; 배포 문서 기준이며 현재 AWS 콘솔 실시간 조회 아님');
browser(s,72,277,220,225);t(s,'사용자 PC',72,230,220,35,27,C.ink,true,true);ar(s,303,361,34);
rect(s,355,229,850,380,C.white,C.line);t(s,'AWS 서버 한 대  /  내부 프로그램을 역할별로 분리',378,244,800,35,25,C.purple,true);
node(s,'공통 입구','Nginx · 요청을 분배',382,318,230,100,C.mint);ar(s,626,358,30,C.mint);node(s,'예매 웹','클릭 접수 · 예매 처리',674,318,240,100);node(s,'관리자 · QA','조회 / 시험 실행',950,318,230,100);
down(s,782,427,28);down(s,1053,427,28,C.mint);node(s,'Kafka → Spark','기록 전달 → 정리·계산',382,478,440,92);db(s,'MongoDB','업무 / 원본 / 분석 / QA 구분',850,476,330,96,C.mint);
footer(s,'문서 기준: AWS EC2 + Docker Compose · DB는 외부에 직접 공개하지 않음 · 현재 배포 상태 실시간 검증은 별도');

''' +src[en:]
st=src.index('s=page(11,');en=src.index('s=page(12,',st)
src=src[:st]+'''s=page(11,'매크로를 한 종류로 보지 않고, 행동별로 나눠 시험합니다','과정 · 실제 구현된 봇 7종','봇은 무조건 빠르기만 한 프로그램이 아닙니다. A는 빠른 요청, B는 사람처럼 느리지만 일정한 간격, C는 실제 브라우저 자동 클릭, D는 여러 창 동시 진입입니다. E는 보안문자 오답과 새로 받기, F는 대기열 취소와 재진입, G는 기기 정보 변경을 시험합니다. 아래 E·F·G는 행동 순서를 구체적으로 보여줍니다. 봇 유형과 행동은 시험 설정이지 탐지 성과가 아닙니다.','Drive TicketGuard_QA 및 매크로 봇.pdf; QA 인프라 해설서.pdf 5쪽; QA 구현.pdf 11쪽');
const botTypes=[['A','빠른 요청'],['B','일정한 간격'],['C','자동 클릭'],['D','여러 창']];
botTypes.forEach((a,i)=>{let x=80+i*285;circle(s,a[0],x,247);t(s,a[1],x+45,245,220,40,26,C.ink,true);});
const examples=[['E · 보안문자 반복','오답 → 새 문제 → 반복 → 정답','오답·새로 받기를 각 4회'],['F · 대기열 재진입','진입 → 취소 → 다시 진입','취소 3회 뒤 마지막 예매'],['G · 기기 정보 변경','실행마다 다른 브라우저 정보','접속 주소 분산과는 다름']];
examples.forEach((d,i)=>{let y=328+i*94;line(s,80,y,1110,C.line);t(s,d[0],80,y+15,285,40,27,C.purple,true);t(s,d[1],390,y+13,800,38,27,C.ink);t(s,d[2],390,y+53,800,30,21,C.muted);});
footer(s,'A·B·E·F·G는 HTTP 방식, C·D는 실제 브라우저 방식 · 세부 봇 설정은 QA에서만 관리');

''' +src[en:]
st=src.index('s=page(12,');en=src.index('s=page(13,',st)
src=src[:st]+'''s=page(12,'시험 담당은 정답을 갖고, 시스템은 행동만 보고 판단합니다','과정 · QA와 시스템의 독립 구조','시험 시작 전에 정상과 봇 역할을 정답표로 저장합니다. 정답표는 QA DB 안에만 남기고 시스템에는 보내지 않습니다. 시험용 사용자는 일반 사용자와 같은 웹을 이용합니다. 시스템이 남긴 판단을 QA가 읽기 전용으로 가져와 정답과 비교합니다. 정답이 봇인데 못 찾으면 미탐, 정상인데 잘못 의심하면 오탐입니다. 기록을 못 읽은 상태를 정상 0건으로 채우지 않습니다.','Drive TicketGuard_QA인프라해설서.pdf 3~4쪽; PR #77; QA 및 매크로 봇.pdf');
rect(s,80,248,420,260,C.white,C.purple);t(s,'시험 담당 · QA',100,263,380,40,29,C.purple,true);paper(s,'정답표는 여기만 보관','A = 정상 / B = 봇',105,329,365,105,C.mint);t(s,'시험할 행동을 실행',105,456,365,32,24,C.ink);
rect(s,790,248,400,260,C.white,C.mint);t(s,'TicketGuard 시스템',810,263,360,40,29,C.mint,true);t(s,'예매 웹 → Kafka → Spark\\n행동으로 판단 → 결과 DB',813,337,350,90,27,C.ink);t(s,'정답표는 받지 않음',813,455,350,32,24,C.mint,true);
ar(s,526,324,230,C.purple);t(s,'예매 요청과 행동',520,278,245,34,23,C.purple,true,true);
sh(s,'leftArrow',526,441,230,18,C.mint);t(s,'판단 기록 읽기만',520,476,245,34,23,C.mint,true,true);
t(s,'나중에 채점',80,551,235,45,29,C.purple,true);t(s,'봇을 놓침 = 미탐     정상 사용자를 잘못 의심 = 오탐',325,551,870,45,27,C.ink,true);
footer(s,'정답·봇 설정은 QA DB에만 보관 · 차단과 예매 전 시험 탈락은 구분 · 판정 미수신은 정상으로 간주하지 않음');

''' +src[en:]
st=src.index('s=page(13,');en=src.index('s=page(14,',st)
src=src[:st]+'''s=page(13,'요청을 즉시 제한하는 규칙과, 행동을 분석하는 규칙이 있습니다','과정 · 서버 정책 / 관찰 / 분석','웹 서버는 예매 요청 시점에 정해진 정책을 검사하고 필요하면 제한합니다. 예를 들어 집계 대상 새 시도가 2초에 10개면 5분 제한 조건입니다. 별도로 flow는 같은 시도의 확정 요청이 기본 3초 안에 10번 들어오는지 관찰합니다. ingest는 요청 겹침, 짧은 재시도 간격, 다른 페이지 요청, 빠른 완료, 반복 구매와 수량을 분석합니다. 설정이 없는 분석 규칙은 평가하지 않으며 신호만으로 실제 사람의 의도를 확정하지 않습니다.','Drive 이상현상 정의와 탐지로직.pdf 4·7·10~17쪽; pipeline/docs/user_flow.md 최신 변경');
const rules=[['웹 서버','지금 이 요청을 허용할까?','새 예매 시도 2초 내 10개','조건 충족 시 5분 제한',C.mint],['flow 관찰','확정 요청이 몰리고 있나?','같은 시도에서 기본 3초 내 10회','신호·근거 기록, 직접 차단 안 함',C.purple],['ingest 분석','여러 행동의 관계가 이상한가?','요청 겹침 · 반복 · 빠른 구매','설정된 규칙으로 신호·근거 기록',C.orange]];
rules.forEach((d,i)=>{const x=80+i*385;line(s,x,248,340,d[4],4);t(s,d[0],x,268,340,43,34,d[4],true);t(s,d[1],x,331,340,75,27,C.ink,true);t(s,d[2],x,444,340,75,25,C.ink);t(s,d[3],x,546,340,57,23,d[4],true);});
footer(s,'정책 조건·기본 설정을 보여주는 예시 · 행동 신호와 실제 제한은 다른 결과 · 탐지 성공률 측정값이 아님');

''' +src[en:]
result_page='''s=page(17,'50명 시험에서는 예매 동작과 기록 전달을 확인했습니다','과정 · 이전 실제 시험 결과','이 페이지는 이전 4주차 50명 시험입니다. 정상 35명 중 27명과 봇 15명이 예매했고 정상 8명은 선호 좌석이 소진됐습니다. 좌석 클릭 441건과 서버 이벤트 799건의 전달을 확인했습니다. p95 36ms는 발생부터 Kafka 도착까지만의 지연입니다. 봇도 예매했으므로 탐지 성공률로 해석할 수 없습니다. 이번에 가져온 11월 27일 실험 CSV는 다른 자료여서 부록에서 별도로 보여줍니다.','Drive TicketGuard_QA구현.pdf 10~11쪽; 이전 50명 실행 / 새 CSV 추출과 구분');
footer(s,'이전 50명 시험 · 서버 이벤트 799건 누락·중복 0 · 봇 15명도 완료 · p95는 발생 → Kafka 도착 구간');

'''
src=src.replace('s=page(18,',result_page+'s=page(18,',1)
st=src.index('s=page(18,');en=src.index('// Remove the zero-height',st)
src=src[:st]+'''s=page(18,'다음 검증은 “더 정확하게 · 더 오래 · 더 넓게”입니다','마무리 · 가치와 현실적인 다음 단계','가치는 웹 행동과 기록 보관, 분석과 독립 시험을 하나로 연결한 점입니다. 자료에서는 한 대 서버의 자원 경합과 많은 브라우저 실행 시 무응답 문제가 보고돼 있습니다. 서버 자원을 나누고 역할을 분리하는 것이 다음 과제입니다. 동일 조건의 탐지율과 오탐률, 관리자 화면까지의 전체 지연, 다양한 공연과 회차의 부하·복구를 검증해야 합니다. 현재 문서의 구성과 실제 운영 상태, 표본 검증을 구분해 설명합니다.','Drive QA 인프라 해설서.pdf 18~20쪽; 최신 main의 한계; 추가 Live 검증 필요');
t(s,'행동을 남기고, 근거를 확인하고, 시험으로 비교합니다.',80,240,1100,73,36,C.purple,true);
const future=[['더 정확하게','같은 조건으로 탐지율·오탐률 비교','판정이 없으면 측정 불가로 구분'],['더 오래','서버 자원과 역할 분리 검증','많은 브라우저·작업의 자원 경합 완화'],['더 넓게','여러 공연·회차와 장애 상황 시험','화면까지의 전체 지연·복구 확인']];
future.forEach((d,i)=>{let x=80+i*385;line(s,x,369,340,C.purple,3);t(s,d[0],x,395,340,49,34,C.ink,true);t(s,d[1],x,467,340,80,26,C.ink);t(s,d[2],x,561,340,47,21,C.muted);});footer(s,'서버 자원 대응과 역할 분리는 개선 과제 · 현재 자료만으로 대규모 처리·완전한 장애 복구를 입증하지 않음');

''' +src[en:]
# Append newer evidence without mixing its unit with the earlier 50-person test.
appendix='''s=page(20,'11월 27일 추출 파일에는, 무엇이 실제로 남아 있을까요?','부록 · 최신 실험 자료 확인','실험 결과 폴더의 추출 상태는 95755개를 스캔하고 예매 흐름에 1863개 기록을 연결했으며 미연계 기록은 453개라고 기록합니다. users.csv에는 연계 계정 44개가 있습니다. 아래 막대는 예매 흐름 CSV에서 센 이벤트 기록 수입니다. 좌석 클릭은 반복할 수 있고 확정 실패도 재시도마다 남으므로 사람 수나 단계별 통과 인원으로 해석하면 안 됩니다. 이 파일만으로 탐지율이나 미연계 원인을 계산할 수 없습니다.','Drive 매크로봇 실험 결과/booking-flow.csv, users.csv, extraction-status.json, unattributed.csv; 2026-11-27 추출');
t(s,'1,863',80,231,390,89,79,C.mint,true);t(s,'예매 흐름에 연결된 기록',85,328,410,39,26,C.ink);t(s,'453',80,403,390,83,70,C.purple,true);t(s,'식별자에 연결하지 못한 기록',85,496,420,39,25,C.ink);
s.charts.add('bar',{position:{left:550,top:236,width:650,height:347},title:'추출된 이벤트 기록 수 (건)',titleTextStyle:{typeface:'Malgun Gothic',fontSize:25,color:C.ink,bold:true},categories:['좌석 선택','확정 요청','확정 성공','확정 실패'],series:[{name:'기록',values:[158,79,42,37],fill:C.mint}],barOptions:{direction:'column',grouping:'clustered',gapWidth:120},hasLegend:false,xAxis:{textStyle:{typeface:'Malgun Gothic',fontSize:21,color:C.ink},majorGridlines:null},yAxis:{min:0,max:180,majorUnit:60,textStyle:{typeface:'Malgun Gothic',fontSize:18,color:C.muted},majorGridlines:{fill:C.line,width:1}},dataLabels:{showValue:true,position:'outEnd',textStyle:{typeface:'Malgun Gothic',fontSize:25,bold:true,color:C.ink}}});
footer(s,'스캔 95,755건에서 추출된 범위 · 연계 계정 44개 ≠ 전체 참가자 수 · 그래프는 기록 건수이며 탐지율·사람 수가 아님');

'''
src=src.replace('// Remove the zero-height explanatory placeholder',appendix+'// Remove the zero-height explanatory placeholder')
src=src.replace('concrete-diagrams.pptx','drive-redesign-diagrams.pptx').replace('concrete-diagrams-meta.json','drive-redesign-meta.json')
(root/'build_drive_redesign.mjs').write_text(src,encoding='utf8')
print('Prepared revised authoring script')
