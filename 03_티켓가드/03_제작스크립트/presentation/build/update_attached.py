from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
from copy import deepcopy
import json,hashlib

root=Path('C:/workspace/Ticket_Guard/output/presentation')
source=root/'sources/TicketGuard_발표자료_사용자초안.pptx'
P='http://schemas.openxmlformats.org/presentationml/2006/main'
A='http://schemas.openxmlformats.org/drawingml/2006/main'
NS={'p':P,'a':A}
patch={};changes=[]
def xml(e):return E.tostring(e,xml_declaration=True,encoding='UTF-8',standalone=True)
def get(x,id):
    return next(e for e in x.findall('.//p:sp',NS) if e.find('p:nvSpPr/p:cNvPr',NS).get('id')==str(id))
def settext(sh,value,size=None):
    body=sh.find('p:txBody',NS)
    pars=body.findall('a:p',NS)
    sample=deepcopy(pars[0])
    pr=sample.find('a:pPr',NS)
    rp=sample.find('.//a:rPr',NS)
    if rp is None:rp=sample.find('.//a:defRPr',NS)
    rp=deepcopy(rp) if rp is not None else E.Element(f'{{{A}}}rPr')
    rp.tag=f'{{{A}}}rPr'
    if size:rp.set('sz',str(round(size*75)))
    for para in pars:body.remove(para)
    for row in value.split('\n'):
        para=E.SubElement(body,f'{{{A}}}p')
        if pr is not None:para.append(deepcopy(pr))
        run=E.SubElement(para,f'{{{A}}}r');run.append(deepcopy(rp))
        E.SubElement(run,f'{{{A}}}t').text=row
def position(sh,x=None,y=None,w=None,h=None):
    t=sh.find('p:spPr/a:xfrm',NS);off=t.find('a:off',NS);ext=t.find('a:ext',NS)
    for k,v in [('x',x),('y',y)]:
        if v is not None:off.set(k,str(round(v*9525)))
    for k,v in [('cx',w),('cy',h)]:
        if v is not None:ext.set(k,str(round(v*9525)))
def label(x,template,value,left,top,width,height,size):
    sh=deepcopy(get(x,template));ids=[int(e.get('id')) for e in x.findall('.//p:cNvPr',NS)]
    cp=sh.find('p:nvSpPr/p:cNvPr',NS);cp.set('id',str(max(ids)+1));cp.set('name','Latest implementation note')
    settext(sh,value,size);position(sh,left,top,width,height)
    x.find('p:cSld/p:spTree',NS).append(sh)

updated_explanations={
6:'관람객이 좌석을 고르면 웹이 기록을 만듭니다. Kafka는 기록을 전달하는 통로, Spark는 정리와 계산을 맡는 작업, MongoDB는 보관하는 저장소입니다. 원본 보관과 분석은 Kafka 뒤에서 나란히 진행됩니다. 최신 사용자 흐름인 flow는 받은 기록으로 바로 계산하며, 원본 DB와의 대조는 실시간 경로에서 분리했습니다. 네트워크 분석인 network에는 원본 대조가 남아 있어 두 경로를 구분합니다.',
9:'Spark는 역할별로 기록을 처리합니다. ingest는 형식을 확인해 잘못된 자료를 따로 보관합니다. flow는 Kafka에서 받은 기록으로 사용자 단계와 예매 결과를 계산합니다. network는 원본 대조를 거쳐 요청과 오류, 지연을 집계합니다. flow와 network의 처리 경로가 같지는 않습니다. 계약과 계산 검사를 통과한 결과를 저장하고 공개합니다.',
10:'관리자는 사용자 흐름, 네트워크 상태, 이상탐지 화면에서 원인을 살펴봅니다. 계산 결과는 저장하고 상태와 버전을 확인한 뒤 공개합니다. 최근 변경에서는 QA가 PASS여도 DB 기록 확인으로 이동할 수 있게 됐습니다. 실행 시작과 종료 시각을 전달해 그 시간 구간의 시험 계정 기록을 조회합니다. 현재 캡처는 이전 화면의 구성 예시이며 새 실행의 측정값을 뜻하지 않습니다.',
11:'QA 참가자는 정상과 매크로 역할에 따라 같은 예매 길을 다르게 이동합니다. 점 간격은 빠른 반복을 설명하는 예시이며 모든 매크로가 빠르다는 뜻은 아닙니다. 최신 첫 설정 화면은 20명을 10명씩 나눠 진입시키고 검사 항목을 직접 고르는 기본값입니다. 이는 처음 설정값일 뿐, 실제 시험 조건이나 검증한 최대 부하를 의미하지 않습니다.',
12:'QA는 누가 정상이고 누가 봇인지 정답표로 알고 있지만, 시스템은 행동 기록으로 판단합니다. 두 결과를 비교해 미탐과 오탐을 확인합니다. 최신 QA에서는 예매 전 브라우저 응답 없음 등의 일부 상태를 탈락으로 별도 기록하고, 정책 차단이나 예매 진행 중 오류와 구분합니다. PASS여도 모든 참가자가 예매를 완료했다는 뜻은 아닙니다. 완료·매진·차단·탈락·오류를 함께 확인해야 합니다. 캡처 숫자는 화면 예시이며 최신 성능 결과가 아닙니다.',
14:'좌석 선택 기록이 구매 완료 기록보다 늦게 도착할 수 있습니다. 사용자 흐름은 같은 예매 시도와 발생 시각을 기준으로 처리 범위 안의 기록을 다시 계산합니다. 너무 오래됐거나 시각이 허용 범위보다 미래이거나 해석할 수 없는 입력은 flow 지표에서 건너뛰고 사유별 건수를 남깁니다. 너무 오래된 기록은 기본 1시간 집계 범위와 300초 유예를 벗어난 경우입니다. 원본 보관과 실시간 집계는 구분됩니다. 이전 flow의 원본 DB 10초 대기 설명은 최신 코드에서 제거됐습니다.',
15:'예매 기록은 보내기, 저장하기, 분석하기 단계를 거칩니다. 중간에 멈춰도 기록이 빠지거나 겹치지 않도록 아직 못 보낸 기록은 대기함에 남겨 다시 보냅니다. 저장이 끝난 위치와 분석 진행 위치도 각각 기록해 필요한 구간을 다시 처리합니다. flow는 작업이 종료되면 재시작하도록 설정했습니다. 실제로 확인한 결과는 원본을 일부 저장한 뒤 같은 기록을 다시 받아도 중복 보관되지 않았다는 표본 시험입니다. 자동 재시작 설정만으로 모든 장애의 무손실 복구가 검증된 것은 아닙니다.',
16:'현재 구성은 1초 작업 주기, 배치 입력 상한 1,000건, ingest의 DB 묶음 쓰기 200건을 사용합니다. 최신 flow는 실시간 원본 대조와 대기 경로를 분리했고 소비 그룹도 정제 경로와 나눴습니다. 오른쪽 그래프는 이전 구현에서 측정한 공개 문서 관측 기록입니다. 재시작 첫 회차에는 준비와 재처리가 포함됐고 실행 조건도 달랐습니다. 현재 구현의 속도나 개선률을 증명하는 그래프가 아니므로, 같은 조건의 최신 재측정이 필요합니다.',
17:'이 그래프는 4주차 당시의 50명 시험 결과입니다. 정상 35명과 봇 15명이 참가했고 예매 확정 42명, 선호 좌석 소진 8명이었습니다. 좌석 클릭 441건은 모두 도착했고 서버 이벤트 799건은 누락·중복이 없었습니다. 전달 p95 36ms는 발생부터 Kafka 도착까지만의 시간입니다. 당시 봇 15명도 예매했으므로 탐지 성능으로 해석하지 않습니다. 최근 QA 기본값 20명이나 분리된 탈락 집계의 결과로 이 수치를 바꾸지 않습니다.',
18:'프로젝트의 가치는 행동부터 근거 조회와 독립 검증까지 연결한 점입니다. 이제 같은 정책·봇·자원 조건에서 탐지율과 오탐률을 비교하고, 차단과 시험 탈락을 구분해야 합니다. 화면까지의 전체 지연과 장시간 부하·장애 복구는 추가 검증 과제입니다. 최신 구현 변경과 과거 시험 결과를 구분해 설명하며, 매크로를 모두 막았다는 결론으로 마무리하지 않습니다.',
19:'이상으로 TicketGuard 발표를 마치겠습니다. 감사합니다. 로고 모션을 배경으로 질의응답을 받습니다.'
}
sources={
6:'pipeline/docs/user_flow.md; pipeline/network_metrics/runtime.py; commit 67da4a9',
9:'pipeline/user_flow/runtime.py; pipeline/docs/user_flow.md; pipeline/docs/network_status.md',
10:'PR #76, #78; QA screen_04_test_result.html; admin qa_run/reader.py',
11:'PR #80; qa dashboard/routes/test_run_routes.py 기본 VU 20, wave_size 10, suite_names=()',
12:'PR #77; qa test_suites/booking_flow.py; domain/models.py; verdict_accuracy.py',
14:'pipeline/user_flow/runtime.py classify(); pipeline/docs/user_flow.md 건너뛰는 이벤트',
15:'compose.flow.yml restart: unless-stopped; PR #79; raw_consumer/VALIDATION.md',
16:'main pipeline configuration; pipeline/docs/validation.md 과거 측정 기록; 최신 성능 수치 없음',
17:'4주차 QA 구현 결과 보고서 10~11쪽; README 2.13. 과거 실행 기록 유지',
18:'현재 main 구현과 알려진 제한; 최신 성능 재시험 결과는 미확보',
19:'첨부 원본의 마지막 로고 모션 유지'
}
meta=json.loads((root/'build/slides.json').read_text(encoding='utf-8'))
meta.append({'slide':19,'title':'질의응답','section':'마무리 · 질의응답','seconds':5,'start':825,'explain':'','point':'로고 모션을 배경으로 인사.','bridge':'질의응답.','source':''})
meta[14]['seconds']=40
elapsed=0
with ZipFile(source) as z:
    # PowerPoint's source contains stale chart content-type entries at a nonexistent path.
    ct=E.fromstring(z.read('[Content_Types].xml'))
    for entry in list(ct):
        part=entry.get('PartName','').lstrip('/')
        if part in ['ppt/slides/charts/chart1.xml','ppt/slides/charts/chart2.xml'] and part not in z.namelist():
            ct.remove(entry)
    patch['[Content_Types].xml']=xml(ct)
    for n in [6,9,10,11,12,14,15,16,18,19]:
        path=f'ppt/slides/slide{n}.xml';x=E.fromstring(z.read(path))
        if n==6:
            settext(get(x,27),'원본은 따로 보관하고\n사용자 흐름은 받은 기록으로 계산',30)
            settext(get(x,28),'flow: 받은 기록으로 실시간 계산 · network: 원본 대조 유지 · 원본 보관은 별도',18)
        elif n==9:
            settext(get(x,11),'입력 기록으로 단계·완료 계산',26)
            settext(get(x,18),'flow는 실시간 원본 대조를 분리 · network는 원본 대조 유지 · 형식 오류와 행동 이상은 구분',18)
        elif n==10:
            settext(get(x,11),'QA 결과(PASS·FAIL) → DB 기록 확인',28)
            settext(get(x,12),'기존 화면 예시(공개 수치 없음) · 현재는 PASS에서도 해당 시험 시간 구간을 조회',18)
        elif n==11:
            label(x,36,'시연 기본값: 20명 · 10명씩 나눠 진입 · 검사 항목 직접 선택',72,591,1136,28,20)
        elif n==12:
            settext(get(x,8),'미탐: 봇을 놓침\n오탐: 정상 사용자를 의심\n차단: 시스템 정책 적용\n탈락: 예매 전 응답 없음',22)
            position(get(x,8),840,448,370,129)
            label(x,9,'PASS여도 완료·매진·차단·탈락·오류를 따로 확인',72,583,1136,33,23)
        elif n==14:
            settext(get(x,3),'처리 범위 안의 기록을 발생 순서로 다시 본다',40)
            label(x,22,'범위 밖의 시각·형식 오류는 건너뛰고 사유별 건수 기록',72,551,1136,40,24)
            settext(get(x,22),'flow 집계: 기본 1시간 + 유예 300초 · 원본 보관과 실시간 집계는 구분',18)
        elif n==15:
            settext(get(x,3),'멈춰도, 처리한 위치를 확인해 다시 시작한다',40)
            settext(get(x,9),'처리 완료 위치',29)
            settext(get(x,10),'진행 정보를 보고 재처리',29)
            columns=[(23,11,12,72,'보내기','못 보낸 기록 남기기','연결이 돌아오면\n대기한 기록을 다시 보냄'),(24,13,14,475,'저장하기','저장이 끝난 곳 표시','저장 성공을 확인한 뒤\n완료 위치를 남김'),(25,15,16,878,'분석하기','분석한 위치 남기기','진행 위치를 확인하고\n필요한 구간을 다시 분석')]
            for stage,heading,body,left,a,b,c in columns:
                settext(get(x,stage),a,24);position(get(x,stage),left,396,330,35)
                settext(get(x,heading),b,27);position(get(x,heading),left,444,330,42)
                settext(get(x,body),c,24);position(get(x,body),left,499,330,78)
            label(x,17,'flow 자동 재시작 설정 추가 · 재시작 후 저장된 진행 정보를 활용',72,353,1136,29,21)
            settext(get(x,17),'원본의 부분 저장 실패·재수신 표본 시험에서 중복 없는 보관 확인 · 모든 장애의 복구 검증은 아님',17)
        elif n==16:
            settext(get(x,3),'작업 주기·입력량·저장 방식을 나눠 조정했다',40)
            settext(get(x,9),'ingest DB 묶음 쓰기',24)
            settext(get(x,11),'이전 구성의 측정 기록 · 재시작 1회차는 준비·재처리 포함 · 최신 flow의 성능 결과가 아님',18)
        elif n==18:
            settext(get(x,7),'탐지율·오탐률 + 차단·탈락 구분',22)
        elif n==19:
            settext(get(x,4),'마무리 · 질의응답');settext(get(x,2),'19')
        patch[path]=xml(x);changes.append(n)
    # Preserve the native chart and values; identify its observations as historical.
    chart='ppt/charts/chart1.xml'
    cx=E.fromstring(z.read(chart))
    C='http://schemas.openxmlformats.org/drawingml/2006/chart'
    title=cx.find(f'.//{{{C}}}title')
    if title is not None:
        ts=title.findall(f'.//{{{A}}}t')
        if ts:
            ts[0].text='이전 구성의 공개 관측 시간 (초)'
            for t in ts[1:]:t.text=''
            patch[chart]=xml(cx)
    # Restore the prior deck's exact matching chart data snapshots lost during the user's save.
    with ZipFile(root/'TicketGuard_발표자료.pptx') as prior:
        for i in [1,2]:
            name=f'ppt/charts/chart{i}.xml'
            current=E.fromstring(patch.get(name,z.read(name)))
            previous=E.fromstring(prior.read(f'ppt/slides/charts/chart{i}.xml'))
            ns_c={'c':C}
            assert current.xpath('//c:ser//c:v/text()',namespaces=ns_c)==previous.xpath('//c:ser//c:v/text()',namespaces=ns_c)
            for f,old_f in zip(current.findall(f'.//{{{C}}}f'),previous.findall(f'.//{{{C}}}f')):f.text=old_f.text
            current.append(deepcopy(previous.find(f'{{{C}}}externalData')))
            patch[name]=xml(current)
            rel=E.fromstring(prior.read(f'ppt/slides/charts/_rels/chart{i}.xml.rels'))
            for r in rel:r.set('Target',r.get('Target').replace('../../embeddings/','../embeddings/'))
            patch[f'ppt/charts/_rels/chart{i}.xml.rels']=xml(rel)
            wb=f'ppt/embeddings/chart-data-snapshot-{i:03}.xlsx'
            patch[wb]=prior.read(wb)
    if not any(e.get('Extension')=='xlsx' for e in ct):
        E.SubElement(ct,'{http://schemas.openxmlformats.org/package/2006/content-types}Default',Extension='xlsx',ContentType='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    patch['[Content_Types].xml']=xml(ct)
    # Update notes without changing any master, image, GIF, chart values or template asset.
    for n,m in enumerate(meta,1):
        m['start']=elapsed;elapsed+=m['seconds']
        if n in updated_explanations:m['explain']=updated_explanations[n];m['source']=sources[n]
        if n==15:m['point']='보내기 → 저장하기 → 분석하기 세 단계를 순서대로 짚고, 자동 재시작은 구성 추가라는 점을 설명.'
        if n==12:m['point']='정답표와 판정 비교 → 차단·탈락 구분 → PASS에서도 개별 상태를 확인.'
        if n==14:m['point']='도착 순서와 발생 순서 비교 → 하단의 집계 범위와 제외 건수 표시.'
        if n==19:m['bridge']='질의응답.'
        note=f"{n} / {m['title'] or m['section']}\n권장 시간: {m['seconds']}초 · 누적 {m['start']//60}분 {m['start']%60}초\n\n[설명할 핵심]\n{m['explain']}\n\n[화면을 짚을 순서]\n{m['point']}\n\n[다음 장 연결]\n{m['bridge']}\n\n[근거·범위]\n{m['source']}\nGitHub main 확인 기준: 5a945314d1f4b2babe226e085e65d9cb41633229. 검토일 2026-11-29. 최신 구현과 과거 실측은 구분. 설명 13분 45초 + 전환 여유 1분 = 14분 45초 계획. 실제 리허설 시간은 별도 확인."
        np=f'ppt/notesSlides/notesSlide{n}.xml'
        nx=E.fromstring(z.read(np))
        body=next((e for e in nx.findall('.//p:sp',NS) if e.find('p:nvSpPr/p:nvPr/p:ph',NS) is not None and e.find('p:nvSpPr/p:nvPr/p:ph',NS).get('type')=='body'),None)
        if body is not None:settext(body,note)
        patch[np]=xml(nx)
    candidate=root/'build/attached-updated-candidate.pptx'
    with ZipFile(candidate,'w',ZIP_DEFLATED) as out:
        for e in z.infolist():out.writestr(deepcopy(e),patch.get(e.filename,z.read(e.filename)))
        for name,data in patch.items():
            if name not in z.namelist():out.writestr(name,data)
    with ZipFile(candidate) as out:
        untouched=[n for n in z.namelist() if n not in patch]
        assert all(z.read(n)==out.read(n) for n in untouched)
        assert all(z.read(n)==out.read(n) for n in z.namelist() if n.startswith('ppt/media/'))
        assert z.read('ppt/slides/slide4.xml')==out.read('ppt/slides/slide4.xml')
        assert z.read('ppt/slides/slide17.xml')==out.read('ppt/slides/slide17.xml')
assert elapsed==825
(root/'build/attached-updated-notes.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
(root/'build/attached-update-manifest.json').write_text(json.dumps({'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'changed_slides':changes,'all_media_preserved':True,'all_masters_preserved':True,'team_slide_preserved':True,'historical_result_slide_preserved':True,'unchanged_parts':len(untouched),'seconds':elapsed,'slide_count':19},ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'candidate':str(candidate),'changed_slides':changes,'seconds':elapsed,'preserved_parts':len(untouched)}))
