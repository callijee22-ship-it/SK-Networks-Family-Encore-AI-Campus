from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from copy import deepcopy
from lxml import etree as E
import json,posixpath
r=Path('C:/workspace/Ticket_Guard/output/presentation');P='http://schemas.openxmlformats.org/presentationml/2006/main';A='http://schemas.openxmlformats.org/drawingml/2006/main';R='http://schemas.openxmlformats.org/officeDocument/2006/relationships';REL='http://schemas.openxmlformats.org/package/2006/relationships';CT='http://schemas.openxmlformats.org/package/2006/content-types';ns={'p':P,'a':A};patch={}
meta=json.loads((r/'build/screen-evidence-meta.json').read_text(encoding='utf8'))
def xml(x):return E.tostring(x,xml_declaration=True,encoding='UTF-8',standalone=True)
with ZipFile(r/'TicketGuard_발표자료_Drive반영_디자인개선본.pptx') as src,ZipFile(r/'build/screen-evidence-slides.pptx') as gen:
    for key,m in meta.items():
        n=int(key);idx=m['generatedIndex'];sx=E.fromstring(src.read(f'ppt/slides/slide{n if n<=20 else 18}.xml'));st=sx.find('p:cSld/p:spTree',ns)
        for e in list(st)[2:]:st.remove(e)
        gx=E.fromstring(gen.read(f'ppt/slides/slide{idx}.xml'))
        for e in list(gx.find('p:cSld/p:spTree',ns))[2:]:st.append(deepcopy(e))
        rel=E.fromstring(src.read(f'ppt/slides/_rels/slide{n if n<=20 else 18}.xml.rels'))
        for e in list(rel):
            if e.get('Type').endswith(('/image','/chart')):rel.remove(e)
            elif e.get('Type').endswith('/notesSlide'):e.set('Target',f'../notesSlides/notesSlide{n}.xml')
        gr=E.fromstring(gen.read(f'ppt/slides/_rels/slide{idx}.xml.rels'))
        for e in gr:
            if not e.get('Type').endswith('/image'):continue
            part=posixpath.normpath(posixpath.join('ppt/slides',e.get('Target'))).lstrip('/');dest=f'ppt/media/source-evidence-{n}-{posixpath.basename(part)}';patch[dest]=gen.read(part)
            E.SubElement(rel,f'{{{REL}}}Relationship',Id=e.get('Id'),Type=e.get('Type'),Target='../media/'+posixpath.basename(dest))
        sx.set('showMasterSp','0');patch[f'ppt/slides/slide{n}.xml']=xml(sx);patch[f'ppt/slides/_rels/slide{n}.xml.rels']=xml(rel)
        nx=E.fromstring(src.read(f'ppt/notesSlides/notesSlide{n if n<=20 else 18}.xml'))
        for sp in nx.findall('.//p:sp',ns):
            ph=sp.find('p:nvSpPr/p:nvPr/p:ph',ns)
            if ph is None or ph.get('type')!='body':continue
            body=sp.find('p:txBody',ns)
            for e in body.findall('a:p',ns):body.remove(e)
            for line in (m['title']+'\n\n'+m['note']+'\n\n근거: '+m['source']+'\n원본 PDF 화면 이미지 추출. 별도 재실행·실시간 서버 상태 확인 아님.\n본문 시간 배분은 기존 13분45초 유지, 부록 21~22는 질의응답용.').split('\n'):
                para=E.SubElement(body,f'{{{A}}}p');run=E.SubElement(para,f'{{{A}}}r');rp=E.SubElement(run,f'{{{A}}}rPr',lang='ko-KR',sz='1200');E.SubElement(rp,f'{{{A}}}latin',typeface='Malgun Gothic');E.SubElement(rp,f'{{{A}}}ea',typeface='Malgun Gothic');E.SubElement(run,f'{{{A}}}t').text=line
        patch[f'ppt/notesSlides/notesSlide{n}.xml']=xml(nx)
        if n>20:
            nr=E.fromstring(src.read('ppt/notesSlides/_rels/notesSlide18.xml.rels'))
            for e in nr:
                if e.get('Type').endswith('/slide'):e.set('Target',f'../slides/slide{n}.xml')
            patch[f'ppt/notesSlides/_rels/notesSlide{n}.xml.rels']=xml(nr)
    pr=E.fromstring(src.read('ppt/presentation.xml'));sl=pr.find('p:sldIdLst',ns);rel=E.fromstring(src.read('ppt/_rels/presentation.xml.rels'));ct=E.fromstring(src.read('[Content_Types].xml'));last=max(int(e.get('id')) for e in sl)
    for i,n in enumerate([21,22],1):
        id=f'rIdSourceEvidence{n}';E.SubElement(sl,f'{{{P}}}sldId',id=str(last+i),attrib={f'{{{R}}}id':id});E.SubElement(rel,f'{{{REL}}}Relationship',Id=id,Type=R+'/slide',Target=f'slides/slide{n}.xml')
        for part,kind in [(f'ppt/slides/slide{n}.xml','presentationml.slide'),(f'ppt/notesSlides/notesSlide{n}.xml','presentationml.notesSlide')]:E.SubElement(ct,f'{{{CT}}}Override',PartName='/'+part,ContentType='application/vnd.openxmlformats-officedocument.'+kind+'+xml')
    patch['ppt/presentation.xml']=xml(pr);patch['ppt/_rels/presentation.xml.rels']=xml(rel);patch['[Content_Types].xml']=xml(ct)
    app=E.fromstring(src.read('docProps/app.xml'))
    for e in app.iter():
        if E.QName(e).localname=='Slides':e.text='22'
    patch['docProps/app.xml']=xml(app)
    with ZipFile(r/'build/screen-evidence-candidate.pptx','w',ZIP_DEFLATED) as out:
        for e in src.infolist():out.writestr(deepcopy(e),patch.get(e.filename,src.read(e.filename)))
        for name,data in patch.items():
            if name not in src.namelist():out.writestr(name,data)
print('Merged source images into slides 6 and 10, added source appendices 21 and 22.')
