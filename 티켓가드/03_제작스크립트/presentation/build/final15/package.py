from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
import json,posixpath,re,html,hashlib
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak,KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from pypdf import PdfReader

root=Path('C:/workspace/Ticket_Guard/output/presentation'); b=root/'build/final15';out=root/'final15'
d=json.loads((b/'content.json').read_text(encoding='utf8'))
src=Path('C:/Users/Playdata/Downloads/TicketGuard_발표자료_최종_v4.pptx')
ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
def tag(prefix,name):return '{'+ns[prefix]+'}'+name
patched={}
with ZipFile(src) as z:
 for s in d['slides']:
  rel=E.fromstring(z.read(f"ppt/slides/_rels/slide{s['n']}.xml.rels"))
  relation=next(r for r in rel if r.get('Type','').endswith('/notesSlide'))
  target=relation.get('Target')
  path=target.lstrip('/') if target.startswith('/') else posixpath.normpath(posixpath.join('ppt/slides',target))
  note=E.fromstring(z.read(path))
  bodies=note.xpath('//p:sp[p:nvSpPr/p:nvPr/p:ph[@type="body"]]/p:txBody',namespaces=ns)
  assert len(bodies)==1
  body=bodies[0]
  for child in list(body):
   if child.tag==tag('a','p'):body.remove(child)
  for line in s['note'].split('\n'):
   p=E.SubElement(body,tag('a','p'));run=E.SubElement(p,tag('a','r'))
   prop=E.SubElement(run,tag('a','rPr'));prop.set('lang','ko-KR')
   t=E.SubElement(run,tag('a','t'));t.text=line
  patched[path]=E.tostring(note,encoding='UTF-8',xml_declaration=True,standalone=True)
 candidate=b/'candidate.pptx'
 with ZipFile(candidate,'w',ZIP_DEFLATED) as dest:
  for item in z.infolist():dest.writestr(item,patched.get(item.filename,z.read(item.filename)))
with ZipFile(src) as a,ZipFile(candidate) as c:
 assert set(a.namelist())==set(c.namelist())
 changed=[n for n in a.namelist() if a.read(n)!=c.read(n)]
 assert len(changed)==22 and all(n in patched for n in changed)
 for s in d['slides']:
  assert s['script'] in s['note']
(b/'package-preservation.json').write_text(json.dumps({'only_changed':changed,'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'slide_count':22,'total_seconds':d['total'],'script_chars':d['chars']},ensure_ascii=False,indent=2),encoding='utf8')

pdfmetrics.registerFont(TTFont('K','C:/Windows/Fonts/malgun.ttf'))
pdfmetrics.registerFont(TTFont('KB','C:/Windows/Fonts/malgunbd.ttf'))
pdfmetrics.registerFontFamily('K',normal='K',bold='KB')
ink=colors.HexColor('#241E35');violet=colors.HexColor('#6742B7');mint=colors.HexColor('#087F77');gray=colors.HexColor('#6E6679')
styles={
 'title':ParagraphStyle('title',fontName='KB',fontSize=25,leading=34,spaceAfter=16,textColor=ink,wordWrap='CJK'),
 'h':ParagraphStyle('h',fontName='KB',fontSize=16,leading=23,spaceAfter=12,textColor=violet,wordWrap='CJK'),
 'sub':ParagraphStyle('sub',fontName='KB',fontSize=11.5,leading=18,spaceAfter=7,textColor=mint,wordWrap='CJK'),
 'body':ParagraphStyle('body',fontName='K',fontSize=11,leading=18.5,spaceAfter=9,textColor=ink,wordWrap='CJK'),
 'script':ParagraphStyle('script',fontName='K',fontSize=12,leading=21,spaceAfter=12,textColor=ink,wordWrap='CJK'),
 'small':ParagraphStyle('small',fontName='K',fontSize=8.8,leading=14,spaceAfter=6,textColor=gray,wordWrap='CJK'),
 'cell':ParagraphStyle('cell',fontName='K',fontSize=9,leading=13,textColor=ink,wordWrap='CJK'),
}
def P(t,k='body'):return Paragraph(html.escape(t).replace('\n','<br/>'),styles[k])
def tm(t):return f'{t//60:02}:{t%60:02}'
def table(rows,widths):
 t=Table([[P(str(c),'cell') for c in row] for row in rows],colWidths=widths,repeatRows=1,hAlign='LEFT')
 t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#F0EBF8')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),.7,violet),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#E3DFE9')),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
 return t
story=[]
story += [P('TicketGuard\n15분 발표 준비자료','title'),P('본문 12분 55초 + 전환 1분 03초 = 계획 13분 58초','sub'),P('22장 최종 v4 기준. 발표자 노트와 이 문서의 대본은 같습니다. 본 발표에서는 장별 ‘발표 본문’만 읽고, 화면 짚기와 질문·답변은 연습할 때 확인하세요.'),P('먼저 기억할 한 문장','h'),P('예매 웹의 행동과 서버 응답을 Kafka로 보내고, 원본 보관과 분석이 같은 입력을 각자 읽어 MongoDB에 저장합니다. 관리자는 공개된 결과를 읽고, QA는 자체 정답표로 판정을 대조합니다.'),P('실제로 보여 줄 순서','h')]
for t in ['6장: 웹에서 생긴 기록, Kafka, 원본 보관과 분석 가지, 결과 저장 순서로 짚기.','8장: 사용자·예매 시도·요청 ID를 구분하고 좌석 D7 예시를 설명하기.','12장: 계산 결과를 저장한 뒤 공개 버전을 바꾸는 순서를 짚기.','18장: 추출 CSV에서 확인한 행동·예매·인증·HTTP 저장 분류를 보여 주기.','19~20장: 요청 수와 계정 수의 차이를 분수의 분모로 설명하기.']:
 story.append(P(t))
story += [P('시간 운영','h'),P('계획 종료 13:58, 15:00까지 여유 1:02입니다. 질의응답은 본문 계획에 포함하지 않았습니다. 글자 수는 공백 제외 3,476자이며, 숫자의 발음과 화면을 짚는 동작까지 포함한 실제 시간은 소리 내어 리허설로 확인해야 합니다.'),P('14분을 넘길 것 같으면 4장의 역할 설명, 10장의 설정 설명, 18장의 분류 예시를 한 문장씩 줄이세요. 6장의 데이터 흐름, 20장의 분모 구분, 21장의 후속 과제는 유지하세요.'),PageBreak()]
story += [P('장별 시간표와 진행 확인','h')]
timing=table([['장','슬라이드','시작','종료','본문']]+[[s['n'],s['title'],tm(s['start']),tm(s['end']),str(s['seconds'])+'초'] for s in d['slides']],[32,282,47,47,47])
timing.setStyle(TableStyle([('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
story.append(timing)
checkpoints=', '.join(f"{n}장 종료 {tm(d['slides'][n-1]['end'])}" for n in (6,12,17))
story += [Spacer(1,15),P('시작·종료는 본문 배정 시간입니다. 장 사이 3초 전환을 누적했습니다. '+checkpoints+'를 기준으로 진행을 점검하세요.','small'),PageBreak()]
for start in (0,3):
 story += [P('DB 설명 메모 '+('1 / 2' if start==0 else '2 / 2'),'h'),P('DB는 데이터를 보관하는 공간, 컬렉션은 비슷한 종류의 기록을 모아 놓는 묶음, 문서는 저장된 기록 한 건입니다. 아래 이름은 설계·코드의 기본 논리 DB 이름입니다. 실제 이름과 배치는 실행 설정에 따라 확인합니다.','small')]
 for item in d['db'][start:start+3]:
  role,source,db,stored,method,ref=item
  story += [P(role+' · '+db,'sub'),P('가져오는 곳: '+source),P('저장하는 것: '+stored),P('처리·조회 방식: '+method),P('근거: '+ref,'small'),Spacer(1,9)]
 story += [P('발표에서 쓸 표현','sub'),P('“원본을 그대로 남기는 저장소와, 화면에서 볼 수 있도록 계산한 결과 저장소를 분리했습니다.”' if start==0 else '“정답은 QA에만 두고, 시스템 판정은 읽기 전용으로 가져와 비교합니다.”'),PageBreak()]
for j in range(0,22,2):
 for s in d['slides'][j:j+2]:
  story += [P(f"{s['n']:02} · {s['title']}",'h'),P(f"{tm(s['start'])} 시작 / 본문 {s['seconds']}초 / {tm(s['end'])} 종료",'sub'),P('화면: '+s['cue'],'small'),P(s['script'],'script'),P('기억할 말: '+s['key'],'small'),Spacer(1,16)]
 story.append(PageBreak())
for j in range(0,len(d['qa']),4):
 story.append(P('예상 질문과 30초 답변','h'))
 for k,q in enumerate(d['qa'][j:j+4],j+1):
  story += [P(f'Q{k:02}. '+q[0],'sub'),P(q[1]),P('PPT '+q[2]+' / 근거: '+q[3],'small'),Spacer(1,12)]
 story.append(PageBreak())
story += [P('발표 직전 연습과 자료 기준','h'),P('1. 6장만 먼저 연습하세요. 입력 → 전달 → 원본 보관과 분석 → 결과 저장 → 관리자 순서를 화면에서 짚으며 설명합니다.'),P('2. 첫 리허설은 타이머를 켜고 본문만 읽으세요. 13:58보다 늦어진 장을 표시하고, 두 번째는 화면을 넘기며 실제 발표처럼 연습합니다.'),P('3. PowerPoint의 발표자 보기에서 본문과 화면 짚기를 확인하세요. 표지 모션과 영상은 발표할 PC에서 한 번 재생해 확인합니다.'),P('리허설 기록','sub'),table([['회차','총 시간','막힌 장','줄일 문장'],['1회','','',''],['2회','','',''],['3회','','','']],[45,75,110,225]),Spacer(1,18),P('최종 자료의 우선순위','sub'),P('① 이번 첨부 최종 v4의 화면과 수치 ② 이번 첨부 변경 근거서와 대본 가이드 ③ 앞선 채팅에서 확인한 공유 자료·추출 CSV ④ 최종 v4가 참조한 main 5a94531의 코드·문서. 예전 24장용 질문 자료의 장 번호는 이번 22장 기준으로 다시 연결했습니다.','small'),P('접근한 기존 자료','sub'),P('이전 채팅 “발표자료 템플릿 만들기”와 “발표자료 시안 3가지 만들기”, output/presentation/sources에 확보되어 있던 공유 기획서, 입력·수집 명세, 원본 컬렉션, DB 구조, Kafka·Spark 파이프라인, QA·매크로 봇·인프라·구현 결과와 AWS 배포 자료, 11월 27일 추출 CSV와 상태 JSON을 사용했습니다. 모든 과거 업로드를 빠짐없이 재조회한 것은 아니며, 현재 서비스나 운영 DB에 재접속한 결과도 아닙니다.','small'),P('사실을 정확히 말하기','sub'),P('90%·70%·1%는 합격 목표입니다. 200명은 화면의 과거 설정입니다. 53.2%와 95.5%는 추출 표본의 요청·계정 기준입니다. 1초는 처리 주기이며 차트는 DB 공개 문서 관측 시간입니다. 자원 경합은 부하 실패 원인 후보입니다. 이 구분을 유지하면 질문에도 같은 기준으로 답할 수 있습니다.','small')]
def footer(c,doc):
 c.setFont('K',8);c.setFillColor(gray);c.drawString(42,25,'TicketGuard · 발표자용 / 22장 최종 v4 기준');c.drawRightString(A4[0]-42,25,str(doc.page))
pdf=out/'TicketGuard_15분_발표대본_DB설명_질문답변.pdf'
SimpleDocTemplate(str(pdf),pagesize=A4,rightMargin=42,leftMargin=42,topMargin=38,bottomMargin=45,title='TicketGuard 15분 발표 준비자료',author='TicketGuard').build(story,onFirstPage=footer,onLaterPages=footer)
text='\n\n'.join(f"{s['n']:02} · {s['title']}\n{tm(s['start'])} 시작 / {s['seconds']}초\n[화면] {s['cue']}\n\n{s['script']}" for s in d['slides'])
(out/'TicketGuard_읽는대본.txt').write_text('TicketGuard · 계획 13분 58초 / 본문만 읽기\n\n'+text,encoding='utf-8-sig')
reader=PdfReader(pdf)
alltext=''.join(p.extract_text() for p in reader.pages)
for phrase in ['13분 58초','ticketguard_raw','ticketguard_flow','53.2%','95.5%','SEAT_SOLD']:
 assert phrase in alltext,phrase
for s in d['slides']:
 assert ''.join(s['script'].split()) in ''.join(alltext.split()),s['n']
print('PDF pages:',len(reader.pages),'Package changed parts:',len(changed))
