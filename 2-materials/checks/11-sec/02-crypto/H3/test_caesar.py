"""B01-SEC-002-H3 のチェック内容。"""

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
    """暗号にする"""
    m = load("caesar")
    assert m.encrypt("abc", 1) == "bcd"
    assert m.encrypt("xyz", 3) == "abc", "z の次は a に戻る"
    assert m.encrypt("hello, world", 0) == "hello, world"
    assert m.encrypt("a b", 1) == "b c", "空白はそのまま"


def test_2():
    """元に戻す"""
    m = load("caesar")
    assert m.decrypt(m.encrypt("attack at dawn", 13), 13) == "attack at dawn"


def test_3():
    """総当たりで破る"""
    m = load("caesar")
    assert m.brute_force(m.encrypt("the password is cat", 11), "password") == (11, "the password is cat")
