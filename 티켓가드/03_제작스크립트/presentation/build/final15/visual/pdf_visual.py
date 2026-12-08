from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import json,posixpath,re,html,hashlib
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak,KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from pypdf import PdfReader
root=Path('C:/workspace/Ticket_Guard/output/presentation');b=root/'build/final15/visual';out=root/'final15_화면수정본'
d=json.loads((b/'content.json').read_text(encoding='utf8'))
source=(root/'build/final15/package.py').read_text(encoding='utf8')
source=source[source.index("pdfmetrics.registerFont(TTFont('K'"):]
source=source.replace('22장 최종 v4 기준','22장 화면수정 v5 기준').replace('22장 최종 v4 기준.','22장 화면수정 v5 기준.')
source=source.replace('공백 제외 3,476자',f"공백 제외 {d['chars']:,}자")
source=source.replace('6장: 웹에서 생긴 기록, Kafka, 원본 보관과 분석 가지, 결과 저장 순서로 짚기.','6~7장: 웹 기록과 Kafka, 각 처리 경로의 저장 DB 이름을 짚고 목적별 저장 내용을 설명하기.')
source=source.replace('18장: 추출 CSV에서 확인한 행동·예매·인증·HTTP 저장 분류를 보여 주기.','18장: ticketguard_raw와 behavior_events 등 실제 컬렉션 이름, 저장 건수와 데이터 예시를 보여 주기.')
source=source.replace('① 이번 첨부 최종 v4의 화면과 수치','① 첨부 최종 v4의 수치를 유지하고 저장 DB·컬렉션을 화면에 추가한 v5')
source=source.replace("print('PDF pages:',len(reader.pages),'Package changed parts:',len(changed))","print('Updated PDF pages:',len(reader.pages),'script chars:',d['chars'])")
exec(compile(source,'visual_pdf','exec'))
