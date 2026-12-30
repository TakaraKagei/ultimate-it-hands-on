"""B01-OS-003-H2 のチェック内容。"""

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
    """数字から記号"""
    m = load("perm")
    assert m.to_symbolic("755") == "rwxr-xr-x"
    assert m.to_symbolic("640") == "rw-r-----"
    assert m.to_symbolic("000") == "---------"


def test_2():
    """記号から数字"""
    m = load("perm")
    assert m.to_octal("rw-r--r--") == "644"
    assert m.to_octal("rwx------") == "700"


def test_3():
    """行って戻る"""
    m = load("perm")
    for n in range(512):
        octal = format(n, "03o")
        assert m.to_octal(m.to_symbolic(octal)) == octal, f"{octal} を記号にして戻すと、元に戻るはず"
