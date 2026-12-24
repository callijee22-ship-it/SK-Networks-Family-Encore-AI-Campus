"""Type 코드가 있는 5,858블록에 설명 라벨(TypeLabel 등)을 붙인다.

원본: 2026-12-15 Codex 작업 폴더의 HDFS_merged_train_review_20261215/label_type_blocks.py 를 저장소로 옮긴 것.
경로만 data_prep/type_analysis/_paths.py 기준으로 바꾸고, 계산 로직과 출력 형식은 그대로 두었다.
실행: python -m data_prep.type_analysis.run_all  (단계 하나만: python -m data_prep.type_analysis.s02_label_type_blocks)
"""
from data_prep.type_analysis._paths import DATA, MERGED, WORK, INPUTS, sha256_fileobj  # noqa: F401
from pathlib import Path
from decimal import Decimal
from collections import Counter,defaultdict
import csv,json,hashlib
src=MERGED/'train.csv';outdir=src.parent
full=outdir/'train_labeled.csv';subset=outdir/'train_type_labeled.csv';summary=outdir/'type_label_summary.csv';rulefile=outdir/'labeling_rules.md';auditfile=outdir/'labeling_summary.json'
for f in [full,subset,summary,rulefile,auditfile]:
 if f.exists():raise FileExistsError(str(f))
def sha(p):
 with p.open('rb') as f:return sha256_fileobj(f)
before=sha(src)
event_names={'E28':'파일 무소속 블록 저장 요청','E20':'삭제 중 블록정보 없음','E27':'중복 저장 요청','E13':'빈 패킷 수신','E7':'쓰기 예외','E10':'응답 처리기 예외','E14':'수신 중 예외','E17':'전송 실패','E8':'응답 처리기 중단','E12':'미러 쓰기 예외','E15':'블록 파일 오프셋 변경','E24':'파일 없는 블록의 복제 목록 제거','E19':'블록 재오픈','E29':'복제 대기 시간 초과','E1':'이미 있는 블록 추가'}
# These names describe observed train patterns; they are not an official Type dictionary.
type_names={0:'복제 전송·삭제 대상 등록 전 삭제',1:'중복 저장 요청',3:'할당·수신 진행 기록만 존재',4:'파일 무소속 블록 저장 요청',5:'삭제 중 블록정보 없음',7:'빈 패킷 수신',8:'복제 대기 시간 초과',9:'쓰기 예외와 수신·등록 기록 동반',12:'삭제 중 블록정보 없음',13:'쓰기·수신 예외와 응답 중단·오프셋 변경',16:'쓰기·응답·수신 예외와 완료·등록 기록 없음',20:'복제 전송 실패',21:'삭제 중 블록정보 없음',22:'복제 전송 시작·완료 기록 없음',25:'파일 없는 블록의 복제 목록 제거',31:'쓰기 예외와 완료·등록 기록 없음'}
def annotate(r):
 c={f'E{i}':int(r[f'E{i}']) for i in range(1,30)}
 seq=r['Features'].strip('[]').split(',');pos=defaultdict(list)
 for i,e in enumerate(seq):pos[e].append(i)
 early=bool(pos['E21'] and pos['E23'] and pos['E21'][0]<pos['E23'][0])
 missing=not(c['E9'] or c['E6']) and not c['E26']
 predicates={0:bool(c['E16'] and c['E6'] and early),1:bool(c['E27']),3:set(seq)<={'E5','E22'} and bool(c['E5'] and c['E22']),4:bool(c['E28']),5:bool(c['E20']),7:bool(c['E13']),8:bool(c['E29']),9:bool(c['E7'] and c['E9'] and c['E26']),12:bool(c['E20']),13:all(c[e]>0 for e in ['E7','E14','E8','E15']),16:all(c[e]>0 for e in ['E7','E10','E14']) and missing,20:bool(c['E17'] and c['E18']),21:bool(c['E20']),22:bool(c['E25'] and c['E18'] and not c['E16'] and not c['E6']),25:bool(c['E24']),31:bool(c['E7'] and missing)}
 tags=[name for e,name in event_names.items() if c[e]]
 flows=[];ev=[f'{e}={c[e]}' for e in event_names if c[e]]
 if c['E5'] and not(c['E9'] or c['E6']):flows.append('수신 완료 기록 없음');ev.extend(['E5='+str(c['E5']),'E9=0','E6=0'])
 if not c['E26']:flows.append('저장 등록 기록 없음');ev.append('E26=0')
 if c['E16'] and c['E6']:flows.append('복제 전송·수신 완료 기록');ev.extend([f'E16={c["E16"]}',f'E6={c["E6"]}'])
 if c['E25'] and c['E18'] and not c['E16'] and not c['E6']:flows.append('복제 요청·시작 후 완료 기록 없음');ev.extend(['E25='+str(c['E25']),'E18='+str(c['E18']),'E16=0','E6=0'])
 if early:flows.append('삭제 대상 등록 전 삭제 기록');ev.append(f'E21@{pos["E21"][0]+1}<E23@{pos["E23"][0]+1}')
 if pos['E28']:
  j=pos['E28'][0]
  if j+1<len(seq) and seq[j+1]=='E26':flows.append('파일 무소속 요청 직후 저장 등록 기록');ev.append(f'E28@{j+1}->E26@{j+2}')
 if pos['E20'] and pos['E23'] and pos['E20'][0]>pos['E23'][0]:flows.append('삭제 대상 등록 뒤 블록정보 없음');ev.append(f'E23@{pos["E23"][0]+1}<E20@{pos["E20"][0]+1}')
 if set(seq)<={'E5','E22'}:flows.append('할당·수신 진행 기록만 존재');ev.append('Features='+r['Features'])
 typ=int(Decimal(r['Type']));name=type_names.get(typ,'유형 설명 미정');matched=predicates.get(typ,False)
 # BlockLabel uses actual events and flow even when the representative Type label is not supported.
 block=' | '.join(tags or flows or ['설명 라벨 검토 필요'])
 return {'TypeLabel':name,'BlockLabel':block,'FlowLabel':' | '.join(flows),'LabelEvidence':'; '.join(dict.fromkeys(ev)),'TypeLabelStatus':'관찰 근거 일치' if matched else '대표 라벨 근거 부족'},typ,matched
added=['TypeLabel','BlockLabel','FlowLabel','LabelEvidence','TypeLabelStatus']
bytype=defaultdict(Counter);exceptions=[];total=0;count=0;labels=Counter()
with src.open(encoding='utf-8-sig',newline='') as f,full.open('x',encoding='utf-8-sig',newline='') as fo,subset.open('x',encoding='utf-8-sig',newline='') as fs:
 rd=csv.DictReader(f);original_fields=rd.fieldnames;fields=original_fields+added
 fw=csv.DictWriter(fo,fieldnames=fields);sw=csv.DictWriter(fs,fieldnames=fields);fw.writeheader();sw.writeheader()
 for r in rd:
  total+=1
  if r['Type']=='':nr={**r,**{k:'' for k in added}}
  else:
   vals,typ,matched=annotate(r);nr={**r,**vals};sw.writerow(nr);count+=1;bytype[typ]['blocks']+=1;bytype[typ]['matched']+=matched;bytype[typ]['review']+=not matched;labels[vals['BlockLabel']]+=1
   if not matched:exceptions.append({'BlockId':r['BlockId'],'Type':r['Type'],'TypeLabel':vals['TypeLabel'],'actual_label':vals['BlockLabel'],'evidence':vals['LabelEvidence']})
  fw.writerow(nr)
with summary.open('x',encoding='utf-8-sig',newline='') as f:
 cols=['Type','TypeLabel','Blocks','SupportedBlocks','ReviewBlocks','SupportRate','DefinitionStatus'];wr=csv.DictWriter(f,fieldnames=cols);wr.writeheader()
 for t in sorted(bytype):
  v=bytype[t];wr.writerow({'Type':t,'TypeLabel':type_names[t],'Blocks':v['blocks'],'SupportedBlocks':v['matched'],'ReviewBlocks':v['review'],'SupportRate':round(v['matched']/v['blocks'],6),'DefinitionStatus':'本train観察名'.replace('本train観察名','본 train 관찰명 / 공식 번호 정의 아님')})
# Confirm original values and row order are fully preserved.
with src.open(encoding='utf-8-sig',newline='') as f,full.open(encoding='utf-8-sig',newline='') as g:
 a=csv.DictReader(f);b=csv.DictReader(g)
 for i,(r,nr) in enumerate(zip(a,b,strict=True),1):
  assert all(r[k]==nr[k] for k in original_fields),(i,r['BlockId'])
  if r['Type']=='':assert all(nr[k]=='' for k in added)
 assert i==total==120000
assert count==5858
assert sha(src)==before
rules=['# Type 코드가 있는 블록의 설명 라벨','', '입력: data/merged_split/train.csv 전체 120,000개. 대상은 Type이 빈 값이 아닌 5,858개. 0.0도 포함한다.','참고: HDFS_이벤트_29종_정리.pdf(팀 공유 자료) (2쪽). 이벤트 의미를 참고하고, 각 블록의 E1~E29와 Features를 직접 확인했다.','', '## 출력','', '- train_type_labeled.csv: 대상 5,858개만 추출하고 설명 열 추가.','- train_labeled.csv: 전체 120,000개. 원본 35개 열은 그대로 보존하고 설명 열만 추가. Type 빈 값인 행의 추가 열은 모두 빈 값.','- type_label_summary.csv: Type별 관찰 이름과 근거 일치·검토 필요 개수.','', '## 추가 열','', '- TypeLabel: 같은 Type의 대표 관찰 패턴에 붙인 설명 이름. 공식 Type 번호 사전이 아니다.','- BlockLabel: 각 블록에서 실제 확인된 이벤트의 한국어 라벨. 여러 이벤트가 있으면 모두 표시.','- FlowLabel: 실제 순서·완료 기록 부재·복제 기록 등의 상황. 기록 없음과 실패 확정은 구분한다.','- LabelEvidence: 이벤트 횟수와 순서. @숫자는 Features 안의 1부터 시작하는 이벤트 위치다.','- TypeLabelStatus: 대표 관찰 패턴이 해당 블록에서 확인되면 관찰 근거 일치, 아니면 대표 라벨 근거 부족.','', '## 원칙','', '원본 Label(Success/Fail)과 Type은 변경하지 않았다. Type만 보고 이벤트가 있다고 가정하지 않았다. PDF의 정상 0% 같은 반올림 비율을 절대 규칙으로 사용하지 않았다. E4는 단독 장애 라벨로 사용하지 않았다. Type 5/12/21은 모두 삭제 정보 메시지가 있으므로 관찰 이름이 같을 수 있다. 원래 유형 구분 원인은 추정하지 않았다.','', '## 대표 라벨 검증 조건','', '|Type|관찰 이름|블록에서 확인할 조건|','|---|---|---|']
conditions={0:'E16·E6 존재 및 첫 E21이 첫 E23보다 앞',1:'E27 존재',3:'Features에 E5·E22만 존재',4:'E28 존재',5:'E20 존재',7:'E13 존재',8:'E29 존재',9:'E7·E9·E26 존재',12:'E20 존재',13:'E7·E14·E8·E15 존재',16:'E7·E10·E14 존재, E9·E6·E26 없음',20:'E17·E18 존재',21:'E20 존재',22:'E25·E18 존재, E16·E6 없음',25:'E24 존재',31:'E7 존재, E9·E6·E26 없음'}
for t in sorted(type_names):rules.append(f'|{t}|{type_names[t]}|{conditions[t]}|')
rules+=['', '## 대표 라벨과 다른 블록','']
for e in exceptions:rules.append(f"- {e['BlockId']} / Type {e['Type']} / 대표: {e['TypeLabel']} / 실제: {e['actual_label']} / 근거: {e['evidence']}")
with rulefile.open('x',encoding='utf-8') as f:f.write('\n'.join(rules)+'\n')
report={'source':str(src),'reference_pdf':'HDFS_이벤트_29종_정리.pdf(팀 공유 자료)','rows':total,'annotated_rows':count,'unchanged_blank_type_rows':total-count,'original_source_sha256':before,'source_unchanged':True,'original_fields_verified_for_every_row':True,'added_columns':added,'by_type':{t:dict(c) for t,c in bytype.items()},'review_required':exceptions,'top_block_labels':labels.most_common(12),'outputs':[str(p) for p in [full,subset,summary,rulefile]]}
with auditfile.open('x',encoding='utf-8') as f:json.dump(report,f,ensure_ascii=False,indent=2)
print(json.dumps(report,ensure_ascii=False))
