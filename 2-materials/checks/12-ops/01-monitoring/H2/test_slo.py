"""B01-OPS-001-H2 のチェック内容。"""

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

def test_1():
    """1行を読む"""
    m = load("slo")
    assert m.parse("2026-12-21T10:00:08 GET /api/items 200 51ms") == (200, 51)
    assert m.parse("2026-12-21T10:31:02 GET /api/items 500 3012ms") == (500, 3012)


def test_2():
    """可用性"""
    m = load("slo")
    assert m.availability([200, 200, 404, 500]) == 0.75, "404 は利用者側の間違いなので、可用性には数えない"


def test_3():
    """パーセンタイル"""
    m = load("slo")
    values = list(range(1, 101))
    assert m.percentile(values, 95) == 95
    assert m.percentile(values, 50) == 50
    assert m.percentile([10, 20, 30], 95) == 30
