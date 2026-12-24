"""Type별 공통 부분 순서를 다시 계산하고 공통 구간에 BlockIds 를 채운다(s10 출력 일부를 덮어씀).

원본: 2026-12-15 Codex 작업 폴더의 HDFS_merged_train_review_20261215/complete_type_sequence_groups.py 를 저장소로 옮긴 것.
경로만 data_prep/type_analysis/_paths.py 기준으로 바꾸고, 계산 로직과 출력 형식은 그대로 두었다.
실행: python -m data_prep.type_analysis.run_all  (단계 하나만: python -m data_prep.type_analysis.s11_complete_type_sequences)
"""
from data_prep.type_analysis._paths import DATA, MERGED, WORK, INPUTS, sha256_fileobj  # noqa: F401
from pathlib import Path
from collections import defaultdict
from bisect import bisect_left
import csv,json
base=MERGED;w=WORK
a=json.loads((w/'groups.json').read_text(encoding='utf-8'))
bytype=defaultdict(list)
for e in a['exact_groups']:bytype[e['Type']].append(e)
def common_order(seqs,beam=64):
 if len(seqs)==1:return seqs[0]
 alphabet=set.intersection(*[set(s) for s in seqs]);indexes=[]
 for seq in seqs:
  ix=defaultdict(list)
  for i,e in enumerate(seq):ix[e].append(i)
  indexes.append(ix)
 states={(0,)*len(seqs):()};best=()
 for depth in range(min(map(len,seqs))):
  nxt={}
  for positions,p in states.items():
   for e in sorted(alphabet):
    np=[]
    for k,start in enumerate(positions):
     xs=indexes[k][e];j=bisect_left(xs,start)
     if j==len(xs):break
     np.append(xs[j]+1)
    else:
     key=tuple(np);candidate=p+(e,)
     if key not in nxt or candidate<nxt[key]:nxt[key]=candidate
  if not nxt:break
  states=dict(sorted(nxt.items(),key=lambda z:(sum(z[0]),max(z[0]),z[1]))[:beam]);best=min(states.values())
 return best
for s in a['type_summaries']:
 es=bytype[s['Type']];seqs=[tuple(e['EventSequence'].strip('[]').split(',')) for e in es]
 core=common_order(seqs);s['CommonOrderedSequence']='['+','.join(core)+']';s['CommonOrderedLength']=len(core)
 for seq in seqs:
  it=iter(seq);assert all(any(x==v for x in it) for v in core)
for c in a['common_contiguous_patterns']:
 p=tuple(c['ContiguousSequence'].strip('[]').split(','));members=[]
 for e in bytype[c['Type']]:
  seq=tuple(e['EventSequence'].strip('[]').split(','))
  if any(seq[i:i+len(p)]==p for i in range(len(seq)-len(p)+1)):members.extend(e['BlockIds'].split(' | '))
 assert len(members)==c['Blocks'];c['BlockIds']=' | '.join(members)
with (base/'type_common_contiguous_sequences.csv').open('w',encoding='utf-8-sig',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=list(a['common_contiguous_patterns'][0]));wr.writeheader();wr.writerows(a['common_contiguous_patterns'])
with (base/'type_common_order_summary.csv').open('w',encoding='utf-8-sig',newline='') as f:
 rs=[{k:v for k,v in r.items() if k!='TopContiguousPatterns'} for r in a['type_summaries']];wr=csv.DictWriter(f,fieldnames=list(rs[0]));wr.writeheader();wr.writerows(rs)
(w/'groups.json').write_text(json.dumps(a,ensure_ascii=False,indent=2),encoding='utf-8')
print('COMMON_ORDER_31',next(x['CommonOrderedSequence'] for x in a['type_summaries'] if x['Type']=='31.0'))
print('common_pattern_rows',len(a['common_contiguous_patterns']),'memberships',sum(x['Blocks'] for x in a['common_contiguous_patterns']))
