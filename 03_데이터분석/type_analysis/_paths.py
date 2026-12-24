"""type_analysis 단계들이 함께 쓰는 경로.

기본값은 저장소의 data/ 와 data/merged_split/ 이다. 다른 곳에 다시 만들어 비교하려면
환경 변수 HDFS_DATA_DIR(입력 분할 파일이 있는 data 폴더)·HDFS_MERGED_DIR(출력 폴더)을 지정하거나
run_all 의 --data-dir·--out-dir 을 쓴다.
"""
from __future__ import annotations

import hashlib
import os
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DATA = Path(os.environ.get("HDFS_DATA_DIR") or REPO / "data")
MERGED = Path(os.environ.get("HDFS_MERGED_DIR") or DATA / "merged_split")
WORK = MERGED / "_work"          # 단계 사이에 넘기는 중간 JSON (groups.json 등)
INPUTS = Path(__file__).resolve().parent / "inputs"


def sha256_fileobj(f) -> str:
    """hashlib.file_digest(f, 'sha256') 대체 (Python 3.10 에서도 동작)."""
    h = hashlib.sha256()
    for chunk in iter(lambda: f.read(1 << 20), b""):
        h.update(chunk)
    return h.hexdigest()


WORK.mkdir(parents=True, exist_ok=True)
