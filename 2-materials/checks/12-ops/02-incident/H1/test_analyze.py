"""B01-OPS-002-H1 のチェック内容。"""

import importlib.util
import os
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
LOG = TARGET / "logs" / "access.log"

SMALL = [
    {"time": "t1", "method": "GET", "path": "/", "status": 200, "ms": 10},
    {"time": "t2", "method": "GET", "path": "/", "status": 503, "ms": 40},
    {"time": "t3", "method": "GET", "path": "/", "status": 404, "ms": 20},
    {"time": "t4", "method": "GET", "path": "/", "status": 500, "ms": 31},
]


def load():
    spec = importlib.util.spec_from_file_location("analyze", TARGET / "analyze.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_1():
    """エラー率"""
    m = load()
    assert m.error_rate(SMALL) == 50.0, f"4件中2件が500以上なので50.0のはずですが、{m.error_rate(SMALL)} でした（404はサーバーのエラーではありません）"
    assert m.error_rate(m.load(LOG)) == 13.2, "access.log のエラー率は13.2のはずです"


def test_2():
    """平均応答時間"""
    m = load()
    assert m.average_ms(SMALL) == 25, f"(10+40+20+31)/4 = 25.25 なので25のはずですが、{m.average_ms(SMALL)} でした"


def test_3():
    """最初のエラー"""
    m = load()
    assert m.first_error_time(SMALL) == "t2", "最初の500以上は t2 のはずです"
    assert m.first_error_time(SMALL[:1]) is None, "エラーがないときは None を返そう"
    assert m.first_error_time(m.load(LOG)) == "2026-12-21T10:12:34", "access.log の最初のエラーの時刻が違います"
