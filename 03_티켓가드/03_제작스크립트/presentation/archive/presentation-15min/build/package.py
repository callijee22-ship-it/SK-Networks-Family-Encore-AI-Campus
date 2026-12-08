from pathlib import Path
import json
from PIL import Image,ImageOps,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from pypdf import PdfReader
root=Path('output/presentation-15min'); out=root/'deliverables'
slides=json.loads((root/'build/slides.json').read_text(encoding='utf-8'))
pdf=canvas.Canvas(str(out/'TicketGuard_15min.pdf'),pagesize=(960,540))
pdf.setTitle('TicketGuard - 15 minute presentation')
pdf.setAuthor('TicketGuard')
for i in range(1,18):
    pdf.drawImage(str(root/f'build/slide-{i:02}.png'),0,0,width=960,height=540)
    pdf.showPage()
pdf.save()
assert len(PdfReader(out/'TicketGuard_15min.pdf').pages)==17
clock=lambda n:f'{n//60:02}:{n%60:02}'
lines=['# TicketGuard 15분 발표 대본','','화면 17장 · 설명 13분 30초 · 전환과 호흡 여유 1분 30초','','| 구간 | 슬라이드 | 권장 설명 시간 |','|---|---|---|','| 서론 | 1~3 | 2분 |','| 과정 | 4~16 | 10분 30초 |','| 마무리 | 17 | 1분 |','| 전환·호흡 여유 | 전체 | 1분 30초 |','','## 진행표','','| 장 | 주제 | 설명 구간 | 배정 |','|---|---|---|---|']
elapsed=0
for s in slides:
    end=elapsed+s['seconds']
    lines.append(f"| {s['slide']} | {s['title']} | {clock(elapsed)}~{clock(end)} | {s['seconds']}초 |")
    elapsed=end
lines+=['','시간표는 전환 여유를 제외한 설명 기준입니다. 아키텍처와 봇 이동 경로는 화면의 화살표를 짚으며 설명합니다. 실전 리허설에서 14분 전후로 끝나도록 호흡과 속도를 조정하면 됩니다.','','## 교체할 부분','','README 2.10~2.11의 담당자 수정 내용을 11장(QA 트래픽), 12장(QA 채점)에 반영합니다. 16장 시험 결과는 별도의 실행 기록을 근거로 둔 수치이므로, 새 시험값을 받으면 시험 조건과 함께 갱신합니다.','','## 장별 대본','']
for s in slides:
    lines += [f"### {s['slide']:02}. {s['title']} · {s['seconds']}초",'',s['script'],'',f"검토 근거: {s['source']}",'']
lines += ['## 발표 시 수치 설명','','- 36ms는 이벤트 발생부터 Kafka 도착까지의 전달 지연 p95입니다. 전체 분석·대시보드 반영 시간이 아닙니다.','- 공개 관측 시간 표는 구성 조건이 다른 두 실행의 기록입니다. 동일 조건의 성능 개선률로 해석하지 않습니다.','- 50명 시험의 봇 15명은 예매를 완료했습니다. 이후 정책 구현과 이 시험 결과를 분리해 설명합니다.','- 슬라이드의 짧은 문구를 그대로 읽기보다, 도식과 처리 의도를 장별 대본으로 설명합니다.','']
(out/'TicketGuard_발표대본.md').write_text('\n'.join(lines),encoding='utf-8-sig')
font=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',20)
preview=Image.new('RGB',(1280,1158),'#E8E5FC'); draw=ImageDraw.Draw(preview)
for j,i in enumerate([1,4,10,13,15,16]):
    x=(j%2)*640;y=(j//2)*386
    frame=Image.open(root/f'build/slide-{i:02}.png').convert('RGB').resize((640,360),Image.Resampling.LANCZOS)
    preview.paste(frame,(x,y));draw.text((x+18,y+362),f'{i:02} / {slides[i-1]["title"]}',font=font,fill='#302658')
preview.save(out/'TicketGuard_preview.png')
print(json.dumps({'pdf_pages':17,'talk_seconds':elapsed,'files':[str(p) for p in out.iterdir()]},ensure_ascii=False))
