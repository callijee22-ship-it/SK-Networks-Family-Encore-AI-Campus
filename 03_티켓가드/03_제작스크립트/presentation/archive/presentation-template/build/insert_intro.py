from pathlib import Path
from lxml import etree as E
from PIL import Image
import zipfile, hashlib, json, sys

root=Path('C:/workspace/Ticket_Guard/output/presentation-template')
source=root/'deliverables/TicketGuard_template.pptx'
gif=Path(sys.argv[1]) if len(sys.argv)>1 else root/'deliverables/intro-animation/TicketGuard_intro_smooth_once.gif'
dest=Path(sys.argv[2]) if len(sys.argv)>2 else root/'build/animated-candidate.pptx'
P='http://schemas.openxmlformats.org/presentationml/2006/main'
A='http://schemas.openxmlformats.org/drawingml/2006/main'
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
REL='http://schemas.openxmlformats.org/package/2006/relationships'
CT='http://schemas.openxmlformats.org/package/2006/content-types'
with zipfile.ZipFile(source) as z:
    slide=E.fromstring(z.read('ppt/slides/slide1.xml'))
    tree=slide.find(f'.//{{{P}}}spTree')
    for child in list(tree):
        if E.QName(child).localname not in ['nvGrpSpPr','grpSpPr']:
            tree.remove(child)
    pic=E.SubElement(tree,f'{{{P}}}pic')
    nv=E.SubElement(pic,f'{{{P}}}nvPicPr')
    E.SubElement(nv,f'{{{P}}}cNvPr',id='100',name='TicketGuard animated introduction',descr='기사 → 정부 보도자료 → TicketGuard 로고. 부드러운 전환, 한 번 재생 후 로고 유지.')
    cp=E.SubElement(nv,f'{{{P}}}cNvPicPr')
    E.SubElement(cp,f'{{{A}}}picLocks',noChangeAspect='1')
    E.SubElement(nv,f'{{{P}}}nvPr')
    fill=E.SubElement(pic,f'{{{P}}}blipFill')
    E.SubElement(fill,f'{{{A}}}blip',attrib={f'{{{R}}}embed':'rIdIntroGif'})
    st=E.SubElement(fill,f'{{{A}}}stretch')
    E.SubElement(st,f'{{{A}}}fillRect')
    sp=E.SubElement(pic,f'{{{P}}}spPr')
    xf=E.SubElement(sp,f'{{{A}}}xfrm')
    E.SubElement(xf,f'{{{A}}}off',x='0',y='0')
    E.SubElement(xf,f'{{{A}}}ext',cx='12192000',cy='6858000')
    geom=E.SubElement(sp,f'{{{A}}}prstGeom',prst='rect')
    E.SubElement(geom,f'{{{A}}}avLst')
    relpath='ppt/slides/_rels/slide1.xml.rels'
    rels=E.fromstring(z.read(relpath))
    E.SubElement(rels,f'{{{REL}}}Relationship',Id='rIdIntroGif',Type=R+'/image',Target='../media/ticketguard-intro.gif')
    types=E.fromstring(z.read('[Content_Types].xml'))
    if not any(x.get('Extension','').lower()=='gif' for x in types):
        E.SubElement(types,f'{{{CT}}}Default',Extension='gif',ContentType='image/gif')
    notespath='ppt/notesSlides/notesSlide1.xml'
    notes=E.fromstring(z.read(notespath))
    texts=notes.findall(f'.//{{{A}}}t')
    if texts:
        texts[0].text='도입 GIF: 연합뉴스 기사 → 정부 합동 보도자료 → TicketGuard 로고. 약 8초, 한 번 재생 후 마지막 로고 유지. PowerPoint 슬라이드 쇼에서 재생 확인. 출처: https://www.yna.co.kr/view/AKR20260311076400060 / https://www.mcst.go.kr/site/s_notice/press/pressView.jsp?pMenuCD=0302000000&pSeq=22423'
        for t in texts[1:]:t.text=''
    changes={
        'ppt/slides/slide1.xml':E.tostring(slide,xml_declaration=True,encoding='UTF-8',standalone=True),
        relpath:E.tostring(rels,xml_declaration=True,encoding='UTF-8',standalone=True),
        '[Content_Types].xml':E.tostring(types,xml_declaration=True,encoding='UTF-8',standalone=True),
        notespath:E.tostring(notes,xml_declaration=True,encoding='UTF-8',standalone=True),
    }
    with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as out:
        for entry in z.infolist():out.writestr(entry,changes.get(entry.filename,z.read(entry.filename)))
        out.writestr('ppt/media/ticketguard-intro.gif',gif.read_bytes())
with zipfile.ZipFile(dest) as z,zipfile.ZipFile(source) as old:
    assert z.read('ppt/media/ticketguard-intro.gif')==gif.read_bytes()
    unchanged=[n for n in old.namelist() if n not in changes]
    assert all(z.read(n)==old.read(n) for n in unchanged)
    with z.open('ppt/media/ticketguard-intro.gif') as f:
        im=Image.open(f); assert im.n_frames>3
        count=im.n_frames
print(json.dumps({'candidate':str(dest),'animated_frames':count,'unchanged_package_parts':len(unchanged),'changed_parts':list(changes)},ensure_ascii=False))
