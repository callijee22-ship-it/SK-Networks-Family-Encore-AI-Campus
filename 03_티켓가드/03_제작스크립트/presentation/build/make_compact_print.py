from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from io import BytesIO
from PIL import Image
import json,html,itertools
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4,landscape
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from pypdf import PdfReader,PdfWriter

root=Path('C:/workspace/Ticket_Guard/output');b=root/'presentation/build/compact-print';b.mkdir(exist_ok=True)
out=root/'pdf/9쪽_인쇄본';out.mkdir(exist_ok=True)
pdfmetrics.registerFont(TTFont('K','C:/Windows/Fonts/malgun.ttf'))
pdfmetrics.registerFont(TTFont('KB','C:/Windows/Fonts/malgunbd.ttf'))

def prepare():
 source=root/'presentation/final15_화면수정본/TicketGuard_최종_v5_화면수정_15분발표.pptx'
 with ZipFile(source) as z,ZipFile(b/'static-for-print.pptx','w',ZIP_DEFLATED) as w:
  for item in z.infolist():
   data=z.read(item.filename)
   if item.filename in ['ppt/media/motion-1.gif','ppt/media/motion-2.gif']:
    im=Image.open(BytesIO(data));im.seek(49 if item.filename.endswith('motion-1.gif') else 45)
    frame=im.convert('RGB');buf=BytesIO();frame.save(buf,format='GIF');data=buf.getvalue()
   w.writestr(item,data)
 print('Prepared print-only still frames; original PPTX unchanged.')

def create():
 w,h=landscape(A4); ppt=out/'TicketGuard_PPT_인쇄용_6쪽.pdf'
 c=canvas.Canvas(str(ppt),pagesize=landscape(A4));c.setTitle('TicketGuard v5 PPT 인쇄용 - 4슬라이드씩 6쪽')
 margin=25;gap=12;cw=(w-2*margin-gap)/2;ch=cw*9/16
 # Four slides as 2 columns × 2 rows. Keep their original 16:9 ratio.
 top=h-63
 for start in range(1,23,4):
  for k,n in enumerate(range(start,min(start+4,23))):
   x=margin+(k%2)*(cw+gap);y=top-(k//2)*(ch+41)-ch
   c.drawImage(str(b/f'slide-{n:02}.png'),x,y,width=cw,height=ch)
   c.setStrokeColor(colors.HexColor('#BBBBBB'));c.setLineWidth(.4);c.rect(x,y,cw,ch,stroke=1,fill=0)
  c.showPage()
 c.save()

 rows=json.loads((root/'presentation/build/print-script/script.json').read_text(encoding='utf8'))
 # Full-width paragraphs remove excess sentence-by-sentence whitespace.
 w,h=A4
 body=ParagraphStyle('body',fontName='K',fontSize=10.3,leading=14.5,wordWrap='CJK',spaceAfter=7)
 heading=ParagraphStyle('heading',fontName='KB',fontSize=11,leading=15,spaceAfter=3,wordWrap='CJK')
 blocks=[];heights=[]
 for i,(title,sec,text) in enumerate(rows,1):
  a=Paragraph(html.escape(f'{i:02}장. {title}  ({sec}초)'),heading)
  p=Paragraph(html.escape(text.replace('\n',' ')),body)
  blocks.append([a,p]);heights.append(a.wrap(509,1000)[1]+p.wrap(509,1000)[1]+10)
 choices=[]
 for a in range(1,21):
  for z in range(a+1,22):
   sizes=[sum(heights[:a]),sum(heights[a:z]),sum(heights[z:])]
   choices.append((max(sizes),a,z,sizes))
 best=min(choices)
 print('Script page partition:',best)
 assert best[0]<742,best
 story=[];cuts=[0,best[1],best[2],22]
 for page in range(3):
  if page:story.append(PageBreak())
  for block in blocks[cuts[page]:cuts[page+1]]:story.extend(block)
 def foot(can,doc):
  can.setFont('K',8);can.setFillColor(colors.HexColor('#555555'))
  can.drawString(43,h-24,'TicketGuard · 읽는 대본 / 제목·괄호의 시간은 읽지 않음')
  can.drawString(43,23,'본문 약 13분 + 전환 약 1분 목표 / 실제 리허설 별도')
  can.drawRightString(w-43,23,f'{doc.page} / 3')
 script=out/'TicketGuard_발표대본_인쇄용_3쪽.pdf'
 SimpleDocTemplate(str(script),pagesize=A4,leftMargin=43,rightMargin=43,topMargin=40,bottomMargin=40,title='TicketGuard v5 발표 대본 - 3쪽 인쇄용').build(story,onFirstPage=foot,onLaterPages=foot)
 sr=PdfReader(script);assert len(sr.pages)==3
 text=''.join(''.join(p.extract_text().split()) for p in sr.pages)
 for i,row in enumerate(rows,1):assert ''.join(row[2].split()) in text,i
 pr=PdfReader(ppt);assert len(pr.pages)==6
 merged=PdfWriter();merged.append(str(ppt));merged.append(str(script));merged.write(out/'TicketGuard_PPT와대본_합본_총9쪽.pdf')
 assert len(PdfReader(out/'TicketGuard_PPT와대본_합본_총9쪽.pdf').pages)==9
 (b/'partition.json').write_text(json.dumps({'cuts':cuts,'heights':best[3]},indent=2),encoding='utf8')
 print('Created PPT 6 pages + complete script 3 pages = 9 pages.')

if __name__=='__main__':
 import sys
 prepare() if len(sys.argv)>1 and sys.argv[1]=='prepare' else create()
