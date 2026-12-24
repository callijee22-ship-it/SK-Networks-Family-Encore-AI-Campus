"""대표 16개 로그 순서에서 시작하는 Type 추론 문서(log_sequence_first_type_inference.md)를 만든다.

원본: 2026-12-15 Codex 작업 폴더의 HDFS_merged_train_review_20261215/build_sequence_first_report.py 를 저장소로 옮긴 것.
경로만 data_prep/type_analysis/_paths.py 기준으로 바꾸고, 계산 로직과 출력 형식은 그대로 두었다.
파생 PDF·미리보기 PNG 생성 부분은 빼고, 저장소에 남는 CSV·MD·JSON 출력만 만든다.
실행: python -m data_prep.type_analysis.run_all  (단계 하나만: python -m data_prep.type_analysis.s09_sequence_first_report)
"""
from data_prep.type_analysis._paths import DATA, MERGED, WORK, INPUTS, sha256_fileobj  # noqa: F401
from pathlib import Path
from collections import defaultdict,Counter
from xml.sax.saxutils import escape
from datetime import datetime
import csv,json,hashlib
w=WORK;base=MERGED;src=base/'train.csv'
with src.open('rb') as f:before=sha256_fileobj(f)
examples=json.loads((INPUTS/'trace_first_examples.json').read_text(encoding='utf-8'))
hyp={str(r['Type']):r for r in json.loads((w/'type_hypothesis_records.json').read_text(encoding='utf-8'))}
names={'E1':'이미 존재하는 블록 추가','E2':'블록 검증 성공','E3':'대상에게 블록 제공','E4':'블록 제공 중 예외','E5':'블록 수신 진행','E6':'출발지·목적지·크기를 포함한 수신 완료','E7':'블록 쓰기 예외','E8':'응답 처리기 중단','E9':'블록 수신 완료','E10':'응답 처리기 예외','E11':'응답 처리기 종료','E12':'미러 쓰기 중 예외','E13':'빈 패킷 수신','E14':'블록 수신 중 예외','E15':'블록·메타 파일 오프셋 변경','E16':'블록 전송 완료','E17':'블록 전송 실패','E18':'블록 전송 스레드 시작','E19':'블록 재오픈','E20':'삭제 중 블록정보를 찾지 못함','E21':'블록 파일 삭제','E22':'블록 할당','E23':'삭제 대상 집합에 추가','E24':'파일 없는 블록을 복제 목록에서 제거','E25':'블록 복제 요청','E26':'저장 블록 등록·블록 맵 갱신','E27':'중복 저장 요청','E28':'파일에 속하지 않는 블록의 저장 요청','E29':'복제 대기 시간 초과'}
selected={v['record']['Features'] for v in examples.values()};registrations=defaultdict(Counter)
for r in csv.DictReader(src.open(encoding='utf-8-sig',newline='')):
 if r['Features'] in selected:registrations[r['Features']][(r['Label'],r['Type'])]+=1
order=[31,3,16,1,7,0,4,5,21,12,9,13,20,22,25,8]
md=['# 로그 기록 순서에서 시작하는 Type 추론','', '기준: data/merged_split/train.csv 전체 120,000개. 별도 30개 목록은 사용하지 않았다.','', '## 읽는 순서','', '실제 블록의 로그 기록을 먼저 읽는다. 그 뒤 블록 ID·원본 Label·Type을 확인하고, 마지막에 원인 가설을 적는다. 발생 시각·시간 간격을 본문 순서의 기준으로 쓰지 않았다.','', '## 대표 기록 선택 방법','', '각 Type에서 전체 Features 문자열이 가장 많이 반복된 실제 시퀀스를 선택했다. 동률이면 파일에서 먼저 나온 것을 선택했다. 동일한 시퀀스가 다른 Type에도 있는지 전체 train에서 다시 대조했다. 대표 한 경로가 Type 전체를 모두 설명한다고 간주하지 않는다.','', 'CSV에는 이벤트 코드가 있으므로 아래 한글은 해당 코드의 템플릿 뜻이다. 원본 HDFS 메시지의 주소·크기·예외 상세가 복원됐다는 뜻은 아니다. 여러 노드의 로그가 한 블록에 모일 수 있어 파일 기록 순서와 단일 요청의 실행 순서는 구분한다.','']
eventrows=[];cards=[]
for no,t in enumerate(order,1):
 x=examples[str(t)];r=x['record'];seq=r['Features'].strip('[]').split(',');h=hyp[str(t)]
 md += [f'## 기록 흐름 {no:02d}','', '### 1. 실제로 기록된 로그 순서','', '|기록 순번|이벤트|기록 내용|','|---:|---|---|']
 for i,e in enumerate(seq,1):
  md.append(f'|{i}|{e}|{names[e]}|');eventrows.append({'Example':no,'EventNo':i,'EventId':e,'EventMeaning':names[e],'BlockId':r['BlockId'],'Label':r['Label'],'Type':r['Type']})
 md += ['', '코드 원문 순서: '+r['Features'],'', '### 2. 이 기록이 남은 블록의 등록값','', f"- BlockId: {r['BlockId']}",f"- merged train 데이터 행: {x['row']} (에디터 줄 번호는 +1)",f"- 원본 Label: {r['Label']}",f"- 원본 Type: {r['Type']}",f"- 동일 Type 안에서 이 전체 순서와 정확히 일치하는 블록: {x['exact_sequence_blocks']}개 / Type 전체 {x['type_blocks']}개",'- 전체 train에서 동일 순서의 등록값: '+', '.join(f'Label={k[0]}, Type={k[1] or "빈 값"}: {n}개' for k,n in registrations[r['Features']].items()),'', '### 3. 이 흐름에서 추론할 수 있는 상황','', '- 상황 후보: '+h['ProposedLabel'],'- 주가설: '+h['MainHypothesis'],'- 대안: '+h['AlternativeHypothesis'],'- 다른 흐름과 구분: '+h['Distinction'],'- 다음 확인: '+h['NextCheck'],'']
 groups=[]
 for i,e in enumerate(seq,1):
  if groups and groups[-1]['event']==e:groups[-1]['last']=i
  else:groups.append({'event':e,'first':i,'last':i})
 # Only consecutive repeated logs are combined; ranges preserve every original position.
 translated=[];codes=[]
 for g in groups:
  n=g['last']-g['first']+1;num=str(g['first']) if n==1 else f"{g['first']}~{g['last']}";mult='' if n==1 else f' ×{n}'
  translated.append(f"[{num}] {g['event']} {names[g['event']]}{mult}");codes.append(g['event']+mult)
 cards.append({'no':no,'r':r,'x':x,'h':h,'translated':'\n'.join(translated),'codepath':' → '.join(codes)})
md += ['## 사용 방법','', '블록을 볼 때 위와 같이 로그 순서를 먼저 적고 실제 등록 Type을 확인한다. 이후 같은 Type의 다른 경로와 다른 Type의 유사 경로를 비교한다. 가설을 앞에 붙여 놓고 모든 로그를 그 가설에 맞추어 읽지 않는다. 원래 Label·Type은 수정하지 않았다.']
(base/'log_sequence_first_type_inference.md').write_text('\n'.join(md)+'\n',encoding='utf-8')
with (base/'log_sequence_first_events.csv').open('w',encoding='utf-8-sig',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=['Example','EventNo','EventId','EventMeaning','BlockId','Label','Type']);wr.writeheader();wr.writerows(eventrows)
assert len(eventrows)==sum(len(c['r']['Features'].strip('[]').split(',')) for c in cards)
with src.open('rb') as f:assert before==sha256_fileobj(f)
print('examples',len(cards),'individual_events',len(eventrows))
print('MD',base/'log_sequence_first_type_inference.md')
