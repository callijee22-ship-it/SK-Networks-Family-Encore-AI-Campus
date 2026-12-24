"""같은 Type 안에서 전체 순서 일치 그룹과 공통 연속 구간을 만든다.

원본: 2026-12-15 Codex 작업 폴더의 HDFS_merged_train_review_20261215/group_type_event_sequences.py 를 저장소로 옮긴 것.
경로만 data_prep/type_analysis/_paths.py 기준으로 바꾸고, 계산 로직과 출력 형식은 그대로 두었다.
실행: python -m data_prep.type_analysis.run_all  (단계 하나만: python -m data_prep.type_analysis.s10_group_type_sequences)
"""
from data_prep.type_analysis._paths import DATA, MERGED, WORK, INPUTS, sha256_fileobj  # noqa: F401
from pathlib import Path
from collections import Counter,defaultdict
import csv,json
base=MERGED;src=base/'type_block_log_records_grouped.csv';work=WORK;work.mkdir(parents=True,exist_ok=True)
groups=defaultdict(lambda:defaultdict(list));fieldnames=None
with src.open(encoding='utf-8-sig',newline='') as f:
 rd=csv.DictReader(f);fieldnames=rd.fieldnames
 for r in rd:groups[r['Type']][tuple(r['Features'].strip('[]').split(','))].append(r)
def lcs(a,b):
 dp=[[0]*(len(b)+1) for _ in range(len(a)+1)]
 for i,x in enumerate(a,1):
  for j,y in enumerate(b,1):dp[i][j]=dp[i-1][j-1]+1 if x==y else max(dp[i-1][j],dp[i][j-1])
 out=[];i=len(a);j=len(b)
 while i and j:
  if a[i-1]==b[j-1]:out.append(a[i-1]);i-=1;j-=1
  elif dp[i-1][j]>=dp[i][j-1]:i-=1
  else:j-=1
 return tuple(reversed(out))
def subseq(a,b):
 i=0
 for x in b:
  if i<len(a) and x==a[i]:i+=1
 return i==len(a)
summary=[];exact=[];members=[];common=[]
for typ in sorted(groups,key=float):
 seqs=groups[typ];n=sum(len(v) for v in seqs.values());ordered=sorted(seqs,key=lambda s:(-len(seqs[s]),int(seqs[s][0]['SourceDataRow'])))
 core=min(seqs,key=lambda s:(len(s),s))
 for seq in sorted(seqs,key=lambda s:(len(s),s)):core=lcs(core,seq)
 assert all(subseq(core,s) for s in seqs)
 cnt=Counter()
 for seq,rs in seqs.items():
  patterns={seq[i:i+k] for k in range(2,min(8,len(seq))+1) for i in range(len(seq)-k+1)}
  for p in patterns:cnt[p]+=len(rs)
 candidates={p:v for p,v in cnt.items() if v>=2 and v/n>=.5}
 redundant=set()
 for p,v in candidates.items():
  for k in range(2,len(p)):
   for j in range(len(p)-k+1):
    q=p[j:j+k]
    if candidates.get(q)==v:redundant.add(q)
 closed=sorted(((p,v) for p,v in candidates.items() if p not in redundant),key=lambda x:(-x[1],-len(x[0]),x[0]))
 top=[]
 for i,(pat,v) in enumerate(closed,1):
  z={'Type':typ,'CommonPatternId':f'T{int(float(typ))}-C{i:03d}','ContiguousSequence':'['+','.join(pat)+']','Blocks':v,'TypeBlocks':n,'SupportPct':round(v/n*100,3)};common.append(z)
  if i<=3:top.append(z)
 for i,seq in enumerate(ordered,1):
  rs=seqs[seq];pid=f'T{int(float(typ))}-P{i:04d}'
  exact.append({'Type':typ,'PatternId':pid,'EventSequence':'['+','.join(seq)+']','Blocks':len(rs),'TypeBlocks':n,'SupportPct':round(len(rs)/n*100,3),'EventCount':len(seq),'BlockIds':' | '.join(r['BlockId'] for r in rs)})
  for r in rs:members.append({'Type':typ,'PatternId':pid,'SourceDataRow':r['SourceDataRow'],'TypeGroupRow':r['TypeGroupRow'],'BlockId':r['BlockId'],'Label':r['Label']})
 summary.append({'Type':typ,'Blocks':n,'ExactGroups':len(seqs),'CommonOrderedSequence':'['+','.join(core)+']','CommonOrderedLength':len(core),'CommonOrderedSupportPct':100.0,'ContiguousPatterns50Pct':len(closed),'TopContiguousPatterns':top})
def write(name,rows):
 with (base/name).open('x',encoding='utf-8-sig',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
write('type_exact_sequence_groups.csv',exact);write('type_sequence_group_members.csv',members);write('type_common_contiguous_sequences.csv',common)
write('type_common_order_summary.csv',[{k:v for k,v in r.items() if k!='TopContiguousPatterns'} for r in summary])
assert len(members)==5858 and len({r['BlockId'] for r in members})==5858
assert sum(r['Blocks'] for r in exact)==5858
obj={'source':str(src),'type_summaries':summary,'exact_groups':exact,'common_contiguous_patterns':common,'blocks':5858,'exact_group_count':len(exact)}
(work/'groups.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8')
print('TOTAL',len(exact),'CONTIGUOUS',len(common))
for r in summary:print(r['Type'],r['Blocks'],'exact',r['ExactGroups'],'common_order',r['CommonOrderedSequence'],'top_contig',[(x['ContiguousSequence'],x['Blocks']) for x in r['TopContiguousPatterns']])
