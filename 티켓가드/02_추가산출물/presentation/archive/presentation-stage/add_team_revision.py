from pathlib import Path
import shutil
src=Path('C:/workspace/Ticket_Guard/output/presentation-stage')
dst=Path('C:/workspace/Ticket_Guard/output/presentation-stage-team')
(dst/'build').mkdir(parents=True,exist_ok=True)
(dst/'deliverables').mkdir(exist_ok=True)
for n in ['opening-poster.png','intent-poster.png']:shutil.copy2(src/'build'/n,dst/'build'/n)
s=(src/'build_deck.mjs').read_text(encoding='utf-8')
s=s.replace("const root='C:/workspace/Ticket_Guard/output/presentation-stage';","const root='C:/workspace/Ticket_Guard/output/presentation-stage-team';")
s=s.replace('본문 설명 13분 30초, 전환 여유 1분, 총 14분 30초.','본문 설명 13분 45초, 전환 여유 1분, 총 14분 45초.')
s=s.replace("'서론 · 기획 의도',45,","'서론 · 기획 의도',30,")
s=s.replace("'서론 · 구현 범위',30,","'서론 · 구현 범위',20,")
team="""
s=page('세 영역을 연결해 하나의 서비스를 만들었다','서론 · 팀원 소개',40,'팀장 류지예는 예매·관리자 화면과 웹 기능, 문서화를 담당했습니다. 홍석환은 MongoDB·Kafka·Spark 연결과 데이터 파이프라인, 이상탐지·관리자 지표를 담당했습니다. 설호현은 QA 대시보드와 자동 시험, 매크로봇, QA DB와 AWS 실행 환경을 담당했습니다. 프로젝트 흐름과 웹 기획·구성은 팀이 함께 논의하고 각자의 구현 영역을 연결했습니다.','왼쪽 류지예 → 가운데 홍석환 → 오른쪽 설호현. 각자의 역할과 대표 구현을 한 문장씩 설명하고 공동 설계로 마무리.','각 담당 영역을 연결한 결과가 다음의 예매·분석·검증 환경입니다.','현재 README 1.4 팀원 소개. 담당 범위와 주요 작업은 사용자 자료 기준.');
const team=[
 {name:'류지예',role:'팀장 · Frontend · UI · 문서',details:'예매·관리자 화면 구성\\n웹 기능 개선과 공통 테마\\nREADME·구조도·발표자료',handle:'github.com/callijee22-ship-it'},
 {name:'홍석환',role:'DB · 파이프라인 · 이상탐지',details:'MongoDB·Kafka·Spark 연결\\n데이터 적재·분석 처리\\n이상탐지·관리자 지표',handle:'github.com/SeokHwanHong'},
 {name:'설호현',role:'QA · 매크로봇 · 배포',details:'QA 대시보드·자동 시험\\n정상·매크로봇 구현\\nQA DB·AWS 실행 환경',handle:'github.com/seoloo'}
];
team.forEach((t,i)=>{const x=78+i*406;text(s,t.name,x,252,350,65,45,C.ink,true);text(s,t.role,x,335,350,65,25,C.purple,true);text(s,t.details,x,427,350,135,25);text(s,t.handle,x,589,350,30,17,C.muted);if(i<2)shape(s,'rect',x+375,264,1,340,C.line);});
caption(s,'프로젝트 흐름과 웹 기획·구성은 팀이 함께 논의하고, 담당 영역을 연결해 구현');
"""
anchor="s=page('직접 만든 서비스에서, 직접 검증한다'"
assert anchor in s
s=s.replace(anchor,team+'\n'+anchor)
(dst/'build_deck.mjs').write_text(s,encoding='utf-8')
s=(src/'embed_motion.py').read_text(encoding='utf-8').replace("root=Path('C:/workspace/Ticket_Guard/output/presentation-stage')","root=Path('C:/workspace/Ticket_Guard/output/presentation-stage-team')").replace('range(1,18)','range(1,19)')
(dst/'embed_motion.py').write_text(s,encoding='utf-8')
s=(src/'finalize.mjs').read_text(encoding='utf-8').replace("const root='C:/workspace/Ticket_Guard/output/presentation-stage';","const root='C:/workspace/Ticket_Guard/output/presentation-stage-team';").replace('TicketGuard_15min_Final.pptx','TicketGuard_15min_Team_Included.pptx').replace('explicitTotalSlideCount:17','explicitTotalSlideCount:18').replace('requiredNativeChartOwnerSlides:[15,16]','requiredNativeChartOwnerSlides:[16,17]')
(dst/'finalize.mjs').write_text(s,encoding='utf-8')
print('Prepared 18-slide revision with dedicated team slide; target 825 seconds + 60 seconds buffer.')
