"""Type별 공통 로그 순서를 짧은 이름으로 적은 표(type_common_logs_short_names.md 등)를 만든다.

원본: 2026-12-15 Codex 작업 폴더의 HDFS_merged_train_review_20261215/build_short_log_names.py 를 저장소로 옮긴 것.
경로만 data_prep/type_analysis/_paths.py 기준으로 바꾸고, 계산 로직과 출력 형식은 그대로 두었다.
파생 PDF·미리보기 PNG 생성 부분은 빼고, 저장소에 남는 CSV·MD·JSON 출력만 만든다.
실행: python -m data_prep.type_analysis.run_all  (단계 하나만: python -m data_prep.type_analysis.s14_short_log_names)
"""
from data_prep.type_analysis._paths import DATA, MERGED, WORK, INPUTS, sha256_fileobj  # noqa: F401
from pathlib import Path
from datetime import datetime
from xml.sax.saxutils import escape
import json,csv
base=MERGED;work=WORK;data=json.loads((work/'common_log_explanation_data.json').read_text(encoding='utf-8'))
names={'E1':'이미 있는 블록 추가','E2':'블록 검증 성공','E3':'블록 제공','E4':'블록 제공 중 예외','E5':'블록 수신 진행','E6':'블록 수신 완료','E7':'블록 쓰기 예외','E8':'응답 처리기 중단','E9':'블록 수신 완료','E10':'응답 처리기 예외','E11':'응답 처리기 종료','E12':'미러 쓰기 중 예외','E13':'빈 패킷 수신','E14':'블록 수신 중 예외','E15':'파일 오프셋 변경','E16':'블록 전송 완료','E17':'블록 전송 실패','E18':'블록 전송 스레드 시작','E19':'블록 재오픈','E20':'삭제 중 블록정보 없음','E21':'블록 파일 삭제','E22':'블록 할당','E23':'삭제 대상 등록','E24':'파일 없는 블록을 복제 목록에서 제거','E25':'블록 복제 요청','E26':'저장 블록 등록','E27':'중복 저장 요청','E28':'파일 무소속 블록 저장 요청','E29':'복제 대기 시간 초과'}
def named(seq,sep=' → '):return sep.join(f'{e} {names[e]}' for e in seq)
def p(*a,**k):return None  # PDF 문단 자리 (PDF 생성 제외)
def table(*a,**k):return None
def Spacer(*a,**k):return None
def PageBreak(*a,**k):return None
story=[];md=['# Type별 공통 로그 순서: 짧은 이름 표기','', '긴 해설이나 원인 추론 없이 코드와 짧은 로그 이름만 기록한다.','', '→는 실제 연속 기록, …는 사이에 다른 로그가 들어갈 수 있는 공통 부분 순서다.',''];flat=[]
for no,r in enumerate(data):
 if no:story.append(PageBreak())
 typ=r['Type'];n=r['Blocks'];story+=[p(f'Type {typ} | {n:,}개 블록','t')]
 if no==0:story.append(p('코드와 짧은 로그 이름을 기록 순서대로 표시했다. 원인 추론은 없다.','s'))
 title='전체 블록에서 유지되는 부분 순서' if n>1 else '단일 블록의 기록 순서'
 story += [p(title,'h')]
 if n>1:story.append(p('각 행 사이에 다른 로그가 들어갈 수 있다.','s'))
 rr=[['순서','코드','로그 이름']];md += [f'## Type {typ} / {n:,}개 블록','', '### '+title,'','|순서|코드|로그 이름|','|---:|---|---|']
 for i,e in enumerate(r['Core'],1):
  rr.append([i,e,names[e]]);md.append(f'|{i}|{e}|{names[e]}|');flat.append({'Type':typ,'Part':'공통 부분 순서','Pattern':'A','Step':i,'Event':e,'EventName':names[e],'Blocks':n,'TypeBlocks':n})
 story += [table(rr),Spacer(1,7)]
 if r['FocusContiguous']:
  story.append(p('실제로 이어진 공통 구간','h'));md+=['','### 실제로 이어진 공통 구간','']
  for j,q in enumerate(r['FocusContiguous'],1):
   seq=q['ContiguousSequence'].strip('[]').split(',');text=named(seq);caption=f"{q['Blocks']:,}/{n:,}개 ({q['SupportPct']:.1f}%)"
   story += [p(caption,'s'),p(text,'b')];md += ['- '+caption,'  '+text]
   for i,e in enumerate(seq,1):flat.append({'Type':typ,'Part':'공통 연속 구간','Pattern':q['CommonPatternId'],'Step':i,'Event':e,'EventName':names[e],'Blocks':q['Blocks'],'TypeBlocks':n})
 if r['VariablePositions']:
  story += [p('위치가 달라지는 로그의 실제 기록 구간','h'),p('아래는 서로 다른 구간이다. 항목끼리 이어지는 전체 순서가 아니다.','s')];md+=['','### 위치가 달라지는 로그의 실제 기록 구간','', '아래 항목들은 각각 별도의 실제 구간이다.','']
  seen=set()
  for e,v in r['VariablePositions'].items():
   q=v['contexts'][0];seq=q['Sequence'].strip('[]').split(',')
   if q['Sequence'] in seen:continue
   seen.add(q['Sequence']);text=named(seq)+f" / {q['Blocks']:,}개"
   story.append(p(text,'s'));md.append('- '+text)
 md.append('')
(base/'type_common_logs_short_names.md').write_text('\n'.join(md)+'\n',encoding='utf-8')
with (base/'type_common_log_short_names.csv').open('x',encoding='utf-8-sig',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=list(flat[0]));wr.writeheader();wr.writerows(flat)
print('types',len(data),'rows',len(flat))
