from pathlib import Path
import json,zipfile
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from pypdf import PdfReader
root=Path('output/presentation-rebuild');out=root/'deliverables'
items=json.loads((root/'build/slides.json').read_text(encoding='utf-8'))
old=json.loads(Path('output/presentation-15min/build/slides.json').read_text(encoding='utf-8'))
assert [x['script'] for x in old]==[x['script'] for x in items[:17]]
zold=zipfile.ZipFile('output/presentation-15min/deliverables/TicketGuard_15min.pptx');znew=zipfile.ZipFile(out/'TicketGuard_rebuilt.pptx')
notes=[f'ppt/notesSlides/notesSlide{i}.xml' for i in range(1,18)]
assert all(zold.read(n)==znew.read(n) for n in notes)
pdf=canvas.Canvas(str(out/'TicketGuard_rebuilt.pdf'),pagesize=(960,540));pdf.setTitle('TicketGuard - Project presentation');pdf.setAuthor('TicketGuard')
for i in range(1,22):
 pdf.drawImage(str(root/f'build/slide-{i:02}.png'),0,0,width=960,height=540);pdf.showPage()
pdf.save();assert len(PdfReader(out/'TicketGuard_rebuilt.pdf').pages)==21
font=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',18)
im=Image.new('RGB',(1280,1158),'#E8E5FC');d=ImageDraw.Draw(im)
for j,i in enumerate([4,6,7,8,12,16]):
 x=j%2*640;y=j//2*386
 im.paste(Image.open(root/f'build/slide-{i:02}.png').convert('RGB').resize((640,360),Image.Resampling.LANCZOS),(x,y))
 d.text((x+18,y+362),f'{i:02} / {items[i-1]["title"]}',font=font,fill='#302658')
im.save(out/'TicketGuard_rebuilt_preview.png')
text='''# 발표자료 구성 및 자료 반영표

발표 본문 17장 / 설명 13분 30초 / 전환 여유 1분 30초 / 질의응답용 부록 4장.

기존 발표 대본과 본문 17장의 발표자 노트는 그대로 유지했습니다.

| 순서 | 주제 | 자료 반영 |
|---|---|---|
| 1~3 | 서론: 시작 배경, 구현 목표, 기능과 팀 역할 | 기획서 1~7쪽, README 1.1~1.4·2.2 |
| 4 | 전체 아키텍처 | 첨부 kafka-spark 파이프라인.png, README 2.1 |
| 5 | 브라우저·서버 수집과 식별 기준 | 1주차 실제 수집 데이터 목록·입력-kafka 데이터 형태, README 2.3 |
| 6 | 원본 보관과 독립 소비 | 1주차 db구성 분기 로직.png·원본데이터 적재 컬렉션, README 2.4·2.12 |
| 7 | Spark ingest·flow·network | 4주차 파이프라인 도식 확대, README 2.4 |
| 8 | 논리 DB와 공개 계약 | 4주차 DB 전체구조 ERD.png·DB 전체 구조.pdf, README 2.5 |
| 9 | 관리자 조회 기능 | 1주차 대시보드 시안1.png, 현재 동작은 README 2.9 |
| 10 | 서버 정책과 이상 관측 | README 2.8 |
| 11~12 | 봇 이동과 QA 구조 | QA 구현 결과 보고 1~6쪽, README 2.10~2.11·QA 흐름 그림 |
| 13~14 | 지연 이벤트와 복구 | 파이프라인 설계서의 실패·재처리 구조, README 2.6·2.12 |
| 15 | 설정 개선과 공개 시간 그래프 | README 2.7·2.12, pipeline/docs/validation.md |
| 16 | 실제 예매·전달 결과 그래프 | QA 구현 결과 보고 10~11쪽, README 2.12 |
| 17 | 가치와 확장 방향 | 기획서 확장 부분, README 3.1~3.3 |
| 18~21 | 부록: 전체 파이프라인·ERD·업무 관계·초기 화면 기획 | 첨부 원본 및 README 구조도 |

## 편집 기준

- 초기 기획의 기술과 목표는 시작 배경으로 사용하고 현재 구현은 main README를 기준으로 설명했습니다.
- 대시보드 시안 수치는 설계 예시로 표시하고 실제 시험 그래프와 구분했습니다.
- 36ms는 Kafka 전달 지연 p95입니다.
- 공개 시간은 구성 조건이 다른 두 실행의 기록이며 재시작 첫 회차에 준비·재처리가 포함됩니다.
- QA 담당자 수정 예정인 2.10~2.11은 본문 11~12장에 모아 교체할 수 있게 했습니다.
- 전체 구조도는 원본 연결 관계를 보존하고 일부 장에서는 영역을 확대했습니다.
'''
(out/'자료반영표.md').write_text(text,encoding='utf-8-sig')
print(json.dumps({'slides':21,'main':17,'appendix':4,'seconds':810,'original_notes_unchanged':17,'pdf_pages':21}))
