"""B01-COMP-002-H2 のチェック内容。"""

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

import inspect


def test_1():
    """10進数から2進数"""
    m = load("binary")
    assert "bin(" not in inspect.getsource(m.to_binary), "bin() を使わずに書こう"
    assert m.to_binary(10) == "1010", "10 は 2進数で 1010"
    assert m.to_binary(0) == "0", "0 は 0"
    assert m.to_binary(255) == "11111111", "255 は 11111111"


def test_2():
    """2進数から10進数"""
    m = load("binary")
    assert "int(text" not in inspect.getsource(m.from_binary).replace(" ", ""), "int(…, 2) を使わずに書こう"
    assert m.from_binary("1101") == 13, "1101 は 8+4+0+1=13"
    assert m.from_binary("11111111") == 255, "11111111 は 255"


def test_3():
    """桁あふれ"""
    m = load("binary")
    assert m.add_8bit(100, 50) == (150, False), "100+50=150 は8ビットに入る"
    assert m.add_8bit(200, 100) == (44, True), "200+100=300 は256以上なので、300-256=44 になり、あふれる"
