"""B01-COMP-001-H2 のチェック内容。"""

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
    """足し算と書き込み"""
    m = load("cpu")
    memory = [2, 3, 0]
    m.run([("LOAD", 0), ("ADD", 1), ("STORE", 2), ("HALT", None)], memory)
    assert memory[2] == 5, "LOAD 0 → ADD 1 → STORE 2 で、memory[2] は 2+3=5 になるはず"


def test_2():
    """ジャンプ"""
    m = load("cpu")
    memory = [0, 7, 0]
    steps = m.run([("LOAD", 0), ("JZ", 3), ("STORE", 1), ("HALT", None)], memory)
    assert memory[1] == 7, "acc が 0 なので JZ で3番へ飛び、STORE は実行されないはず"
    assert steps == 3, "実行される命令は LOAD・JZ・HALT の3つ"


def test_3():
    """1から5までの合計"""
    m = load("cpu")
    memory = [5, 0, 1]
    steps = m.run(m.SUM_PROGRAM, memory)
    assert memory[1] == 15, "1+2+3+4+5=15 になるはず"
    assert steps == 40, "実行した命令の数は40個のはず（1周8個×4周＋最後の1周7個＋HALT）"
