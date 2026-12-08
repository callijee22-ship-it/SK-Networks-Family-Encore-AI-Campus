from pathlib import Path
import json,html
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak,KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from pypdf import PdfReader
r=Path(__file__).resolve().parents[1]
q=json.loads((r/'build/data-complete-questions.json').read_text(encoding='utf8'))
notes=json.loads((r/'build/data-complete-notes.json').read_text(encoding='utf8'))
pdfmetrics.registerFont(TTFont('Malgun','C:/Windows/Fonts/malgun.ttf'))
pdfmetrics.registerFont(TTFont('MalgunB','C:/Windows/Fonts/malgunbd.ttf'))
pdfmetrics.registerFontFamily('Malgun',normal='Malgun',bold='MalgunB')
ink=colors.HexColor('#211D33');purple=colors.HexColor('#7050CD');mint=colors.HexColor('#087C76');muted=colors.HexColor('#655F77');pale=colors.HexColor('#F1EDF9')
styles={
 'title':ParagraphStyle('title',fontName='MalgunB',fontSize=22,leading=31,textColor=ink,wordWrap='CJK',spaceAfter=12),
 'h':ParagraphStyle('h',fontName='MalgunB',fontSize=15,leading=22,textColor=purple,wordWrap='CJK',spaceAfter=10),
 'question':ParagraphStyle('question',fontName='MalgunB',fontSize=12,leading=18,textColor=ink,wordWrap='CJK',spaceAfter=6),
 'body':ParagraphStyle('body',fontName='Malgun',fontSize=10.5,leading=16,textColor=ink,wordWrap='CJK',spaceAfter=6),
 'small':ParagraphStyle('small',fontName='Malgun',fontSize=9,leading=13,textColor=muted,wordWrap='CJK'),
 'ref':ParagraphStyle('ref',fontName='MalgunB',fontSize=10,leading=15,textColor=mint,wordWrap='CJK',spaceAfter=4),
 'cell':ParagraphStyle('cell',fontName='Malgun',fontSize=9.3,leading=13,textColor=ink,wordWrap='CJK'),
}
def P(t,k='body'):return Paragraph(html.escape(t).replace('\n','<br/>'),styles[k])
checks={
'T1':'12쪽: 같은 토픽에서 원본 보관과 Spark 분석으로 분기되는 경로. 소비 그룹·보존 한도 설명은 해당 발표자 노트.',
'T2':'12~13쪽: 병렬 처리 가지와 ingest·network 처리/저장 구간. flow 역할은 12쪽 전체도와 14쪽 DB/화면.',
'T3':'12쪽: 원본 보관과 최신 flow 변경 표시. 13쪽: network 원본 대조. 14쪽: 공개 결과 조회 관계.',
'T4':'18쪽: DB 쓰기 확인 후 다음 위치를 기록하는 원본 시퀀스와 3파티션·14건 복구 표본 범위.',
'T5':'17쪽: 1시간 + 5분 여유, 미래 +30초, 제외 사유 및 공개 보류 조건.',
'T6':'13쪽: 원본의 5초 표기와 현재 1초 주석. 19쪽: 입력 상한 1,000건·DB 쓰기 200건 및 미측정 화면.',
'T7':'20쪽: S3 원본 규칙 행과 구현 기준/최적 임계값 검증 구분. 복구 제외 조건은 이 장의 노트·원문 코드.',
'T8':'20쪽: 웹 S3의 제한과 flow E1의 관찰 출력 비교. Spark 예매 중단 연결이 후속임을 명시.',
'T9':'16쪽: QA 정답표 분리. 21쪽: 11/24 Live 판정·집계 미측정. 11쪽: 탐지율 계산에 필요한 동일 Run 정답·판정.',
'T10':'22쪽: local[2] 로컬 계산, 단일 서버 자원 경합, 연결/부하 측정 후 역할 분리 순서.',
'D1':'7쪽: 6개 저장 분류별 건수와 18종 표기. 개별 18종 이름은 이 장의 집계 상세 노트 및 원본 CSV.',
'D2':'7쪽: 스캔·실행 연계·미연계 숫자의 범위를 별도 표기. 세 숫자의 합/차로 유실률을 계산하지 않음.',
'D3':'8쪽: 계정 44개와 대기열의 고유 시도 56개. 취소 14건은 6개 계정에서 발생했다는 설명.',
'D4':'8쪽: 이벤트 수·고유 계정·고유 예매 시도 세 열. 확정 성공/실패 계정이 겹친다는 하단 설명.',
'D5':'9쪽: SEAT_SOLD 37건, 실패 계정 29개/이후 성공 27개/성공 미확인 2개와 실제 두 레코드의 시각.',
'D6':'11쪽: 요청 이벤트 기준 53.2%와 연계 계정 기준 95.5%. flow의 1시간 고유 예매 시도 기준은 별도.',
'D7':'10쪽 왼쪽: prevention_evaluated 277건과 ticketing_action_received 261건. 원본 라우팅 목록과 대조.',
'D8':'10쪽 오른쪽: HTTP 345·미분류 46·성능 40·행동 22건. 사용자/시도 ID 누락, 이벤트 ID 존재.',
'D9':'11쪽: 결과물별 계산 기준과 해석 경계 표. 14쪽: 실제 관리자 UI와 결과 공개 버전 관계.',
'D10':'11쪽: 동일 Run의 정답·판정 필요. 16쪽: 독립 QA. 21쪽: 11/24 화면과 11/27 CSV가 다른 실행임을 표시.'}
sources={
'T1':'pipeline/docs/user_flow.md · raw_consumer/README.md',
'T2':'pipeline/README.md · 원본 파이프라인 구조도',
'T3':'pipeline/docs/user_flow.md · pipeline/docs/network_status.md',
'T4':'원본 파이프라인 설계서 11쪽 · raw_consumer/VALIDATION.md (11/06 기록)',
'T5':'pipeline/user_flow/runtime.py · pipeline/docs/user_flow.md',
'T6':'pipeline/configuration/ingest.py · pipeline/docs/validation.md',
'T7':'이상현상 정의와 탐지로직.pdf 4·7쪽 · web/services.py',
'T8':'이상현상 정의와 탐지로직.pdf 4·10쪽 · pipeline/docs/anomaly.md',
'T9':'QA인프라해설서.pdf 3쪽 · QA 및 매크로 봇.pdf 36쪽',
'T10':'QA인프라해설서.pdf 18~20쪽 · pipeline/docs/user_flow.md',
'D1':'Drive_booking-flow.csv 직접 집계 · raw_consumer/README.md',
'D2':'Drive_extraction-status.json',
'D3':'Drive_booking-flow.csv · Drive_users.csv',
'D4':'Drive_booking-flow.csv: eventType별 건수 및 ID 고유값',
'D5':'Drive_booking-flow.csv: 오류 코드 및 계정별 발생 시각 비교',
'D6':'Drive_booking-flow.csv · pipeline/docs/user_flow.md 지표 정의',
'D7':'Drive_booking-flow.csv · raw_consumer/README.md 명시적 라우팅',
'D8':'Drive_unattributed.csv: 분류별 집계 및 ID 필드 확인',
'D9':'pipeline/docs/user_flow.md · pipeline/docs/anomaly.md',
'D10':'동일 실행의 정답·판정 필요 · QA 설명서 36쪽과 11/27 추출 자료 구분'}
def refs(a):return ', '.join(str(n) for n in a)+'쪽'
def footer(c,doc):
 c.saveState();w,h=A4
 c.setStrokeColor(colors.HexColor('#DDD6EA'));c.line(44,43,w-44,43)
 c.setFont('Malgun',8);c.setFillColor(muted);c.drawString(44,29,'TicketGuard | 근거 페이지는 PPT 슬라이드 순서이며, 이 PDF의 쪽수가 아닙니다.')
 c.drawRightString(w-44,29,str(doc.page));c.restoreState()
def make_table(rows,widths,font='cell',rowbgs=True):
 data=[[P(str(t),font) for t in row] for row in rows]
 t=Table(data,colWidths=widths,hAlign='LEFT')
 t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),pale),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),.6,purple),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#FAF9FC')])]))
 return t
story=[P('TicketGuard\n예상 질문 · 답변 · 근거 페이지','title'),P('현재 24장 발표자료 기준 | 기술 질문 10개 + 데이터 질문 10개','ref'),P('답변의 핵심 근거는 표시한 PPT 본문에서 확인하고, 구현의 세부 조건은 해당 장의 발표자 노트와 원문 자료에서 확인합니다. 근거가 되는 실행 시점과 집계 단위를 구분했습니다.','body'),Spacer(1,8)]
rows=[['번호','질문 빠르게 찾기','PPT 근거']]
for x in q:rows.append([x['id'],x['question'],refs(x['slides'])])
story += [make_table(rows,[39,365,103]),Spacer(1,12),P('자료 범위: 11/27 CSV 실행과 11/24 Live Run 화면은 서로 다른 실행입니다. CSV 관측 비율은 전체 서비스 성공률이나 매크로 탐지율이 아닙니다.','small'),PageBreak()]
groups=[('기술 질문 1/3',q[:4]),('기술 질문 2/3',q[4:7]),('기술 질문 3/3',q[7:10]),('데이터 질문 1/3',q[10:14]),('데이터 질문 2/3',q[14:17]),('데이터 질문 3/3',q[17:20])]
for title,items in groups:
 story += [P(title,'h'),P('질문에 답한 뒤, 표시된 PPT 페이지의 구조·표·실제 화면을 짚어 설명하세요.','small'),Spacer(1,14)]
 for x in items:
  answer=x['answer'].replace('2초10','2초 10').replace('5초에서1초','5초에서 1초').replace('성능5배','성능 5배').replace('11월24일','11월 24일').replace('11월27일','11월 27일').replace('local[2]','local[2]')
  block=[Paragraph('<a name="'+x['id']+'"/>'+html.escape(x['id']+'  '+x['question']),styles['question']),P('답변  '+answer),P('PPT 근거 페이지  '+refs(x['slides']),'ref'),P('확인할 내용  '+checks[x['id']],'body'),P('추가 원문  '+sources[x['id']],'small'),Spacer(1,17)]
  story.append(KeepTogether(block))
 story.append(PageBreak())
story += [P('발표 시간표 · 24장 기준','title'),P('설명 13분 20초 + 화면 전환 여유 1분 = 총 14분 20초 계획','ref'),P('아래는 배분한 시간이며 실제 리허설로 검증한 소요시간이 아닙니다. 질문지의 전체 답변을 본 발표에서 읽는 시간은 포함하지 않았습니다. 표와 아키텍처의 핵심을 짚어 설명하는 계획입니다.','body')]
short=['로고·한 문장 소개','기획 배경','목적·구현 범위','팀원 소개','전체 배포 구조','실제 수집 기록 예시','데이터 범위·종류','계정·시도·이벤트 수','실패 원인·재시도 성공','미분류·미연계 사유','비율·지표 계산 기준','전체 파이프라인','Spark 역할 확대','DB 공개·관리자 화면','봇 설정·실행 UI','독립 QA·정답 분리','지연 이벤트 처리','저장 순서·장애 복구','튜닝 설정·측정 한계','탐지 규칙·차단 경계','실제 Live 결과','한계·현실적 확장','프로젝트 가치','마무리']
rows=[['PPT','핵심 설명','설명 배분','설명 누적']];elapsed=0
for x,label in zip(notes,short):
 elapsed+=x['seconds'];rows.append([str(x['slide']),label,str(x['seconds'])+'초',f'{elapsed//60}:{elapsed%60:02d}'])
story += [make_table(rows,[43,310,73,81]),Spacer(1,9),P('과정 5~21쪽에 설명 10분 30초를 배분했습니다. 서론 1~4쪽 1분 35초, 마무리 22~24쪽 1분 15초입니다. 전환 여유는 별도로 총 1분입니다.','small')]
path=r/'TicketGuard_예상질문_답변과근거페이지.pdf'
doc=SimpleDocTemplate(str(path),pagesize=A4,rightMargin=44,leftMargin=44,topMargin=43,bottomMargin=54,title='TicketGuard 예상 질문 - 답변과 PPT 근거 페이지',author='TicketGuard',pageCompression=1)
doc.build(story,onFirstPage=footer,onLaterPages=footer)
reader=PdfReader(path);texts=[p.extract_text() for p in reader.pages]
assert len(reader.pages)==8,len(reader.pages)
alltext='\n'.join(texts)
for x in q:assert x['id'] in alltext and ''.join(checks[x['id']].split()) in ''.join(alltext.split()),x['id']
assert '53.2%' in alltext and '95.5%' in alltext and '14분 20초' in alltext
print(json.dumps({'path':str(path),'pages':len(reader.pages),'questions':len(q),'question_ids':[x['id'] for x in q]},ensure_ascii=False))
