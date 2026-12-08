from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from io import BytesIO
from PIL import Image
from lxml import etree as E
import subprocess,json,hashlib

root=Path('C:/workspace/Ticket_Guard/output/presentation')
b=root/'build/logo-compat';out=root/'자동재생_수정본';out.mkdir(exist_ok=True)
ffmpeg=next((b/'tools').glob('ffmpeg*.exe'))
src=root/'final15_화면수정본/TicketGuard_최종_v5_화면수정_15분발표.pptx'
logo=Path('C:/Users/Playdata/Downloads/TicketGuard_layered_logo_loop.gif')
news=b/'news-original.gif'
assets={}
for key,input_file,title,posterframe in [('logo',logo,'TicketGuard_로고',55),('news',news,'TicketGuard_보도자료',20)]:
 dest=out/(title+'.mp4')
 cmd=[str(ffmpeg),'-hide_banner','-loglevel','error','-y','-ignore_loop','1','-i',str(input_file),'-vf','fps=30','-c:v','libx264','-profile:v','baseline','-level:v','3.1','-pix_fmt','yuv420p','-preset','medium','-crf','18','-an','-movflags','+faststart',str(dest)]
 subprocess.run(cmd,check=True)
 subprocess.run([str(ffmpeg),'-hide_banner','-loglevel','error','-i',str(dest),'-f','null','-'],check=True,stdout=subprocess.DEVNULL)
 # Video thumbnails are internal presentation parts, not separate static deliverables.
 im=Image.open(input_file);im.seek(posterframe);buf=BytesIO();im.convert('RGB').save(buf,format='PNG')
 durations=[]
 for i in range(im.n_frames):im.seek(i);durations.append(im.info.get('duration',50))
 assets[key]=dict(video=dest,poster=buf.getvalue(),duration=sum(durations),frames=im.n_frames)
 print(key,round(dest.stat().st_size/1024),'KiB',sum(durations),'ms, video decode passed')

P='http://schemas.openxmlformats.org/presentationml/2006/main'
A='http://schemas.openxmlformats.org/drawingml/2006/main'
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
P14='http://schemas.microsoft.com/office/powerpoint/2010/main'
REL='http://schemas.openxmlformats.org/package/2006/relationships'
CT='http://schemas.openxmlformats.org/package/2006/content-types'
NS={'p':P,'a':A,'r':R,'p14':P14}
def xml(el):return E.tostring(el,xml_declaration=True,encoding='UTF-8',standalone=True)
patch={};added={};audit=[]
with ZipFile(src) as z:
 for key,v in assets.items():
  added[f'ppt/media/ticketguard-{key}.mp4']=v['video'].read_bytes()
  added[f'ppt/media/ticketguard-{key}-poster.png']=v['poster']
 for num,key,loop in [(1,'logo',True),(2,'news',False),(22,'logo',True)]:
  spath=f'ppt/slides/slide{num}.xml';rpath=f'ppt/slides/_rels/slide{num}.xml.rels'
  slide=E.fromstring(z.read(spath));rels=E.fromstring(z.read(rpath))
  pic=slide.find('.//p:pic',NS);assert pic is not None
  nv=pic.find('p:nvPicPr',NS);cp=nv.find('p:cNvPr',NS);spid=cp.get('id')
  cp.set('name',f'TicketGuard {key} - automatic playback')
  cp.set('descr','슬라이드 진입 시 자동 재생 / '+('반복 재생' if loop else '1회 재생'))
  for el in cp.findall('a:hlinkClick',NS):cp.remove(el)
  E.SubElement(cp,f'{{{A}}}hlinkClick',action='ppaction://media')
  app=nv.find('p:nvPr',NS)
  for el in list(app):
   if E.QName(el).localname in ['videoFile','extLst']:app.remove(el)
  E.SubElement(app,f'{{{A}}}videoFile',{f'{{{R}}}link':'rIdTGVideo'})
  extlst=E.SubElement(app,f'{{{P}}}extLst');ext=E.SubElement(extlst,f'{{{P}}}ext',uri='{DAA4B4D4-6D71-4841-9C94-3DE7FCFB9230}')
  E.SubElement(ext,f'{{{P14}}}media',{f'{{{R}}}embed':'rIdTGMedia'},nsmap={'p14':P14})
  blip=pic.find('p:blipFill/a:blip',NS);oldrid=blip.get(f'{{{R}}}embed');blip.set(f'{{{R}}}embed','rIdTGPoster')
  for el in list(rels):
   if el.get('Id')==oldrid:rels.remove(el)
  for rid,typ,target in [('rIdTGVideo',R+'/video',f'../media/ticketguard-{key}.mp4'),('rIdTGMedia','http://schemas.microsoft.com/office/2007/relationships/media',f'../media/ticketguard-{key}.mp4'),('rIdTGPoster',R+'/image',f'../media/ticketguard-{key}-poster.png')]:
   E.SubElement(rels,f'{{{REL}}}Relationship',Id=rid,Type=typ,Target=target)
  for el in slide.findall('p:timing',NS):slide.remove(el)
  # Start media at time zero in the slide's timing root; no click condition.
  timing=E.Element(f'{{{P}}}timing');tnlst=E.SubElement(timing,f'{{{P}}}tnLst');par=E.SubElement(tnlst,f'{{{P}}}par')
  rootnode=E.SubElement(par,f'{{{P}}}cTn',id='1',dur='indefinite',restart='never',nodeType='tmRoot')
  children=E.SubElement(rootnode,f'{{{P}}}childTnLst');video=E.SubElement(children,f'{{{P}}}video')
  media=E.SubElement(video,f'{{{P}}}cMediaNode',vol='0')
  attrs=dict(id='2',fill='hold',display='0')
  if loop:attrs['repeatCount']='indefinite'
  ct=E.SubElement(media,f'{{{P}}}cTn',**attrs);conds=E.SubElement(ct,f'{{{P}}}stCondLst');E.SubElement(conds,f'{{{P}}}cond',delay='0')
  target=E.SubElement(media,f'{{{P}}}tgtEl');E.SubElement(target,f'{{{P}}}spTgt',spid=spid)
  pos=next((i for i,el in enumerate(slide) if E.QName(el).localname=='extLst'),len(slide));slide.insert(pos,timing)
  patch[spath]=xml(slide);patch[rpath]=xml(rels)
  audit.append(dict(slide=num,media=key,start_delay_ms=0,loop=loop,shape_id=spid,embedded=True))
 types=E.fromstring(z.read('[Content_Types].xml'))
 if not any(x.get('Extension')=='mp4' for x in types):E.SubElement(types,f'{{{CT}}}Default',Extension='mp4',ContentType='video/mp4')
 if not any(x.get('Extension')=='png' for x in types):E.SubElement(types,f'{{{CT}}}Default',Extension='png',ContentType='image/png')
 patch['[Content_Types].xml']=xml(types)
 # Remove now-unused animated GIF media from this new file.
 with ZipFile(b/'autoplay-candidate.pptx','w',ZIP_DEFLATED) as dest:
  for item in z.infolist():
   if item.filename in ['ppt/media/motion-1.gif','ppt/media/motion-2.gif']:continue
   dest.writestr(item,patch.get(item.filename,z.read(item.filename)))
  for name,data in added.items():dest.writestr(name,data)

with ZipFile(src) as a,ZipFile(b/'autoplay-candidate.pptx') as z:
 for n in list(range(3,22)):
  assert a.read(f'ppt/slides/slide{n}.xml')==z.read(f'ppt/slides/slide{n}.xml')
 for row in audit:
  s=E.fromstring(z.read(f"ppt/slides/slide{row['slide']}.xml"))
  cond=s.xpath('//p:video/p:cMediaNode/p:cTn/p:stCondLst/p:cond',namespaces=NS)
  assert len(cond)==1 and cond[0].get('delay')=='0' and cond[0].get('evt') is None
  assert s.xpath('//p:video/p:cMediaNode/p:tgtEl/p:spTgt/@spid',namespaces=NS)==[row['shape_id']]
  assert z.read('ppt/media/ticketguard-'+row['media']+'.mp4')==assets[row['media']]['video'].read_bytes()
(b/'autoplay-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf8')
print('Autoplay embedded on slides 1, 2, 22; slides 3-21 unchanged.')
