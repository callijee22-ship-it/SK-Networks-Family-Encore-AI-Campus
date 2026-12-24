"""merged_split 생성 단계를 순서대로 실행한다.

    python -m data_prep.type_analysis.run_all                       # data/merged_split 에 생성
    python -m data_prep.type_analysis.run_all --out-dir tmp/merged_rerun
    python -m data_prep.type_analysis.run_all --from s06             # s06 부터 다시

대부분의 단계는 이미 있는 출력 파일을 덮어쓰지 않고 멈춘다(FileExistsError).
다시 만들 때는 빈 출력 폴더를 지정하거나 해당 파일을 먼저 치운다.
입력: <data-dir>/occurrence_split/train.csv, <data-dir>/traces_split/train.csv (data_prep.split 결과)
"""
from __future__ import annotations

import argparse
import os
import runpy
import time

STEPS = (
    "s01_merge_train",
    "s02_label_type_blocks",
    "s03_export_review_labels",
    "s04_export_block_records",
    "s05_group_by_type",
    "s06_analyze_sequences",
    "s07_inference_patterns",
    "s08_inference_framework",
    "s09_sequence_first_report",
    "s10_group_type_sequences",
    "s11_complete_type_sequences",
    "s12_prepare_log_explanations",
    "s13_common_log_explanations",
    "s14_short_log_names",
)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-dir", help="입력 분할 파일이 있는 data 폴더 (기본: 저장소 data/)")
    ap.add_argument("--out-dir", help="출력 폴더 (기본: <data-dir>/merged_split)")
    ap.add_argument("--from", dest="start", default="s01", help="시작 단계 접두어 (예: s06)")
    ap.add_argument("--to", dest="stop", default="s14", help="마지막 단계 접두어 (예: s05)")
    a = ap.parse_args()
    # _paths 를 처음 import 하기 전에 정해야 모든 단계가 같은 경로를 쓴다.
    if a.data_dir:
        os.environ["HDFS_DATA_DIR"] = os.path.abspath(a.data_dir)
    if a.out_dir:
        os.environ["HDFS_MERGED_DIR"] = os.path.abspath(a.out_dir)
    from data_prep.type_analysis import _paths
    print(f"data={_paths.DATA}\nout={_paths.MERGED}", flush=True)
    for step in STEPS:
        if not (a.start <= step[:3] <= a.stop):
            continue
        t = time.time()
        print(f"\n== {step}", flush=True)
        runpy.run_module(f"data_prep.type_analysis.{step}", run_name="__main__")
        print(f"-- {step} {time.time() - t:.1f}s", flush=True)


if __name__ == "__main__":
    main()
