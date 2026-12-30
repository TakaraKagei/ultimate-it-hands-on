"""B01-COMP-003-H2 のチェック内容。"""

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
    """1文字のバイト数"""
    m = load("utf8")
    for ch, n in [("A", 1), ("é", 2), ("あ", 3), ("😀", 4)]:
        assert m.utf8_length(ch) == n, f"「{ch}」は UTF-8 で {n} バイト"


def test_2():
    """境目"""
    m = load("utf8")
    for ch in ["\x7f", "\x80", "\u07ff", "\u0800", "\uffff", "\U00010000"]:
        assert m.utf8_length(ch) == len(ch.encode("utf-8")), f"U+{ord(ch):04X} のバイト数が違います。境目の数を確かめよう"


def test_3():
    """文字列全体"""
    m = load("utf8")
    assert m.count_bytes("Hello、世界") == 14, "Hello（5）＋、世界（3×3=9）＝14バイト"
