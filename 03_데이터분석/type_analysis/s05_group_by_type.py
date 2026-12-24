"""Type 블록 표를 Type 순으로 묶어 type_block_log_records_grouped.csv 와 type_groups/type_N.csv 를 만든다.

원본: 2026-12-15 Codex 작업 폴더의 HDFS_merged_train_review_20261215/create_type_grouped_pdf.py (CSV 부분) 를 저장소로 옮긴 것.
경로만 data_prep/type_analysis/_paths.py 기준으로 바꾸고, 계산 로직과 출력 형식은 그대로 두었다.
파생 PDF·미리보기 PNG 생성 부분은 빼고, 저장소에 남는 CSV·MD·JSON 출력만 만든다.
실행: python -m data_prep.type_analysis.run_all  (단계 하나만: python -m data_prep.type_analysis.s05_group_by_type)
"""
from data_prep.type_analysis._paths import DATA, MERGED, WORK, INPUTS, sha256_fileobj  # noqa: F401
from pathlib import Path
from collections import Counter,defaultdict
from datetime import datetime
import csv,re,json,hashlib
src=MERGED/'type_block_log_records.csv'
with src.open('rb') as f:source_hash=sha256_fileobj(f)
with src.open(encoding='utf-8-sig',newline='') as f:
 rd=csv.DictReader(f);source_fields=rd.fieldnames;source_rows=list(rd)
source_positions={r['BlockId']:i for i,r in enumerate(source_rows,1)}
rows=sorted(source_rows,key=lambda r:float(r['Type']))
group_positions={};group_index=Counter()
for r in rows:
 group_index[r['Type']]+=1;group_positions[r['BlockId']]=group_index[r['Type']]
combined=src.parent/'type_block_log_records_grouped.csv';groupfolder=src.parent/'type_groups'
if combined.exists():raise FileExistsError(str(combined))
groupfolder.mkdir(exist_ok=True)
fields=['SourceDataRow','TypeGroupRow']+source_fields
with combined.open('x',encoding='utf-8-sig',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=fields);wr.writeheader()
 for r in rows:wr.writerow({'SourceDataRow':source_positions[r['BlockId']],'TypeGroupRow':group_positions[r['BlockId']],**r})
for typ in sorted(group_index,key=float):
 p=groupfolder/f'type_{int(float(typ))}.csv'
 with p.open('x',encoding='utf-8-sig',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=fields);wr.writeheader()
  for r in rows:
   if r['Type']==typ:wr.writerow({'SourceDataRow':source_positions[r['BlockId']],'TypeGroupRow':group_positions[r['BlockId']],**r})
with combined.open(encoding='utf-8-sig',newline='') as f:
 for r,joined in zip(rows,csv.DictReader(f),strict=True):assert all(r[k]==joined[k] for k in source_fields)

assert len(rows)==5858
print(json.dumps({'grouped_csv':str(combined),'group_csv_folder':str(groupfolder),'groups':len(group_index)},ensure_ascii=False))
