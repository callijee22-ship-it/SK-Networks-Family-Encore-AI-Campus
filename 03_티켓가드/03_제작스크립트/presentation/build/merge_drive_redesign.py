from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from copy import deepcopy
from lxml import etree as E
import json
root=Path('C:/workspace/Ticket_Guard/output/presentation')
P='http://schemas.openxmlformats.org/presentationml/2006/main';A='http://schemas.openxmlformats.org/drawingml/2006/main';R='http://schemas.openxmlformats.org/officeDocument/2006/relationships';REL='http://schemas.openxmlformats.org/package/2006/relationships';CT='http://schemas.openxmlformats.org/package/2006/content-types'
ns={'p':P,'a':A,'r':R};patch={};meta=json.loads((root/'build/drive-redesign-meta.json').read_text(encoding='utf8'));notes=json.loads((root/'build/concrete-notes.json').read_text(encoding='utf8'))
def xml(x):return E.tostring(x,xml_declaration=True,encoding='UTF-8',standalone=True)
def shape_y(sh):
    tr=sh.find('p:spPr/a:xfrm/a:off',ns)
    if tr is None:tr=sh.find('p:xfrm/a:off',ns)
    return int(tr.get('y'))/9525 if tr is not None else -1
def plain_note(x,value):
    for sp in x.findall('.//p:sp',ns):
        ph=sp.find('p:nvSpPr/p:nvPr/p:ph',ns)
        if ph is None or ph.get('type')!='body':continue
        body=sp.find('p:txBody',ns)
        for para in body.findall('a:p',ns):body.remove(para)
        for line in value.split('\n'):
            para=E.SubElement(body,f'{{{A}}}p');run=E.SubElement(para,f'{{{A}}}r');rp=E.SubElement(run,f'{{{A}}}rPr',lang='ko-KR',sz='1200');E.SubElement(rp,f'{{{A}}}latin',typeface='Malgun Gothic');E.SubElement(rp,f'{{{A}}}ea',typeface='Malgun Gothic');E.SubElement(run,f'{{{A}}}t').text=line
with ZipFile(root/'TicketGuard_발표자료_쉬운설명본.pptx') as src,ZipFile(root/'build/drive-redesign-diagrams.pptx') as gen:
    for number,m in meta.items():
        n=int(number);name=f'ppt/slides/slide{n}.xml'
        x=E.fromstring(src.read(name if n<20 else 'ppt/slides/slide18.xml'))
        original=list(x.find('p:cSld/p:spTree',ns))[2:]
        tree=x.find('p:cSld/p:spTree',ns)
        for child in list(tree)[2:]:tree.remove(child)
        gx=E.fromstring(gen.read(f"ppt/slides/slide{m['generatedIndex']}.xml"))
        for child in list(gx.find('p:cSld/p:spTree',ns))[2:]:tree.append(deepcopy(child))
        if n==17:
            # Retain the historical native chart, its data and the two factual readouts.
            for child in original:
                if 225<=shape_y(child)<620:
                    new=deepcopy(child)
                    cp=new.find('.//p:cNvPr',ns)
                    if cp is not None:cp.set('id',str(500+len(tree)))
                    tree.append(new)
        for child in list(x):
            if E.QName(child).localname in ('timing','transition'):x.remove(child)
        x.set('showMasterSp','0')
        if n==20:
            rels=E.fromstring(src.read('ppt/slides/_rels/slide18.xml.rels'))
            for rel in list(rels):
                if rel.get('Type').endswith('/notesSlide'):rel.set('Target','../notesSlides/notesSlide20.xml')
                elif rel.get('Type').endswith(('/chart','/image')):rels.remove(rel)
            chart=x.find('.//{http://schemas.openxmlformats.org/drawingml/2006/chart}chart')
            chart.set(f'{{{R}}}id','rIdDriveEvidence')
            E.SubElement(rels,f'{{{REL}}}Relationship',Id='rIdDriveEvidence',Type=R+'/chart',Target='../charts/drive-evidence.xml')
            patch['ppt/slides/_rels/slide20.xml.rels']=xml(rels)
            gr=E.fromstring(gen.read(f"ppt/slides/_rels/slide{m['generatedIndex']}.xml.rels"))
            target=next(a.get('Target') for a in gr if a.get('Type').endswith('/chart'))
            import posixpath
            part=posixpath.normpath(posixpath.join('ppt/slides',target)).lstrip('/')
            patch['ppt/charts/drive-evidence.xml']=gen.read(part)
        patch[name]=xml(x)
        if n<20:notes[n-1].update(m)
        else:notes.append({'slide':20,'seconds':0,'section':'부록 · 최신 CSV 근거',**m})
    elapsed=0
    for n,m in enumerate(notes,1):
        m['start']=elapsed;elapsed+=m['seconds']
        note=f"{n} / {m.get('title') or m['section']}\n권장 시간 {m['seconds']}초 · 누적 {m['start']//60}분 {m['start']%60}초\n\n[설명]\n{m['explain']}\n\n[근거와 범위]\n{m['source']}\n자료 폴더: https://drive.google.com/drive/folders/15PfaztYcQNX4KocI-ywiSMTcSEYdIkwA\n구현 기준 main 5a945314d1f4b2babe226e085e65d9cb41633229 · 검토 2026-11-29. 문서의 과거 설계와 최신 구현은 구분. AWS 실시간 접속·서비스 재시험은 수행하지 않음.\n디자인 참고: https://design-diversity.vercel.app/pack/ppt-dark-tech/ 및 ppt-data-infographic-heavy. 색·그리드·연결선 표현을 발표용 큰 글자로 재구성.\n발표 본문 설명 13분45초 + 전환 여유 1분 계획. 부록은 질의응답용이며 실제 리허설 별도."
        np=f'ppt/notesSlides/notesSlide{n}.xml';nx=E.fromstring(src.read(np if n<20 else 'ppt/notesSlides/notesSlide19.xml'));plain_note(nx,note);patch[np]=xml(nx)
    nr=E.fromstring(src.read('ppt/notesSlides/_rels/notesSlide19.xml.rels'))
    for r in nr:
        if r.get('Type').endswith('/slide'):r.set('Target','../slides/slide20.xml')
    patch['ppt/notesSlides/_rels/notesSlide20.xml.rels']=xml(nr)
    pr=E.fromstring(src.read('ppt/presentation.xml'));sl=pr.find('p:sldIdLst',ns)
    E.SubElement(sl,f'{{{P}}}sldId',id=str(max(int(e.get('id')) for e in sl)+1),attrib={f'{{{R}}}id':'rIdDriveAppendix'})
    patch['ppt/presentation.xml']=xml(pr)
    rels=E.fromstring(src.read('ppt/_rels/presentation.xml.rels'));E.SubElement(rels,f'{{{REL}}}Relationship',Id='rIdDriveAppendix',Type=R+'/slide',Target='slides/slide20.xml');patch['ppt/_rels/presentation.xml.rels']=xml(rels)
    ct=E.fromstring(src.read('[Content_Types].xml'))
    for part,kind in [('ppt/slides/slide20.xml','presentationml.slide'),('ppt/notesSlides/notesSlide20.xml','presentationml.notesSlide')]:E.SubElement(ct,f'{{{CT}}}Override',PartName='/'+part,ContentType='application/vnd.openxmlformats-officedocument.'+kind+'+xml')
    E.SubElement(ct,f'{{{CT}}}Override',PartName='/ppt/charts/drive-evidence.xml',ContentType='application/vnd.openxmlformats-officedocument.drawingml.chart+xml');patch['[Content_Types].xml']=xml(ct)
    app=E.fromstring(src.read('docProps/app.xml'))
    for e in app.iter():
        if E.QName(e).localname=='Slides':e.text='20'
    patch['docProps/app.xml']=xml(app)
    # Make the earlier chart's numeric labels readable, retaining its exact data and workbook.
    chart=E.fromstring(src.read('ppt/charts/chart2.xml'));C='http://schemas.openxmlformats.org/drawingml/2006/chart'
    for labels in chart.findall(f'.//{{{C}}}dLbls'):
        fmt=labels.find(f'{{{C}}}numFmt')
        if fmt is None:
            fmt=E.Element(f'{{{C}}}numFmt');labels.insert(0,fmt)
        fmt.set('formatCode','0;-0;;');fmt.set('sourceLinked','0')
        tx=E.Element(f'{{{C}}}txPr');E.SubElement(tx,f'{{{A}}}bodyPr');E.SubElement(tx,f'{{{A}}}lstStyle');para=E.SubElement(tx,f'{{{A}}}p');pp=E.SubElement(para,f'{{{A}}}pPr');rp=E.SubElement(pp,f'{{{A}}}defRPr',sz='1800',b='1');fill=E.SubElement(rp,f'{{{A}}}solidFill');E.SubElement(fill,f'{{{A}}}srgbClr',val='201D33');E.SubElement(rp,f'{{{A}}}latin',typeface='Malgun Gothic');E.SubElement(rp,f'{{{A}}}ea',typeface='Malgun Gothic')
        old=labels.find(f'{{{C}}}txPr')
        if old is not None:labels.remove(old)
        ext=labels.find(f'{{{C}}}extLst');labels.insert(list(labels).index(ext) if ext is not None else len(labels),tx)
    patch['ppt/charts/chart2.xml']=xml(chart)
    with ZipFile(root/'build/drive-redesign-candidate.pptx','w',ZIP_DEFLATED) as out:
        for e in src.infolist():out.writestr(deepcopy(e),patch.get(e.filename,src.read(e.filename)))
        for name,data in patch.items():
            if name not in src.namelist():out.writestr(name,data)
assert elapsed==825
(root/'build/drive-redesign-notes.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2),encoding='utf8')
print('Merged 20 slides: 19 main + 1 evidence appendix; 825 seconds main planned.')
