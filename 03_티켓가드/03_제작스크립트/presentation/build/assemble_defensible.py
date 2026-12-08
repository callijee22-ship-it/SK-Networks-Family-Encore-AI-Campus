from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from copy import deepcopy
from lxml import etree as E
import json,posixpath
r=Path('C:/workspace/Ticket_Guard/output/presentation');repo=Path('C:/workspace/Ticket_Guard')
P='http://schemas.openxmlformats.org/presentationml/2006/main';A='http://schemas.openxmlformats.org/drawingml/2006/main';R='http://schemas.openxmlformats.org/officeDocument/2006/relationships';REL='http://schemas.openxmlformats.org/package/2006/relationships';CT='http://schemas.openxmlformats.org/package/2006/content-types';ns={'p':P,'a':A};patch={}
commit='5a945314d1f4b2babe226e085e65d9cb41633229'; gh='https://github.com/seoloo/Ticket_Guard/blob/'+commit+'/'
def code(path,needle):
    lines=(repo/path).read_text(encoding='utf8').splitlines();line=next((i+1 for i,s in enumerate(lines) if needle in s),1)
    return {'path':str(repo/path),'line':line,'url':gh+path+'#L'+str(line)}
S={
'S01':{'title':'真实背景：新闻与官方资料','type':'公开报道，不是项目效果评估','refs':[{'url':'https://www.yna.co.kr/view/AKR20260311076400060','date':'2026-03-11'},{'url':'https://www.mcst.go.kr/site/s_notice/press/pressView.jsp?pSeq=22423','date':'2026-05-12'}]},
'S02':{'title':'기획과 팀 역할','type':'프로젝트 목적·구현 범위','refs':[{'path':str(r/'sources/Drive_티켓가드_기획서.pdf'),'pages':'1~5'},code('README.md','팀원')]},
'S03':{'title':'AWS 스테이징 구성','type':'문서에 기재된 배포 구조·실시간 AWS 조회 아님','refs':[{'path':str(r/'sources/Drive_TicketGuard_QA인프라해설서.pdf'),'pages':'13~14'}]},
'S04':{'title':'D7 실제 수집 자료','type':'2026-11-05 HAR 관측·DB 저장 성공 증거와 구분','refs':[{'path':str(r/'sources/Drive_실제 수집 데이터 목록.pdf'),'pages':'1~5'}]},
'S05':{'title':'Kafka 병렬 소비와 원본 보관','type':'현재 코드·별도 원본 소비 그룹','refs':[code('raw_consumer/README.md','명시적 라우팅'),code('raw_consumer/main.py','def flush'),code('raw_consumer/main.py',"'group.id'")]},
'S06':{'title':'최신 Spark 처리 경로·상태','type':'원격 main 기준 코드·대규모 성능 검증 아님','refs':[code('pipeline/user_flow/runtime.py','def classify'),code('pipeline/docs/user_flow.md','실시간 경로는'),code('pipeline/docs/network_status.md','초별 집계 계약'),code('pipeline/configuration/ingest.py','SPARK_TRIGGER_SECONDS')]},
'S07':{'title':'저장·공개·관리자 조회','type':'구현 계약·UI, 운영 숫자 반영 완료와 구분','refs':[code('pipeline/user_flow/store.py','def publish'),code('pipeline/docs/contract.md','읽기 경계'),code('README.md','/admin/metrics'),{'path':str(r/'sources/TicketGuard_발표자료_사용자초안.pptx'),'pages':'10'}]},
'S08':{'title':'QA·매크로 봇·정답 경계','type':'QA 구현·설명서 화면·시험 조건','refs':[{'path':str(r/'sources/Drive_TicketGuard_QA인프라해설서.pdf'),'pages':'3~6'},{'path':str(r/'sources/Drive_TicketGuard_QA 및 매크로 봇.pdf'),'pages':'34~38'}]},
'S09':{'title':'실제 환경 FAIL·미측정 캡처','type':'과거 Live Run, 최신 성능 아님','run':'run-20261124-003145-f7ac','refs':[{'path':str(r/'sources/Drive_TicketGuard_QA 및 매크로 봇.pdf'),'pages':'36','figures':'8-6 / 8-7'}]},
'S10':{'title':'원본 부분 저장·재수신 검증','type':'2026-11-06 실제 3파티션·14건 표본, 모든 장애 보장 아님','refs':[code('raw_consumer/VALIDATION.md','표본 14건'),code('raw_consumer/VALIDATION.md','재가입 후'),code('raw_consumer/main.py','offsets = next_offsets'),code('pipeline/docs/user_flow.md','PIPELINE_STATE_MONGO_URI')]},
'S11':{'title':'지연·미래·형식 오류 정책','type':'flow 현재 코드, 일부 문서의 과거 설명보다 우선','refs':[code('pipeline/user_flow/runtime.py','FUTURE_SECONDS ='),code('pipeline/user_flow/runtime.py','def classify'),code('pipeline/user_flow/runtime.py',"'failOnDataLoss'"),code('pipeline/docs/user_flow.md','건너뛰는 이벤트')]},
'S12':{'title':'튜닝 설정·과거 관측 기록','type':'설정 비교와 다른 조건의 과거 실측·개선률 불가','refs':[code('pipeline/README.md','AWS staging 실행 기본값'),code('pipeline/configuration/ingest.py','SPARK_MONGO_BULK_SIZE'),code('pipeline/docs/validation.md','입력: 같은 계정을'),code('pipeline/docs/validation.md','2.649초'),{'path':str(r/'sources/Drive_kakfa-spark 파이프라인.pdf'),'pages':'6','date':'2026-11-24'}]},
'S13':{'title':'즉시 정책·관찰·비동기 분석','type':'규칙 구현·설정, Spark 판정의 예매 중단 연결은 미구현','refs':[code('pipeline/docs/anomaly.md','실제 예매 중단 연결 검토'),code('pipeline/docs/anomaly.md','설정'),code('pipeline/anomaly/rules.py','LABELS ='),{'path':str(r/'sources/Drive_이상현상 정의와 탐지로직.pdf'),'pages':'4·7·10~17'}]},
'S14':{'title':'자원 한계와 현실적인 후속','type':'문서에 보고된 문제·후속 계획','refs':[{'path':str(r/'sources/Drive_TicketGuard_QA인프라해설서.pdf'),'pages':'18~20'},code('pipeline/docs/user_flow.md','상태 저장과 제한'),code('pipeline/README.md','4 GiB')]},
'S15':{'title':'이전 50명 가상 사용자 시험','type':'과거 예매·전달 검증·탐지 성과 아님','refs':[{'path':str(r/'sources/Drive_TicketGuard_QA구현.pdf'),'pages':'10~11'}]},
'S16':{'title':'11월27일 추출 CSV','type':'추출 연계 기록·사람 수·탐지율 아님','refs':[{'path':str(r/'sources/Drive_extraction-status.json')},{'path':str(r/'sources/Drive_booking-flow.csv')},{'path':str(r/'sources/Drive_users.csv')},{'path':str(r/'sources/Drive_unattributed.csv')}]}
}
# Use Korean source labels in the delivered evidence index.
S['S01'].update(title='기획 배경 보도·공식 자료',type='공개 보도·프로젝트 효과 검증 아님')
S['S17']={'title':'수집과 민감값 처리','type':'코드 기준 수집·제외/마스킹·실제 운영 보존 정책 검토는 별도','refs':[code('web/telemetry.py','SECRET ='<REDACTED>'web/telemetry.py','def sanitize_capture'),{'path':str(r/'sources/Drive_수집데이터 세부명세서.pdf'),'pages':'11~14·23~24'}]}
S['S18']={'title':'QA 완료·차단·탈락과 채점 범위','type':'현재 코드 계약·전체 참가자 완료율과 suite PASS 구분','refs':[code('qa/src/ticket_guard_qa/domain/models.py','def is_excluded'),code('qa/src/ticket_guard_qa/test_suites/booking_flow.py','booking_flow_dropped_count')]}
meta=json.loads((r/'build/defensible-meta.json').read_text(encoding='utf8'))
for n,m in {1:{'title':'TicketGuard 소개','section':'intro','seconds':10,'explain':'예매 행동을 기록하고 근거를 확인하며 별도 시험으로 검증하는 TicketGuard를 소개합니다. 오늘은 배경, 실제 구조와 처리 과정, 확인한 결과와 다음 단계 순서로 설명합니다.','sources':['S02'],'scope':'사용자 로고 모션 원본','point':'로고가 나타나면 프로젝트를 한 문장으로 소개.'},2:{'title':'기획 배경','section':'intro','seconds':30,'explain':'매크로로 공연 티켓을 확보해 고가에 판매한 사건이 보도됐고 문체부와 예매처, 경찰의 공동 대응 자료도 있습니다. 저희는 이런 문제를 예매 행동의 기록으로 살펴보고자 했습니다. 이 보도는 문제의 필요성을 보여주는 근거이며 프로젝트의 예방 효과를 입증하지는 않습니다.','sources':['S01','S02'],'scope':'원본 뉴스 인트로 모션·확인한 기사 URL','point':'사건 → 대응 필요성 → 프로젝트 목적.'},4:{'title':'팀원 소개','section':'intro','seconds':30,'explain':'류지예 팀장은 예매와 관리자 화면, 웹 기능과 문서화를 맡았습니다. 홍석환 팀원은 MongoDB와 Kafka, Spark 연결 및 파이프라인과 이상탐지 지표를 맡았습니다. 설호현 팀원은 QA와 매크로봇, QA DB와 AWS·Terraform 실행 환경을 맡았습니다. 전체 기획과 흐름을 함께 정하고 구현을 연결했습니다.','sources':['S02','S08'],'scope':'기존 팀원 소개 내용 유지','point':'웹 → 데이터 → QA·실행 환경 순서로 담당을 연결.'},19:{'title':'발표 마무리','section':'closing','seconds':5,'explain':'이상으로 TicketGuard 발표를 마치겠습니다. 감사합니다. 이후 근거 부록으로 질문에 답변합니다.','sources':['S02'],'scope':'사용자 로고 모션 원본','point':'인사 뒤 질문을 받고 관련 부록으로 이동.'}}.items():meta[str(n)]=m
def xml(x):return E.tostring(x,xml_declaration=True,encoding='UTF-8',standalone=True)
def off_y(sh):
    tr=sh.find('p:spPr/a:xfrm/a:off',ns)
    if tr is None:tr=sh.find('p:xfrm/a:off',ns)
    return int(tr.get('y'))/9525 if tr is not None else -1
def note_text(m,n,start):
    src=[]
    for id in m['sources']:
        e=S[id];src.append(id+' '+e['title']+' ['+e['type']+']')
        for ref in e['refs']:src.append(json.dumps(ref,ensure_ascii=False))
    return f"{n}. {m['title']}\n권장 {m['seconds']}초 · 시작 {start//60}분 {start%60}초\n\n[말로 설명]\n{m['explain']}\n\n[화면 짚기]\n{m['point']}\n\n[확인 범위]\n{m['scope']}\n\n[근거]\n"+'\n'.join(src)+f"\n\nmain {commit} / 2026-11-29 원격 동일 확인. 코드·문서 확인이며 최신 서비스 재시험·AWS 실시간 점검 아님. 서론105초·과정610초·마무리85초 = 설명800초 + 전환60초 = 14분20초 계획. 부록 미포함. 실제 리허설 별도."
def set_note(x,value):
    for sp in x.findall('.//p:sp',ns):
        ph=sp.find('p:nvSpPr/p:nvPr/p:ph',ns)
        if ph is None or ph.get('type')!='body':continue
        body=sp.find('p:txBody',ns)
        for q in body.findall('a:p',ns):body.remove(q)
        for line in value.split('\n'):
            para=E.SubElement(body,f'{{{A}}}p');run=E.SubElement(para,f'{{{A}}}r');rp=E.SubElement(run,f'{{{A}}}rPr',lang='ko-KR',sz='1200');E.SubElement(rp,f'{{{A}}}latin',typeface='Malgun Gothic');E.SubElement(rp,f'{{{A}}}ea',typeface='Malgun Gothic');E.SubElement(run,f'{{{A}}}t').text=line
with ZipFile(r/'TicketGuard_발표자료_실제화면반영.pptx') as src,ZipFile(r/'build/defensible-authored.pptx') as gen,ZipFile(r/'sources/TicketGuard_발표자료_사용자초안.pptx') as original:
    for key in sorted(meta,key=int):
        n=int(key);m=meta[key]
        if 'generatedIndex' not in m:continue
        idx=m['generatedIndex'];sx=E.fromstring(src.read(f'ppt/slides/slide{n if n<=22 else 18}.xml'));tree=sx.find('p:cSld/p:spTree',ns)
        for child in list(tree)[2:]:tree.remove(child)
        gx=E.fromstring(gen.read(f'ppt/slides/slide{idx}.xml'))
        for child in list(gx.find('p:cSld/p:spTree',ns))[2:]:tree.append(deepcopy(child))
        rel=E.fromstring(src.read('ppt/slides/_rels/slide18.xml.rels'))
        for q in list(rel):
            if q.get('Type').endswith(('/image','/chart')):rel.remove(q)
            elif q.get('Type').endswith('/notesSlide'):q.set('Target',f'../notesSlides/notesSlide{n}.xml')
        gr=E.fromstring(gen.read(f'ppt/slides/_rels/slide{idx}.xml.rels'))
        for q in gr:
            kind=q.get('Type').rsplit('/',1)[-1]
            if kind not in ('image','chart'):continue
            part=posixpath.normpath(posixpath.join('ppt/slides',q.get('Target'))).lstrip('/')
            base=posixpath.basename(part);dest=f'ppt/{"media" if kind=="image" else "charts"}/defensible-{n}-{base}'
            patch[dest]=gen.read(part);E.SubElement(rel,f'{{{REL}}}Relationship',Id=q.get('Id'),Type=q.get('Type'),Target='../'+('media' if kind=='image' else 'charts')+'/'+posixpath.basename(dest))
        # Keep prior measured charts as native editable objects, without recomputing their data.
        if n in (24,26,27):
            if n==24:
                x=E.fromstring(original.read('ppt/slides/slide16.xml'));parts=[deepcopy(a) for a in x.findall('.//p:graphicFrame',ns)];target='../charts/chart1.xml'
            else:
                old=17 if n==26 else 20;x=E.fromstring(src.read(f'ppt/slides/slide{old}.xml'));parts=[deepcopy(a) for a in list(x.find('p:cSld/p:spTree',ns))[2:] if 225<=off_y(a)<620];target='../charts/chart2.xml' if n==26 else '../charts/drive-evidence.xml'
            for child in parts:
                cp=child.find('.//p:cNvPr',ns)
                if cp is not None:cp.set('id',str(1000+len(tree)))
                chart=child.find('.//{http://schemas.openxmlformats.org/drawingml/2006/chart}chart')
                if chart is not None:chart.set(f'{{{R}}}id',f'rIdPriorChart{n}')
                tree.append(child)
            E.SubElement(rel,f'{{{REL}}}Relationship',Id=f'rIdPriorChart{n}',Type=R+'/chart',Target=target)
        sx.set('showMasterSp','0')
        for child in list(sx):
            if E.QName(child).localname in ('timing','transition'):sx.remove(child)
        patch[f'ppt/slides/slide{n}.xml']=xml(sx);patch[f'ppt/slides/_rels/slide{n}.xml.rels']=xml(rel)
    elapsed=0
    for n in range(1,31):
        m=meta[str(n)];m['start']=elapsed;elapsed+=m['seconds'];np=f'ppt/notesSlides/notesSlide{n}.xml';nx=E.fromstring(src.read(np if n<=22 else 'ppt/notesSlides/notesSlide18.xml'));set_note(nx,note_text(m,n,m['start']));patch[np]=xml(nx)
        nr=E.fromstring(src.read('ppt/notesSlides/_rels/notesSlide18.xml.rels'))
        for q in nr:
            if q.get('Type').endswith('/slide'):q.set('Target',f'../slides/slide{n}.xml')
        patch[f'ppt/notesSlides/_rels/notesSlide{n}.xml.rels']=xml(nr)
    pr=E.fromstring(src.read('ppt/presentation.xml'));ids=pr.find('p:sldIdLst',ns)
    for q in list(ids):ids.remove(q)
    rel=E.fromstring(src.read('ppt/_rels/presentation.xml.rels'))
    for q in list(rel):
        if q.get('Type').endswith('/slide'):rel.remove(q)
    for n in range(1,31):
        id=f'rIdDefensibleSlide{n}';E.SubElement(ids,f'{{{P}}}sldId',id=str(255+n),attrib={f'{{{R}}}id':id});E.SubElement(rel,f'{{{REL}}}Relationship',Id=id,Type=R+'/slide',Target=f'slides/slide{n}.xml')
    patch['ppt/presentation.xml']=xml(pr);patch['ppt/_rels/presentation.xml.rels']=xml(rel)
    ct=E.fromstring(src.read('[Content_Types].xml'));existing={q.get('PartName') for q in ct}
    for n in range(1,31):
        for part,kind in [(f'ppt/slides/slide{n}.xml','presentationml.slide'),(f'ppt/notesSlides/notesSlide{n}.xml','presentationml.notesSlide')]:
            if '/'+part not in existing:E.SubElement(ct,f'{{{CT}}}Override',PartName='/'+part,ContentType='application/vnd.openxmlformats-officedocument.'+kind+'+xml')
    for name in patch:
        if name.startswith('ppt/charts/') and '/'+name not in existing:E.SubElement(ct,f'{{{CT}}}Override',PartName='/'+name,ContentType='application/vnd.openxmlformats-officedocument.drawingml.chart+xml')
    patch['[Content_Types].xml']=xml(ct)
    app=E.fromstring(src.read('docProps/app.xml'))
    for e in app.iter():
        if E.QName(e).localname=='Slides':e.text='30'
    patch['docProps/app.xml']=xml(app)
    outpath=r/'build/defensible-candidate.pptx'
    with ZipFile(outpath,'w',ZIP_DEFLATED) as out:
        for e in src.infolist():out.writestr(deepcopy(e),patch.get(e.filename,src.read(e.filename)))
        for name,data in patch.items():
            if name not in src.namelist():out.writestr(name,data)
    with ZipFile(outpath) as out:
        assert all(out.read(f'ppt/slides/slide{i}.xml')==src.read(f'ppt/slides/slide{i}.xml') for i in [1,2,4,19])
        assert all(out.read(n)==src.read(n) for n in src.namelist() if n.startswith(('ppt/charts/','ppt/media/','ppt/embeddings/')))
assert elapsed==800,elapsed
for n,m in meta.items():m['slide']=int(n)
(r/'build/defensible-notes.json').write_text(json.dumps(sorted(meta.values(),key=lambda x:x['slide']),ensure_ascii=False,indent=2),encoding='utf8')
(r/'build/defensible-evidence.json').write_text(json.dumps(S,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'main_slides':19,'appendices':11,'speech_seconds':elapsed,'with_transition_seconds':elapsed+60,'main_commit':commit}))
