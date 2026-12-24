"""occurrence_split·traces_split 학습 파일을 BlockId로 합쳐 merged_split/train.csv 를 만든다.

원본: 2026-12-15 Codex 작업 폴더의 HDFS_block_review_20261215/merge_train.py 를 저장소로 옮긴 것.
경로만 data_prep/type_analysis/_paths.py 기준으로 바꾸고, 계산 로직과 출력 형식은 그대로 두었다.
실행: python -m data_prep.type_analysis.run_all  (단계 하나만: python -m data_prep.type_analysis.s01_merge_train)
"""
from data_prep.type_analysis._paths import DATA, MERGED, WORK, INPUTS, sha256_fileobj  # noqa: F401
from pathlib import Path
import csv,json,collections,hashlib
from decimal import Decimal
from datetime import datetime
occ=DATA/'occurrence_split/train.csv';trace=DATA/'traces_split/train.csv'
outdir=MERGED;out=outdir/'train.csv';summary=outdir/'merge_summary.json'
if out.exists() or summary.exists():raise FileExistsError('Output already exists; existing files were not changed')
def digest(p):
 with p.open('rb') as f:return sha256_fileobj(f)
before={str(p):digest(p) for p in [occ,trace]}
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:
  rd=csv.DictReader(f);return rd.fieldnames,list(rd)
of,ors=read(occ);tf,trs=read(trace)
assert of[:3]==['BlockId','Label','Type'] and tf[:3]==['BlockId','Label','Type']
assert len(of)==len(set(of)) and len(tf)==len(set(tf))
oi={r['BlockId']:r for r in ors};ti={r['BlockId']:r for r in trs}
assert len(oi)==len(ors) and len(ti)==len(trs),'Duplicate BlockId'
assert set(oi)==set(ti),'BlockId sets differ'
assert all(r['BlockId'] for r in ors),'Empty BlockId'
columns=of+[c for c in tf if c not in of]
assert len(columns)==35,columns
mismatch=[];type_format_differences=0
for r in ors:
 t=ti[r['BlockId']]
 for c in set(of)&set(tf)-{'BlockId'}:
  if r[c]!=t[c]:
   if c=='Type' and r[c]!='' and t[c]!='' and Decimal(r[c])==Decimal(t[c]):type_format_differences+=1
   else:mismatch.append((r['BlockId'],c))
 counts=collections.Counter(t['Features'].strip('[]').split(','))
 for e in [f'E{i}' for i in range(1,30)]:
  if int(r[e])!=counts[e]:mismatch.append((r['BlockId'],e))
assert not mismatch,('Field/event mismatches',mismatch[:5])
outdir.mkdir(parents=True,exist_ok=True)
with out.open('x',encoding='utf-8-sig',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=columns);wr.writeheader()
 for r in ors:
  t=ti[r['BlockId']];wr.writerow({**r,**{k:t[k] for k in tf if k not in of}})
# Reopen and verify every source value is preserved in the combined output.
with out.open(encoding='utf-8-sig',newline='') as f:
 rd=csv.DictReader(f);assert rd.fieldnames==columns
 n=0
 for n,r in enumerate(rd,1):
  original=ors[n-1];t=ti[r['BlockId']]
  assert all(r[k]==original[k] for k in of)
  assert all(r[k]==t[k] for k in tf if k not in of)
 assert n==len(ors)
assert before=={str(p):digest(p) for p in [occ,trace]},'Source changed during merge'
report={'sources':{'occurrence':str(occ),'traces':str(trace)},'output':str(out),'rows':len(ors),'columns':columns,'join_key':'BlockId','row_order':'occurrence_split/train.csv order','duplicate_block_ids':0,'missing_block_ids':0,'label_type_conflicts':0,'type_numeric_format_differences':type_format_differences,'type_output':'occurrence source text preserved; empty remains empty','all_event_counts_match_trace':True,'all_output_source_fields_verified':True,'source_sha256_unchanged':before,'output_bytes':out.stat().st_size,'labels':dict(collections.Counter(r['Label'] for r in ors)),'blank_types':sum(r['Type']=='' for r in ors),'zero_types':sum(r['Type']!='' and Decimal(r['Type'])==0 for r in ors)}
with summary.open('x',encoding='utf-8') as f:json.dump(report,f,ensure_ascii=False,indent=2)
print(json.dumps(report,ensure_ascii=False))
