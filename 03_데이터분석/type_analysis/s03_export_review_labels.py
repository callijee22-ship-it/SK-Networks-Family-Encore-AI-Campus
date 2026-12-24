"""대표 라벨 근거가 부족한 블록만 type_label_review.csv 로 뽑는다.

원본: 2026-12-15 Codex 작업 폴더의 HDFS_merged_train_review_20261215/export_review_labels.py 를 저장소로 옮긴 것.
경로만 data_prep/type_analysis/_paths.py 기준으로 바꾸고, 계산 로직과 출력 형식은 그대로 두었다.
실행: python -m data_prep.type_analysis.run_all  (단계 하나만: python -m data_prep.type_analysis.s03_export_review_labels)
"""
from data_prep.type_analysis._paths import DATA, MERGED, WORK, INPUTS, sha256_fileobj  # noqa: F401
from pathlib import Path
import csv
p=MERGED
with (p/'train_type_labeled.csv').open(encoding='utf-8-sig',newline='') as f,(p/'type_label_review.csv').open('w',encoding='utf-8-sig',newline='') as g:
 rd=csv.DictReader(f);wr=csv.DictWriter(g,fieldnames=rd.fieldnames);wr.writeheader();n=0
 for r in rd:
  if r['TypeLabelStatus']=='대표 라벨 근거 부족':wr.writerow(r);n+=1
assert n==6,n
print('review_rows',n)
with (p/'train_type_labeled.csv').open(encoding='utf-8-sig',newline='') as f:
 rd=csv.DictReader(f)
 for i,r in enumerate(rd):
  if i==3:break
  print(r['BlockId'],r['Type'],r['TypeLabel'],r['BlockLabel'],r['TypeLabelStatus'])
