from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from copy import deepcopy
from lxml import etree as E
import json,hashlib
root=Path('C:/workspace/Ticket_Guard/output/presentation')
P='http://schemas.openxmlformats.org/presentationml/2006/main';A='http://schemas.openxmlformats.org/drawingml/2006/main'
ns={'p':P,'a':A};patch={}
meta=json.loads((root/'build/concrete-diagrams-meta.json').read_text(encoding='utf8'))
notes=json.loads((root/'build/attached-updated-notes.json').read_text(encoding='utf8'))
def xml(x):return E.tostring(x,xml_declaration=True,encoding='UTF-8',standalone=True)
with ZipFile(root/'TicketGuard_발표자료_수정본.pptx') as src, ZipFile(root/'build/concrete-diagrams.pptx') as diagrams:
    for generated,(number,m) in enumerate(meta.items(),1):
        n=int(number);name=f'ppt/slides/slide{n}.xml'
        x=E.fromstring(src.read(name));tree=x.find('p:cSld/p:spTree',ns)
        for shape in list(tree)[2:]:tree.remove(shape)
        gx=E.fromstring(diagrams.read(f'ppt/slides/slide{generated}.xml'))
        for shape in list(gx.find('p:cSld/p:spTree',ns))[2:]:tree.append(deepcopy(shape))
        for child in list(x):
            if E.QName(child).localname in ('timing','transition'):x.remove(child)
        patch[name]=xml(x)
        notes[n-1].update(m)
        notes[n-1]['point']='그림 속 구체적인 예를 먼저 짚고, 기록이 어떻게 달라지는지 순서대로 설명.'
    # Speaking cues use one concrete example and familiar verbs, while technical detail stays in notes.
    elapsed=0
    for n,m in enumerate(notes,1):
        m['start']=elapsed;elapsed+=m['seconds']
        if str(n) in meta:m['point']='그림 속 구체적인 예를 먼저 짚고, 기록이 어떻게 달라지는지 순서대로 설명.'
        txt=f"{n} / {m['title'] or m['section']}\n권장 시간: {m['seconds']}초\n\n{m['explain']}\n\n[근거]\n{m['source']}\n\n기준 main 5a945314d1f4b2babe226e085e65d9cb41633229. 2026-11-29 확인. 예시 번호·시각·화면값과 실측을 구분."
        np=f'ppt/notesSlides/notesSlide{n}.xml';nx=E.fromstring(src.read(np))
        for sp in nx.findall('.//p:sp',ns):
            ph=sp.find('p:nvSpPr/p:nvPr/p:ph',ns)
            if ph is not None and ph.get('type')=='body':
                body=sp.find('p:txBody',ns)
                for para in body.findall('a:p',ns):body.remove(para)
                for row in txt.split('\n'):
                    para=E.SubElement(body,f'{{{A}}}p');run=E.SubElement(para,f'{{{A}}}r')
                    rp=E.SubElement(run,f'{{{A}}}rPr',lang='ko-KR',sz='1200');E.SubElement(rp,f'{{{A}}}latin',typeface='Malgun Gothic');E.SubElement(rp,f'{{{A}}}ea',typeface='Malgun Gothic')
                    E.SubElement(run,f'{{{A}}}t').text=row
        patch[np]=xml(nx)
    outpath=root/'build/concrete-candidate.pptx'
    with ZipFile(outpath,'w',ZIP_DEFLATED) as out:
        for entry in src.infolist():out.writestr(deepcopy(entry),patch.get(entry.filename,src.read(entry.filename)))
    with ZipFile(outpath) as out:
        protected=[k for k in src.namelist() if k.startswith(('ppt/media/','ppt/slideMasters/','ppt/slideLayouts/','ppt/theme/','ppt/charts/','ppt/embeddings/'))]
        assert all(src.read(k)==out.read(k) for k in protected)
        assert all(src.read(f'ppt/slides/slide{i}.xml')==out.read(f'ppt/slides/slide{i}.xml') for i in [1,2,4,17,19])
assert elapsed==825
(root/'build/concrete-notes.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'candidate':str(outpath),'redesigned_slides':list(meta),'preserved_media_masters_charts':len(protected),'seconds':elapsed}))

