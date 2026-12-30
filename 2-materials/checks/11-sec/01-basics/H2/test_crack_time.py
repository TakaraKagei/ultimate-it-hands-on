"""B01-SEC-001-H2 のチェック内容。"""

import importlib.util
import os
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）


def load():
    spec = importlib.util.spec_from_file_location("crack_time", TARGET / "crack_time.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_1():
    """組み合わせの数"""
    m = load()
    assert m.combinations(10, 4) == 10000, "数字4けたは 10×10×10×10 = 10000 通り"
    assert m.combinations(26, 2) == 676, "英小文字2文字は 26×26 = 676 通り"


def test_2():
    """かかる時間"""
    m = load()
    assert m.seconds_to_crack(10, 4) == 10000 / m.GUESSES_PER_SECOND, "組み合わせの数 ÷ 1秒に試せる回数 で求めよう"
    assert round(m.seconds_to_crack(62, 8) / 3600, 1) == 6.1, "英大文字・小文字・数字8文字は、約6.1時間になるはず"
