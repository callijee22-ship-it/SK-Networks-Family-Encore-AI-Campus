from pathlib import Path
import json,hashlib,zipfile
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from pypdf import PdfReader
root=Path('output/presentation-15min-v2');out=root/'deliverables'
old=json.loads(Path('output/presentation-15min/build/slides.json').read_text(encoding='utf-8'))
new=json.loads((root/'build/slides.json').read_text(encoding='utf-8'))
assert [s['script'] for s in old]==[s['script'] for s in new]
oldppt=zipfile.ZipFile('output/presentation-15min/deliverables/TicketGuard_15min.pptx');newppt=zipfile.ZipFile(out/'TicketGuard_15min.pptx')
notes=[n for n in oldppt.namelist() if n.startswith('ppt/notesSlides/notesSlide') and n.endswith('.xml')]
assert all(oldppt.read(n)==newppt.read(n) for n in notes)
pdf=canvas.Canvas(str(out/'TicketGuard_15min.pdf'),pagesize=(960,540));pdf.setTitle('TicketGuard - Functions and Results')
for i in range(1,18):
 pdf.drawImage(str(root/f'build/slide-{i:02}.png'),0,0,width=960,height=540);pdf.showPage()
pdf.save();assert len(PdfReader(out/'TicketGuard_15min.pdf').pages)==17
font=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',18)
im=Image.new('RGB',(1280,1158),'#E8E5FC');d=ImageDraw.Draw(im)
for j,i in enumerate([4,5,6,13,15,16]):
 x=j%2*640;y=j//2*386
 im.paste(Image.open(root/f'build/slide-{i:02}.png').convert('RGB').resize((640,360),Image.Resampling.LANCZOS),(x,y))
 d.text((x+18,y+362),f'{i:02} / {new[i-1]["title"]}',font=font,fill='#302658')
im.save(out/'TicketGuard_preview.png')
print(json.dumps({'slides':17,'charts':2,'notes_identical':len(notes),'pdf_pages':17,'script_unchanged':True}))
