from pathlib import Path
from lxml import etree as E
from PIL import Image
import zipfile,hashlib,json,io

root=Path('C:/workspace/Ticket_Guard/output/presentation')
inputs={1:Path('C:/workspace/Ticket_Guard/output/presentation/assets/intro-animation/TicketGuard_layered_logo_loop.gif'),2:Path('C:/workspace/Ticket_Guard/output/presentation/assets/intro-animation/TicketGuard_intro_smooth_once.gif')}
P='http://schemas.openxmlformats.org/presentationml/2006/main'
A='http://schemas.openxmlformats.org/drawingml/2006/main'
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
REL='http://schemas.openxmlformats.org/package/2006/relationships'
CT='http://schemas.openxmlformats.org/package/2006/content-types'
patch={};media={};manifest=[]
def xml(e):return E.tostring(e,xml_declaration=True,encoding='UTF-8',standalone=True)
with zipfile.ZipFile(root/'build/static-candidate.pptx') as old:
    types=E.fromstring(old.read('[Content_Types].xml'))
    if not any(e.get('Extension')=='gif' for e in types):E.SubElement(types,f'{{{CT}}}Default',Extension='gif',ContentType='image/gif')
    patch['[Content_Types].xml']=xml(types)
    for i in range(1,19):
        path=f'ppt/slides/slide{i}.xml'
        slide=E.fromstring(old.read(path))
        for e in slide.findall(f'{{{P}}}transition'):slide.remove(e)
        tr=E.Element(f'{{{P}}}transition',spd='med',advClick='1')
        E.SubElement(tr,f'{{{P}}}fade')
        pos=next((j for j,e in enumerate(slide) if E.QName(e).localname in ['timing','extLst']),len(slide))
        slide.insert(pos,tr)
        if i in inputs:
            pic=slide.find(f'.//{{{P}}}pic')
            assert pic is not None
            blip=pic.find(f'.//{{{A}}}blip')
            rid=blip.get(f'{{{R}}}embed')
            rp=f'ppt/slides/_rels/slide{i}.xml.rels'
            rels=E.fromstring(old.read(rp))
            relation=next(e for e in rels if e.get('Id')==rid)
            fname=f'motion-{i}.gif';relation.set('Target','../media/'+fname)
            patch[rp]=xml(rels);media['ppt/media/'+fname]=inputs[i].read_bytes()
            pic.find(f'{{{P}}}nvPicPr/{{{P}}}cNvPr').set('descr','사용자 첨부 원본 GIF · 로고 오프닝' if i==1 else '사용자 첨부 원본 GIF · 기획 배경 인트로')
            with Image.open(inputs[i]) as im:
                assert im.n_frames>3
                manifest.append(dict(slide=i,input=str(inputs[i]),sha256=hashlib.sha256(inputs[i].read_bytes()).hexdigest(),frames=im.n_frames,loop=im.info.get('loop','once')))
        patch[path]=xml(slide)
    with zipfile.ZipFile(root/'build/motion-candidate.pptx','w',zipfile.ZIP_DEFLATED) as new:
        for entry in old.infolist():new.writestr(entry,patch.get(entry.filename,old.read(entry.filename)))
        for name,data in media.items():new.writestr(name,data)
(root/'build/motion-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(manifest,ensure_ascii=False))
