"""B01-DATA-001-H2 のチェック内容。"""

import importlib.util
import os
import sys
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）


def load(name):
    sys.path.insert(0, str(TARGET))
    try:
        spec = importlib.util.spec_from_file_location(name, TARGET / f"{name}.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    finally:
        sys.path.remove(str(TARGET))

LINES = [
    "2026-12-21T10:00:01 GET / 200 10ms",
    "2026-12-21T10:00:02 GET / 500 10ms",
    "2026-12-21T10:01:01 GET / 500 10ms",
    "2026-12-21T10:01:02 GET / 503 10ms",
    "2026-12-21T10:01:03 GET / 500 10ms",
    "2026-12-21T10:01:04 GET / 500 10ms",
    "2026-12-21T10:02:00 GET / 200 10ms",
]


def test_1():
    """バッチで集計する"""
    m = load("batch_stream")
    assert m.batch_errors_per_minute(LINES) == {"10:00": 1, "10:01": 4, "10:02": 0}


def test_2():
    """ストリームですぐ知らせる"""
    m = load("batch_stream")
    d = m.StreamDetector(limit=3)
    results = [d.add(line) for line in LINES]
    assert results[4] == "⚠ 10:01 にエラーが3件", "3件目が届いた瞬間（5行目）に知らせる"
    assert [i for i, r in enumerate(results) if r] == [4], "知らせるのは1回だけ"


def test_3():
    """分が変わったら数え直す"""
    m = load("batch_stream")
    d = m.StreamDetector(limit=2)
    lines = ["2026-12-21T10:00:59 GET / 500 1ms", "2026-12-21T10:01:00 GET / 500 1ms"]
    assert [d.add(x) for x in lines] == [None, None], "別の分のエラーは合わせない"
