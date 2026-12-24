"""블록별 로그 기록 순서(RecordedLogs)를 붙인 전체·Type 블록 표를 만든다.

원본: 2026-12-15 Codex 작업 폴더의 HDFS_merged_train_review_20261215/export_all_block_records.py 를 저장소로 옮긴 것.
경로만 data_prep/type_analysis/_paths.py 기준으로 바꾸고, 계산 로직과 출력 형식은 그대로 두었다.
실행: python -m data_prep.type_analysis.run_all  (단계 하나만: python -m data_prep.type_analysis.s04_export_block_records)
"""
from data_prep.type_analysis._paths import DATA, MERGED, WORK, INPUTS, sha256_fileobj  # noqa: F401
from pathlib import Path
import csv,hashlib,json
base=MERGED;src=base/'train.csv'
full=base/'train_block_log_records.csv';typed=base/'type_block_log_records.csv'
for p in [full,typed]:
 if p.exists():raise FileExistsError(str(p))
names={'E1':'이미 존재하는 블록 추가','E2':'블록 검증 성공','E3':'대상에게 블록 제공','E4':'블록 제공 중 예외','E5':'블록 수신 진행','E6':'블록 수신 완료(src·dest·size)','E7':'블록 쓰기 예외','E8':'응답 처리기 중단','E9':'블록 수신 완료(size·from)','E10':'응답 처리기 예외','E11':'응답 처리기 종료','E12':'미러 쓰기 중 예외','E13':'빈 패킷 수신','E14':'블록 수신 중 예외','E15':'블록·메타 파일 오프셋 변경','E16':'블록 전송 완료','E17':'블록 전송 실패','E18':'블록 전송 스레드 시작','E19':'블록 재오픈','E20':'삭제 중 블록정보를 찾지 못함','E21':'블록 파일 삭제','E22':'블록 할당','E23':'삭제 대상 집합에 추가','E24':'파일 없는 블록을 복제 목록에서 제거','E25':'블록 복제 요청','E26':'저장 블록 등록·블록 맵 갱신','E27':'중복 저장 요청','E28':'파일에 속하지 않는 블록의 저장 요청','E29':'복제 대기 시간 초과'}
with src.open('rb') as f:sha=sha256_fileobj(f)
n=0;k=0;event_count=0
with src.open(encoding='utf-8-sig',newline='') as f,full.open('x',encoding='utf-8-sig',newline='') as g,typed.open('x',encoding='utf-8-sig',newline='') as h:
 rd=csv.DictReader(f);original=rd.fieldnames
 # Sequence first; block registration values immediately after it.
 cols=['RecordedLogs','Features','BlockId','Label','Type']+[c for c in original if c not in ['Features','BlockId','Label','Type']]
 fw=csv.DictWriter(g,fieldnames=cols);tw=csv.DictWriter(h,fieldnames=cols);fw.writeheader();tw.writeheader()
 for r in rd:
  seq=r['Features'].strip('[]').split(',');event_count+=len(seq)
  text=' → '.join(f'{i}. {e} {names[e]}' for i,e in enumerate(seq,1))
  out={'RecordedLogs':text,**r};fw.writerow(out);n+=1
  if r['Type']!='':tw.writerow(out);k+=1
with src.open(encoding='utf-8-sig',newline='') as f,full.open(encoding='utf-8-sig',newline='') as g:
 for a,b in zip(csv.DictReader(f),csv.DictReader(g),strict=True):
  assert all(a[x]==b[x] for x in original)
  seq=a['Features'].strip('[]').split(',')
  assert b['RecordedLogs']==' → '.join(f'{i}. {e} {names[e]}' for i,e in enumerate(seq,1))
with src.open('rb') as f:assert sha==sha256_fileobj(f)
assert n==120000 and k==5858
print(json.dumps({'all_blocks':n,'typed_blocks':k,'all_individual_event_records':event_count,'all_path':str(full),'typed_path':str(typed),'source_unchanged':True},ensure_ascii=False))
