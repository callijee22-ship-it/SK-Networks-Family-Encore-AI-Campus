# 4차 데이터 분류: merged_split 생성

12/15에 다시 시작한 4차 데이터 분류(분할 → 병합 → Type 블록 라벨 → 순서 분석) 스크립트다.
원래 저장소 밖 작업 폴더에서 만들었던 것을 그대로 옮겼고, 경로만 저장소 기준으로 바꿨다.
결과물은 `data/merged_split/`에 생기며 `data/`는 Git에 올라가지 않는다.

## 순서

```powershell
# 0. 원본을 앞 120,000블록 학습 / 나머지 테스트로 분할 (data_prep/split.py)
python -m data_prep.split --raw data/HDFS_v1/preprocessed/Event_occurrence_matrix.csv --out data/occurrence_split --train-blocks 120000
python -m data_prep.split --raw data/HDFS_v1/preprocessed/Event_traces.csv --out data/traces_split --train-blocks 120000

# 1~14. 병합·라벨·분석 전체
python -m data_prep.type_analysis.run_all
# 다른 폴더에 새로 만들어 비교할 때
python -m data_prep.type_analysis.run_all --out-dir tmp/merged_rerun
```

| 단계 | 만드는 파일 (merged_split/) |
| --- | --- |
| s01 병합 | train.csv, merge_summary.json |
| s02 Type 라벨 | train_labeled.csv, train_type_labeled.csv, type_label_summary.csv, labeling_rules.md, labeling_summary.json |
| s03 검토 대상 | type_label_review.csv |
| s04 로그 기록 표 | train_block_log_records.csv, type_block_log_records.csv |
| s05 Type별 묶음 | type_block_log_records_grouped.csv, type_groups/type_N.csv |
| s06 순서 분석 | sequence_pattern_analysis.csv, sequence_block_index.csv, sequence_registration_differences.csv, type_sequence_analysis.csv, type_event_count_distributions.csv, type_adjacent_event_counts.csv, log_sequence_analysis.md |
| s07 간격 통계 | type_event_pair_intervals.csv, _work/inference_pattern_stats.json |
| s08 원인 가설 틀 | type_inference_summary.csv, type_inference_framework.md |
| s09 순서 우선 추론 | log_sequence_first_type_inference.md, log_sequence_first_events.csv |
| s10~s11 순서 그룹 | type_exact_sequence_groups.csv, type_sequence_group_members.csv, type_common_contiguous_sequences.csv, type_common_order_summary.csv, _work/groups.json |
| s12~s13 공통 로그 해설 | type_common_logs_explained.md, type_common_order_steps_explained.csv, type_common_event_positions.csv |
| s14 짧은 이름 표 | type_common_logs_short_names.md, type_common_log_short_names.csv |

`type_sequence_grouping_guide.md`는 원래 PDF 생성 스크립트(create_type_pattern_group_pdf)가 함께 쓰던 안내 문서라 여기서는 만들지 않는다. 기존 파일은 그대로 둔다.

## 알아 둘 점

- 원본 Label·Type·Features는 바꾸지 않는다. 각 단계가 원본 해시와 행을 다시 확인한다.
- 대부분 단계는 출력 파일이 이미 있으면 덮어쓰지 않고 멈춘다. 다시 만들 때는 빈 폴더를 `--out-dir`로 준다.
- `_work/`에는 단계 사이에 넘기는 중간 JSON이 생긴다.
- `inputs/trace_first_examples.json`은 당시 Type별 대표 기록 16개를 직접 골라 둔 입력이다. 생성 스크립트가 없다.
- PDF 보고서와 미리보기 PNG 생성 부분은 Windows 글꼴·reportlab·pymupdf에 묶여 있어 옮기지 않았다. 저장소에는 CSV·MD·JSON 출력만 남긴다.
- s12는 원본에서 같은 개수(동률)인 구간의 순서가 실행할 때마다 달라지던 부분(set 순회)을 정렬로 고정했다. 그래서 type_common_event_positions.csv 의 행 순서와 두 해설 MD의 동률 예시 구간이 12/15 결과와 다를 수 있다. 내용(행 집합)은 같다.
- s07은 numpy가 필요하다. 나머지는 표준 라이브러리만 쓴다.
- Type 라벨(TypeLabel)은 train에서 관찰한 이름이며 공식 Type 정의가 아니다.
