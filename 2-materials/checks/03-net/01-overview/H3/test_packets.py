"""B01-NET-001-H3 のチェック内容。"""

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
    """パケットに分ける"""
    m = load("packets")
    assert m.split_message("abcdefg", 3) == [(0, "abc"), (1, "def"), (2, "g")]


def test_2():
    """組み立て直す"""
    m = load("packets")
    assert m.reassemble([(2, "g"), (0, "abc"), (1, "def")]) == "abcdefg", "番号の順に並べてからつなげよう"


def test_3():
    """なくなったパケットを見つける"""
    m = load("packets")
    assert m.find_missing([(0, "a"), (3, "d"), (1, "b")], 5) == [2, 4]
