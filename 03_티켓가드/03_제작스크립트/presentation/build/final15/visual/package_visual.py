from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
from copy import deepcopy
import json,re,posixpath

root=Path('C:/workspace/Ticket_Guard/output/presentation');b=root/'build/final15/visual';out=root/'final15_화면수정본';out.mkdir(exist_ok=True)
ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
def tag(k,n):return '{'+ns[k]+'}'+n
def xml(el):return E.tostring(el,encoding='UTF-8',xml_declaration=True,standalone=True)
base=root/'final15/TicketGuard_최종_15분발표_대본포함.pptx'
d=json.loads((root/'build/final15/content.json').read_text(encoding='utf8'))
updates={
6:dict(title='웹 기록의 수집·처리·저장 흐름',cue='예매 웹과 Kafka를 짚은 뒤, 원본·ingest·flow·network 각 행의 저장 DB로 이동'),
7:dict(title='저장 목적별 MongoDB 구성',cue='표에서 예매 업무·원본 보관·분석 결과·QA 행을 순서대로 짚기',script='이 표는 데이터를 어디에 저장했는지 정리한 것입니다. 예매 업무 저장소에는 좌석과 예매 내역을 둡니다. 원본 저장소에는 카프카에서 받은 기록의 원문과 전달 위치를 남깁니다. 분석 저장소에는 정제된 기록과 오류, 지연을 보관하고, 사용자 흐름 저장소에는 단계별 인원과 이동, 예매 지표를 저장합니다. 시험 설정과 정답표는 큐에이 저장소에 둡니다. 이렇게 목적별로 나눠 필요한 자료를 조회합니다.',key='업무·원본·분석·QA 저장 목적 분리'),
9:dict(title='QA 요청 전송과 판정 조회',cue='위쪽 요청 전송, 아래쪽 판정 조회, 왼쪽 QA DB의 정답표를 차례로 짚기'),
12:dict(title='계산 결과 저장 후 공개 버전 교체'),
14:dict(title='공개 문서 관측 시간과 재시작 영향'),
18:dict(title='원본 저장 위치와 실행 연결 결과',cue='스캔·연결·미연계 숫자를 짚은 뒤 DB와 컬렉션 열에서 실제 저장 위치 확인'),
20:dict(title='재시도에 따라 달라지는 두 성공 비율'),
}
for n,up in updates.items():
 s=d['slides'][n-1];oldtitle=s['title'];oldcue=s['cue'];oldscript=s['script'];oldkey=s['key'];s.update(up)
 s['note']=s['note'].replace(oldtitle,s['title']).replace(oldcue,s['cue']).replace(oldscript,s['script']).replace(oldkey,s['key'])
 s['chars']=len(re.sub(r'\s','',s['script']))
d['chars']=sum(s['chars'] for s in d['slides'])
(b/'content.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
parts={}
with ZipFile(base) as z,ZipFile(b/'replacement-slides.pptx') as r:
 for n,k in [(6,1),(7,2),(9,3),(18,4)]:
  old=E.fromstring(z.read(f'ppt/slides/slide{n}.xml'));new=E.fromstring(r.read(f'ppt/slides/slide{k}.xml'))
  oc=old.find('p:cSld',ns);oldtree=oc.find('p:spTree',ns);oc.replace(oldtree,deepcopy(new.find('p:cSld/p:spTree',ns)))
  old.set('showMasterSp','0')
  oldbg=oc.find('p:bg',ns)
  if oldbg is not None:oc.remove(oldbg)
  newbg=new.find('p:cSld/p:bg',ns)
  if newbg is not None:oc.insert(0,deepcopy(newbg))
  parts[f'ppt/slides/slide{n}.xml']=xml(old)
 def edit(n,shapeid,text):
  name=f'ppt/slides/slide{n}.xml';s=E.fromstring(parts.get(name,z.read(name)))
  sh=s.xpath(f'//p:sp[p:nvSpPr/p:cNvPr[@id="{shapeid}"]]',namespaces=ns)[0];body=sh.find('p:txBody',ns)
  first=body.find('a:p',ns);template=deepcopy(first.find('a:r/a:rPr',ns))
  for el in list(body):
   if el.tag==tag('a','p'):body.remove(el)
  for line in text.split('\n'):
   para=E.SubElement(body,tag('a','p'))
   if first.find('a:pPr',ns) is not None:para.append(deepcopy(first.find('a:pPr',ns)))
   run=E.SubElement(para,tag('a','r'))
   if template is not None:run.append(deepcopy(template))
   E.SubElement(run,tag('a','t')).text=line
  parts[name]=xml(s)
 for n,shapeid,text in [(12,4,updates[12]['title']),(12,5,'발생 시각 기준 집계 · 같은 버전의 요약과 그래프 공개'),(14,4,updates[14]['title']),(20,6,updates[20]['title']),(20,10,'요청 성공 42건 / 79건 · 성공 기록 계정 42개 / 44개'),(11,22,'합격 목표')]:
  edit(n,shapeid,text)
 # Storage names at the bottom of the existing version-publication slide.
 name='ppt/slides/slide12.xml';s=E.fromstring(parts[name]);tree=s.find('p:cSld/p:spTree',ns)
 sh=deepcopy(s.xpath('//p:sp[p:nvSpPr/p:cNvPr[@id="30"]]',namespaces=ns)[0]);sh.find('p:nvSpPr/p:cNvPr',ns).set('id','130')
 x=sh.find('p:spPr/a:xfrm',ns);x.find('a:off',ns).set('x',str(76*9525));x.find('a:off',ns).set('y',str(660*9525));x.find('a:ext',ns).set('cx',str(1128*9525));x.find('a:ext',ns).set('cy',str(38*9525))
 for t in sh.xpath('.//a:t',namespaces=ns):t.text=''
 sh.xpath('.//a:t',namespaces=ns)[0].text='저장: ticketguard_flow의 flow_versions·flow_series    공개 기준: flow_public'
 for prop in sh.xpath('.//a:rPr',namespaces=ns):prop.set('sz','1600')
 tree.append(sh);parts[name]=xml(s)
 # Update the presenter text associated with visibly changed pages.
 for n in updates:
  rel=E.fromstring(z.read(f'ppt/slides/_rels/slide{n}.xml.rels'));rr=next(x for x in rel if x.get('Type','').endswith('/notesSlide'))
  path=posixpath.normpath(posixpath.join('ppt/slides',rr.get('Target')))
  if rr.get('Target').startswith('/'):path=rr.get('Target').lstrip('/')
  note=E.fromstring(z.read(path));body=note.xpath('//p:sp[p:nvSpPr/p:nvPr/p:ph[@type="body"]]/p:txBody',namespaces=ns)[0]
  for el in list(body):
   if el.tag==tag('a','p'):body.remove(el)
  for line in d['slides'][n-1]['note'].split('\n'):
   para=E.SubElement(body,tag('a','p'));run=E.SubElement(para,tag('a','r'));E.SubElement(run,tag('a','t')).text=line
  parts[path]=xml(note)
 with ZipFile(b/'candidate.pptx','w',ZIP_DEFLATED) as dest:
  for item in z.infolist():dest.writestr(item,parts.get(item.filename,z.read(item.filename)))
(b/'changed-slides.json').write_text(json.dumps({'rebuilt':[6,7,9,18],'updated':[11,12,14,20]},indent=2),encoding='utf8')
print('Rebuilt 4 screens; updated 4 screens; notes updated to match.')
