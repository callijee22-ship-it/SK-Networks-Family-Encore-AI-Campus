"""Features 전체 순서별 등록값·Type별 순서 통계와 log_sequence_analysis.md 를 만든다.

원본: 2026-12-15 Codex 작업 폴더의 HDFS_merged_train_review_20261215/analyze_sequences_only.py 를 저장소로 옮긴 것.
경로만 data_prep/type_analysis/_paths.py 기준으로 바꾸고, 계산 로직과 출력 형식은 그대로 두었다.
입력 예시 블록은 inputs/trace_first_examples.json (당시 직접 고른 16개, 생성 스크립트 없음).
실행: python -m data_prep.type_analysis.run_all  (단계 하나만: python -m data_prep.type_analysis.s06_analyze_sequences)
"""
from data_prep.type_analysis._paths import DATA, MERGED, WORK, INPUTS, sha256_fileobj  # noqa: F401
from pathlib import Path
from collections import defaultdict,Counter
import csv,json,hashlib
base=MERGED;src=base/'train.csv'
w=WORK
with src.open('rb') as f:before=sha256_fileobj(f)
rows=[];target=Counter();allreg=defaultdict(Counter);allids=defaultdict(list);typed=defaultdict(list);distributions=defaultdict(lambda:defaultdict(Counter));transitions=defaultdict(Counter)
with src.open(encoding='utf-8-sig',newline='') as f:
 for n,r in enumerate(csv.DictReader(f),1):
  seq=r['Features'];allreg[seq][(r['Label'],r['Type'])]+=1;allids[seq].append((n,r['BlockId'],r['Label'],r['Type']))
  if r['Type']=='':continue
  target[seq]+=1;typed[r['Type']].append(r)
  es=seq.strip('[]').split(',')
  for j in range(1,30):e='E'+str(j);distributions[r['Type']][e][int(r[e])]+=1
  for x,y in zip(es,es[1:]):transitions[r['Type']][(x,y)]+=1
ordered=sorted(target,key=lambda s:(-target[s],s));seqid={s:f'SEQ{i:04d}' for i,s in enumerate(ordered,1)}
outputs=[]
def write(name,fields,rs):
 p=base/name
 with p.open('x',encoding='utf-8-sig',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=fields);wr.writeheader();wr.writerows(rs)
 outputs.append(str(p))
patternrows=[];index=[]
for seq in ordered:
 reg=allreg[seq];examples=allids[seq]
 patternrows.append({'EventSequence':seq,'SequenceId':seqid[seq],'EventCount':len(seq.strip('[]').split(',')),'TypedBlocks':target[seq],'SuccessBlocks':sum(n for (l,t),n in reg.items() if l=='Success'),'FailBlocks':sum(n for (l,t),n in reg.items() if l=='Fail'),'RegisteredLabelTypes':' | '.join(f'{l}/Type={t or "빈 값"}: {n}' for (l,t),n in sorted(reg.items())),'ExampleBlockId':examples[0][1]})
 for n,bid,lab,typ in examples:index.append({'SequenceId':seqid[seq],'TrainDataRow':n,'BlockId':bid,'Label':lab,'Type':typ})
write('sequence_pattern_analysis.csv',list(patternrows[0]),patternrows)
write('sequence_block_index.csv',['SequenceId','TrainDataRow','BlockId','Label','Type'],sorted(index,key=lambda r:r['TrainDataRow']))
mixed=[r for r in patternrows if len(allreg[r['EventSequence']])>1]
write('sequence_registration_differences.csv',list(patternrows[0]),mixed)
tr=[];dv=[];typerows=[]
for typ in sorted(typed,key=lambda t:float(t)):
 rs=typed[typ];c=Counter(r['Features'] for r in rs);v={tuple(r[f'E{i}'] for i in range(1,30)) for r in rs};end=Counter(r['Features'].strip('[]').split(',')[-1] for r in rs)
 typerows.append({'Type':typ,'Blocks':len(rs),'DistinctExactSequences':len(c),'DistinctCountVectors':len(v),'TopSequenceId':seqid[c.most_common(1)[0][0]],'TopSequenceBlocks':c.most_common(1)[0][1],'LastEventCounts':' | '.join(f'{k}:{n}' for k,n in end.most_common())})
 for e,cnt in distributions[typ].items():dv.append({'Type':typ,'Event':e,'Blocks':len(rs),'PresentBlocks':sum(n for v,n in cnt.items() if v>0),'CountDistribution':' | '.join(f'{v}:{n}' for v,n in sorted(cnt.items()))})
 for (x,y),n in transitions[typ].items():tr.append({'Type':typ,'FromEvent':x,'ToEvent':y,'AdjacentOccurrences':n})
write('type_sequence_analysis.csv',list(typerows[0]),typerows)
write('type_event_count_distributions.csv',list(dv[0]),dv)
write('type_adjacent_event_counts.csv',list(tr[0]),tr)
examples=json.loads((INPUTS/'trace_first_examples.json').read_text(encoding='utf-8'))
names={'E1':'已存在块追加','E2':'블록 검증 성공','E3':'대상에게 블록 제공','E4':'블록 제공 중 예외','E5':'블록 수신 진행','E6':'블록 수신 완료(src·dest·size)','E7':'블록 쓰기 예외','E8':'응답 처리기 중단','E9':'블록 수신 완료(size·from)','E10':'응답 처리기 예외','E11':'응답 처리기 종료','E12':'미러 쓰기 중 예외','E13':'빈 패킷 수신','E14':'블록 수신 중 예외','E15':'파일 오프셋 변경','E16':'블록 전송 완료','E17':'블록 전송 실패','E18':'블록 전송 스레드 시작','E19':'블록 재오픈','E20':'삭제 중 블록정보를 찾지 못함','E21':'블록 파일 삭제','E22':'블록 할당','E23':'삭제 대상 집합에 추가','E24':'파일 없는 블록을 복제 목록에서 제거','E25':'블록 복제 요청','E26':'저장 블록 등록·블록 맵 갱신','E27':'중복 저장 요청','E28':'파일에 속하지 않는 블록의 저장 요청','E29':'복제 대기 시간 초과'}
md=['# 로그 순서와 블록 등록값 분석','', '원인 가설을 붙이기 전 단계의 분석이다. 입력은 data/merged_split/train.csv 전체 120,000개다.','', '## 분석 방법','', '1. Type에 숫자가 있는 5,858개 블록의 Features 전체 문자열을 비교했다.','2. 이벤트를 제거하거나 정렬하지 않고 같은 코드가 같은 순서로 반복된 경우에만 같은 시퀀스로 묶었다.','3. 그 시퀀스가 전체 train의 어느 블록에 있고 Label·Type은 무엇인지 다시 연결했다.','4. 횟수 벡터가 같다는 것과 기록 순서까지 같다는 것을 따로 집계했다.','5. 본 문서에는 발생 원인 추론, 장애 메커니즘 이름, 시간 간격 해석을 넣지 않았다.','', '## 전체 결과','', f'- Type 코드가 있는 블록: {sum(target.values()):,}개.',f'- 서로 다른 정확한 기록 순서: {len(target):,}개.',f'- 동일 순서인데 Label·Type 등록값 조합이 둘 이상인 순서: {len(mixed)}개.','- 전체 순서별 목록은 sequence_pattern_analysis.csv, 실제 블록 연결은 sequence_block_index.csv다.','', '## 기록을 먼저 읽는 대표 사례','']
for no,t in enumerate([31,3,16,1,7,0,4,5,21,12,9,13,20,22,25,8],1):
 r=examples[str(t)]['record'];seq=r['Features'];es=seq.strip('[]').split(',')
 md += [f'### 기록 {no:02d} / {seqid[seq]}','', '|기록 순번|이벤트|기록 내용|','|---:|---|---|']
 for n,e in enumerate(es,1):md.append(f'|{n}|{e}|{names[e]}|')
 md+=['', '위 기록이 있는 블록과 실제 등록값:',f'- 예시 BlockId: {r["BlockId"]}',f'- 원본 Label: {r["Label"]}',f'- 원본 Type: {r["Type"]}','- 같은 전체 순서의 등록값: '+', '.join(f'Label {lab}, Type {typ or "빈 값"}: {n}개' for (lab,typ),n in allreg[seq].items()),'', '코드 순서 원문: '+seq,'']
md+=['## Type 등록값별 순서 수 비교','', '|Type|블록 수|정확한 순서 종류|횟수 벡터 종류|가장 많은 순서|해당 블록 수|','|---|---:|---:|---:|---|---:|']
for r in typerows:md.append('|'+ '|'.join(map(str,[r[k] for k in ['Type','Blocks','DistinctExactSequences','DistinctCountVectors','TopSequenceId','TopSequenceBlocks']]))+'|')
md+=['','## 같은 기록 순서의 등록값이 다른 경우','', '아래 차이는 기록에서 확인한 사실이며 원인은 해석하지 않았다.','']
for r in mixed:md+=['- '+r['SequenceId']+': '+r['RegisteredLabelTypes'],'  '+r['EventSequence']]
md+=['','## 보존한 구분','', '- CSV에 기록된 코드 순서이며 원본 서버 주소·예외 상세가 복원된 것은 아니다.','- 같은 BlockId에 여러 요청·노드의 로그가 모일 수 있으므로 이것이 단일 요청 실행 순서인지 단정하지 않았다.','- Type 빈 값과 0.0은 구분했다. 원본 Label·Type·Features는 수정하지 않았다.','- 앞서 만든 원인 추론 문서는 이번 분석 결과와 분리했다.']
report=base/'log_sequence_analysis.md';report.write_text('\n'.join(md)+'\n',encoding='utf-8');outputs.append(str(report))
with src.open('rb') as f:assert before==sha256_fileobj(f)
print(json.dumps({'typed_blocks':sum(target.values()),'exact_sequences':len(target),'mixed_sequences':len(mixed),'matching_success_blocks':sum(r['SuccessBlocks'] for r in patternrows),'type_summaries':typerows,'outputs':outputs},ensure_ascii=False))
