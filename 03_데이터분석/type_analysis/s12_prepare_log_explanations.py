"""Type별 공통 로그 해설용 중간 자료(_work/common_log_explanation_data.json)를 만든다.

원본: 2026-12-15 Codex 작업 폴더의 HDFS_merged_train_review_20261215/prepare_common_log_explanations.py 를 저장소로 옮긴 것.
경로만 data_prep/type_analysis/_paths.py 기준으로 바꾸고, 계산 로직과 출력 형식은 그대로 두었다.
실행: python -m data_prep.type_analysis.run_all  (단계 하나만: python -m data_prep.type_analysis.s12_prepare_log_explanations)
"""
from data_prep.type_analysis._paths import DATA, MERGED, WORK, INPUTS, sha256_fileobj  # noqa: F401
from pathlib import Path
from collections import defaultdict,Counter
import csv,json
w=WORK;a=json.loads((w/'groups.json').read_text(encoding='utf-8'));base=MERGED
bytype=defaultdict(list)
for r in csv.DictReader((base/'type_block_log_records.csv').open(encoding='utf-8-sig',newline='')):bytype[r['Type']].append(r)
allcommon=defaultdict(list)
for p in a['common_contiguous_patterns']:allcommon[p['Type']].append(p)
focus={0:{'E25','E18','E16','E6'},1:{'E27'},3:{'E22','E5'},4:{'E28'},5:{'E20'},7:{'E13'},8:{'E29'},9:{'E7','E10','E14','E15'},12:{'E20'},13:{'E7','E10','E14','E15','E8'},16:{'E7','E10','E14'},20:{'E17','E7'},21:{'E20'},22:{'E25','E18'},25:{'E24'},31:{'E7'}}
result=[]
for s in a['type_summaries']:
 typ=s['Type'];rows=bytype[typ];core=s['CommonOrderedSequence'].strip('[]').split(',');cm=Counter(core)
 mandatory={e:min(int(r[e]) for r in rows) for e in [f'E{i}' for i in range(1,30)]};mandatory={e:n for e,n in mandatory.items() if n}
 positions={};for_csv=[]
 for e in [f'E{i}' for i in range(1,30)]:
  n=mandatory.get(e,0);present=sum(int(r[e])>0 for r in rows)
  if present/len(rows)<0.5:continue
  if n>0 and cm[e]>=n:continue
  contexts=Counter()
  for r in rows:
   seq=r['Features'].strip('[]').split(',');seen=set()
   for i,x in enumerate(seq):
    if x==e:seen.add(tuple(seq[max(0,i-1):min(len(seq),i+2)]))
   for p in sorted(seen):contexts[p]+=1  # 원본은 set 순서라 동률 순서가 실행마다 달랐다. 정렬해 고정.
  positions[e]={'MinimumCount':n,'PresentBlocks':present,'SupportPct':round(present/len(rows)*100,3),'CoreCount':cm[e],'contexts':[{'Sequence':'['+','.join(p)+']','Blocks':v,'SupportPct':round(v/len(rows)*100,3)} for p,v in contexts.most_common()]}
 focal=focus[int(float(typ))]
 candidates=[p for p in allcommon[typ] if set(p['ContiguousSequence'].strip('[]').split(','))&focal]
 candidates.sort(key=lambda p:(-p['Blocks'],-len(p['ContiguousSequence'].split(',')),p['ContiguousSequence']))
 chosen=[]
 for p in candidates:
  tok=p['ContiguousSequence'].strip('[]').split(',')
  if any(set(tok)<=set(q['ContiguousSequence'].strip('[]').split(',')) for q in chosen):continue
  chosen.append({k:v for k,v in p.items() if k!='BlockIds'})
  if len(chosen)==3:break
 if not chosen:chosen=[{k:v for k,v in p.items() if k!='BlockIds'} for p in allcommon[typ][:2]]
 result.append({'Type':typ,'Blocks':len(rows),'Core':core,'MinimumCounts':mandatory,'VariablePositions':positions,'FocusContiguous':chosen})
(w/'common_log_explanation_data.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
for r in result:print(r['Type'],'focus',[(p['ContiguousSequence'],p['Blocks']) for p in r['FocusContiguous']])
