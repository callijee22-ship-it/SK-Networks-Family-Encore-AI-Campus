"""Type별 공통 로그 순서와 해설(type_common_logs_explained.md 등)을 만든다.

원본: 2026-12-15 Codex 작업 폴더의 HDFS_merged_train_review_20261215/build_common_log_explanations.py 를 저장소로 옮긴 것.
경로만 data_prep/type_analysis/_paths.py 기준으로 바꾸고, 계산 로직과 출력 형식은 그대로 두었다.
파생 PDF·미리보기 PNG 생성 부분은 빼고, 저장소에 남는 CSV·MD·JSON 출력만 만든다.
실행: python -m data_prep.type_analysis.run_all  (단계 하나만: python -m data_prep.type_analysis.s13_common_log_explanations)
"""
from data_prep.type_analysis._paths import DATA, MERGED, WORK, INPUTS, sha256_fileobj  # noqa: F401
from pathlib import Path
from datetime import datetime
from xml.sax.saxutils import escape
import json,csv
base=MERGED;work=WORK;data=json.loads((work/'common_log_explanation_data.json').read_text(encoding='utf-8'));groups=json.loads((work/'groups.json').read_text(encoding='utf-8'))
meaning={'E1':('이미 있는 블록 추가','이미 존재하는 블록을 추가한다는 기록.'),'E2':('블록 검증 성공','해당 시점의 블록 검증에 성공했다는 기록.'),'E3':('블록 제공','대상에게 블록 데이터를 제공했다는 기록.'),'E4':('제공 중 예외','블록을 제공하는 과정에서 예외가 발생했다는 기록.'),'E5':('블록 수신 진행','출발지에서 목적지로 블록을 수신하는 중이라는 기록.'),'E6':('블록 수신 완료','출발지·목적지·크기를 포함한 수신 완료 기록.'),'E7':('블록 쓰기 예외','writeBlock 처리 중 예외가 발생했다는 기록.'),'E8':('응답 처리기 중단','PacketResponder가 인터럽트됐다는 기록.'),'E9':('블록 수신 완료','블록 크기와 출발지가 포함된 수신 완료 기록.'),'E10':('응답 처리기 예외','PacketResponder에서 예외가 발생했다는 기록.'),'E11':('응답 처리기 종료','PacketResponder가 종료되는 기록. 수신 성공 여부는 별도 기록으로 확인.'),'E12':('미러 쓰기 예외','다음 복제 대상에 블록을 쓰는 중 예외가 발생했다는 기록.'),'E13':('빈 패킷 수신','해당 블록에 대한 빈 패킷을 수신했다는 기록.'),'E14':('블록 수신 예외','receiveBlock 처리 중 예외가 발생했다는 기록.'),'E15':('파일 오프셋 변경','블록 파일과 메타데이터 파일의 처리 위치를 변경하는 기록.'),'E16':('블록 전송 완료','대상에게 블록을 전송했다는 기록.'),'E17':('블록 전송 실패','대상으로 블록을 전송하지 못했다는 기록.'),'E18':('전송 스레드 시작','블록을 대상에게 전송할 스레드를 시작하는 기록.'),'E19':('블록 재오픈','해당 블록을 다시 여는 기록.'),'E20':('삭제 중 블록정보 없음','삭제할 블록의 BlockInfo를 volumeMap에서 찾지 못했다는 기록.'),'E21':('블록 파일 삭제','해당 블록의 파일을 삭제하는 기록.'),'E22':('블록 할당','NameNode의 블록 할당 기록.'),'E23':('삭제 대상 등록','블록을 해당 노드의 삭제 대상 집합 invalidSet에 추가한 기록.'),'E24':('복제 목록에서 제거','어떤 파일에도 속하지 않는 블록을 복제 필요 목록에서 제거한 기록.'),'E25':('복제 요청','지정 노드에 다른 대상 노드로 블록을 복제하도록 요청한 기록.'),'E26':('저장 블록 등록','저장된 블록 정보를 등록하고 blockMap을 갱신한 기록.'),'E27':('중복 저장 요청','이미 등록된 블록에 대한 중복 addStoredBlock 요청 기록.'),'E28':('파일 무소속 저장 요청','저장 등록 요청의 블록이 어떤 파일에도 속하지 않는다는 기록.'),'E29':('복제 대기 시간 초과','복제 감시기가 해당 블록의 대기 시간 초과를 기록함.')}
summary={s['Type']:s for s in groups['type_summaries']}
md=['# Type별 공통 로그: 순서 기록과 개별 해석','', '기준: 합쳐진 train에서 Type이 있는 5,858개 블록 전체. 원인 가설은 넣지 않았다.','', '## 순서 표기','', '- A는 같은 Type의 모든 블록에서 순서대로 확인된 부분 순서다. 사이에 다른 로그가 있을 수 있다. 모든 공통 이벤트를 한 줄에 넣은 완전 경로라는 뜻은 아니다.','- B는 실제로 바로 이어진 공통 구간이다. 각 구간의 비율을 표시하고 그 안의 로그를 순서대로 해석했다.','- C는 공통으로 나타나지만 위치·반복 횟수가 달라 A에 전부 들어가지 않은 이벤트다. 실제 앞뒤 기록과 함께 설명한다. C의 각 항목은 별도 구간이며 항목끼리 연결한 전체 순서가 아니다.','- 1개 블록인 Type 8·13은 집단 공통 패턴이 아니라 해당 단일 기록으로 표시했다.','- 횟수는 로그 발생 횟수와 구분되는 블록 수다. 화살표 →는 실제 연속, …는 중간 로그가 허용되는 순서다.','']
step_rows=[];context_rows=[]
story=[]
def p(*a,**k):return None  # PDF 문단 자리 (PDF 생성 제외)
def table(*a,**k):return None
def Spacer(*a,**k):return None
def PageBreak(*a,**k):return None
story=[p('Type별 공통 로그: 순서와 개별 해석','t'),p('전체 Type 코드 블록 5,858개 / 16종 / 2026-12-15','s'),p('이 자료는 로그의 뜻을 하나씩 설명한다. 원래 Type 코드의 발생 원인이나 장애 메커니즘은 추론하지 않았다.'),p('순서를 읽는 방법','h'),p('A. 모든 블록에서 유지되는 부분 순서: 사이에 다른 로그가 들어갈 수 있다.\nB. 실제 연속 구간: 화살표 순서대로 바로 이어진 기록이다.\nC. 위치가 달라지는 공통 기록: 실제 앞뒤 로그를 별도 구간으로 보여 준다.'),p('주의','h'),p('공통 이벤트가 있다고 항상 같은 위치에 있는 것은 아니다. 따라서 다른 경로를 섞어 하나의 완전한 실행 순서로 만들지 않았다. Type 8·13은 1개 블록뿐이므로 반복성을 판단하지 않았다.'),p('파일 연결','h'),p('전체 1,733개 순서는 type_exact_sequence_groups.csv, 묶인 블록은 type_sequence_group_members.csv에서 확인할 수 있다. 이 문서는 Type별 공통 구간을 읽기 위한 해석 자료다.','s')]
for r in data:
 typ=r['Type'];n=r['Blocks'];s=summary[typ];story.append(PageBreak());story += [p(f'Type {typ} | {n:,}개 블록','t'),p(f"전체 순서 종류: {s['ExactGroups']:,}개. 아래 설명은 이 Type 내부의 실제 기록을 비교한 결과다.",'s')]
 md += [f'## Type {typ} / {n:,}개 블록','', f"전체 기록 순서는 {s['ExactGroups']}종이다.",'', '### A. 전체 블록에서 확인되는 부분 순서','', ' … '.join(r['Core']),'', '|순서|코드|기록 뜻|','|---:|---|---|']
 label='A. 모든 블록에서 순서대로 확인한 부분' if n>1 else 'A. 단일 블록의 전체 기록 순서'
 story += [p(label,'h'),p('중간에 다른 로그가 있을 수 있다. 아래 행 번호는 추출한 공통 순서 안의 순번이다.','s')]
 rr=[['순서','코드','해석']]
 for i,e in enumerate(r['Core'],1):
  desc=meaning[e][1];rr.append([i,e,desc]);md.append(f'|{i}|{e}|{desc}|');step_rows.append({'Type':typ,'Scope':'all_block_order','PatternId':'A','Step':i,'Event':e,'Meaning':desc,'Blocks':n,'TypeBlocks':n})
 story += [table(rr,[35,40,432]),Spacer(1,9)]
 md += ['', '### B. 실제로 이어진 공통 로그 구간','']
 if r['FocusContiguous']:
  story.append(p('B. 실제 연속 구간과 로그별 해석','h'))
  for j,q in enumerate(r['FocusContiguous'],1):
   seq=q['ContiguousSequence'].strip('[]').split(',');caption=f"구간 B{j}: {' → '.join(seq)} / {q['Blocks']:,}/{n:,}개 ({q['SupportPct']:.1f}%)"
   story.append(p(caption,'s'));md += [caption,'','|순서|코드|해석|','|---:|---|---|'];rr=[['순서','코드','해석']]
   for i,e in enumerate(seq,1):
    desc=meaning[e][1];rr.append([i,e,desc]);md.append(f'|{i}|{e}|{desc}|');step_rows.append({'Type':typ,'Scope':'contiguous','PatternId':q['CommonPatternId'],'Step':i,'Event':e,'Meaning':desc,'Blocks':q['Blocks'],'TypeBlocks':n})
   story += [table(rr,[35,40,432]),Spacer(1,8)];md.append('')
 else:
  note='단일 블록이어서 반복 공통 구간을 별도로 만들지 않았다.' if n==1 else '설정한 조건에 해당하는 연속 구간이 없다.';story.append(p(note,'s'));md.append(note)
 if r['VariablePositions']:
  story += [p('C. 위치·횟수가 달라 별도로 확인한 공통 기록','h'),p('아래 항목들은 각각 별도의 실제 구간이다. 항목들을 이어 붙인 전체 실행 순서로 읽지 않는다. 괄호의 블록 수는 각 구간을 포함한 수이며 서로 겹칠 수 있다.','s')]
  md += ['', '### C. 위치·횟수가 달라지는 공통 기록','', '각 항목은 독립된 실제 구간이며 항목끼리 이어지는 순서라는 뜻이 아니다.','']
  for e,v in r['VariablePositions'].items():
   desc=meaning[e][1];contexts=v['contexts'][:2]
   lead=f"{e} {meaning[e][0]} / {v['PresentBlocks']:,}/{n:,}개 ({v['SupportPct']:.1f}%)";story.append(p(lead,'s'));story.append(p(desc,'s'));md += ['- '+lead,'  '+desc]
   for q in contexts:
    seq=q['Sequence'].strip('[]').split(',');line=' → '.join(f'{x}({meaning[x][0]})' for x in seq)+f" / {q['Blocks']:,}개"
    story.append(p('실제 구간: '+line,'s'));md.append('  - 실제 구간: '+line)
   for q in v['contexts']:context_rows.append({'Type':typ,'FocusEvent':e,'EventMeaning':desc,'ActualContextSequence':q['Sequence'],'Blocks':q['Blocks'],'TypeBlocks':n,'SupportPct':q['SupportPct']})
 md.append('')
(base/'type_common_logs_explained.md').write_text('\n'.join(md)+'\n',encoding='utf-8')
for name,rs in [('type_common_order_steps_explained.csv',step_rows),('type_common_event_positions.csv',context_rows)]:
 with (base/name).open('x',encoding='utf-8-sig',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=list(rs[0]));wr.writeheader();wr.writerows(rs)
print('types',len(data),'explained_steps',len(step_rows),'contexts',len(context_rows))
