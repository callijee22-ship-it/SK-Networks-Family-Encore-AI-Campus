"""Type별 이벤트 간격·경로 통계(_work/inference_pattern_stats.json, type_event_pair_intervals.csv)를 만든다.

원본: 2026-12-15 Codex 작업 폴더의 HDFS_merged_train_review_20261215/compute_inference_patterns.py 를 저장소로 옮긴 것.
경로만 data_prep/type_analysis/_paths.py 기준으로 바꾸고, 계산 로직과 출력 형식은 그대로 두었다.
실행: python -m data_prep.type_analysis.run_all  (단계 하나만: python -m data_prep.type_analysis.s07_inference_patterns)
"""
from data_prep.type_analysis._paths import DATA, MERGED, WORK, INPUTS, sha256_fileobj  # noqa: F401
from pathlib import Path
from collections import defaultdict,Counter
import csv,json,numpy as np
w=WORK
groups=defaultdict(lambda:{'n':0,'vectors':set(),'paths':Counter(),'pairs':defaultdict(list),'E3':Counter(),'E20':Counter(),'bins':Counter(),'lengths':Counter(),'early_delete_gaps':[]})
for rownum,r in enumerate(csv.DictReader((MERGED/'train.csv').open(encoding='utf-8-sig',newline='')),1):
 if r['Type']=='':continue
 t=int(float(r['Type']));g=groups[t];g['n']+=1
 seq=r['Features'].strip('[]').split(',');dt=json.loads(r['TimeInterval']);elapsed=[0]
 for x in dt:elapsed.append(elapsed[-1]+x)
 g['vectors'].add(tuple(int(r[f'E{i}']) for i in range(1,30)))
 compressed=[]
 for e in seq:
  if not compressed or compressed[-1]!=e:compressed.append(e)
 g['paths'][tuple(compressed)]+=1
 for i,gap in enumerate(dt):g['pairs'][(seq[i],seq[i+1])].append(gap)
 g['E3'][r['E3']]+=1;g['E20'][r['E20']]+=1;g['bins'][(rownum-1)//12000]+=1;g['lengths'][len(seq)]+=1
 if t==0 and 'E16' in seq and 'E23' in seq:
  limit=seq.index('E23');first16=seq.index('E16')
  dels=[i for i,e in enumerate(seq) if e=='E21' and first16<i<limit]
  if dels:
   j=dels[0];prev=[i for i,e in enumerate(seq[:j]) if e in ['E6','E16','E26'] and i>=first16]
   if prev:g['early_delete_gaps'].append(elapsed[j]-elapsed[prev[-1]])
summary={};allpairs=[]
for t,g in groups.items():
 ps={}
 for (a,b),xs in g['pairs'].items():
  z={'n':len(xs),'median':float(np.median(xs)),'p10':float(np.percentile(xs,10)),'p90':float(np.percentile(xs,90)),'all_zero':all(x==0 for x in xs)}
  ps[a+'->'+b]=z;allpairs.append({'Type':t,'From':a,'To':b,**z})
 summary[t]={'blocks':g['n'],'unique_vectors':len(g['vectors']),'common_paths':[{'path':' → '.join(k),'blocks':v} for k,v in g['paths'].most_common(2)],'pairs':ps,'E3_distribution':dict(g['E3']),'E20_distribution':dict(g['E20']),'row_bins':dict(g['bins']),'length_distribution':dict(g['lengths'])}
 if g['early_delete_gaps']:
  x=g['early_delete_gaps'];summary[t]['early_delete_from_last_completion']={'n':len(x),'median':float(np.median(x)),'p10':float(np.percentile(x,10)),'p90':float(np.percentile(x,90))}
(w/'inference_pattern_stats.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
with (MERGED/'type_event_pair_intervals.csv').open('x',encoding='utf-8-sig',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=['Type','From','To','n','median','p10','p90','all_zero']);wr.writeheader();wr.writerows(sorted(allpairs,key=lambda r:(r['Type'],r['From'],r['To'])))
for t in [31,3,4,5,21,12,0,1,7,16,9,13,20,22,25,8]:
 g=summary[t];show=['E5->E7','E21->E28','E28->E26','E26->E21','E21->E20','E9->E27','E25->E18','E10->E14']
 print(t,'blocks',g['blocks'],'vectors',g['unique_vectors'],'E3',g['E3_distribution'],'E20',g['E20_distribution'],'length',g['length_distribution'],'pairs',{k:g['pairs'][k] for k in show if k in g['pairs']},'early',g.get('early_delete_from_last_completion'))
