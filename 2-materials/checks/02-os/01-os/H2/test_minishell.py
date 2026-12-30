"""B01-OS-001-H2 のチェック内容。"""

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

import shlex as _shlex
import tempfile


def test_1():
    """コマンドを実行して終了コードを返す"""
    m = load("minishell")
    py = _shlex.quote(sys.executable)
    assert m.execute(f"{py} -c 'import sys; sys.exit(3)'") == 3, "プログラムの終了コード（3）を返そう"
    assert m.execute("") == 0, "空の行は何もせず 0"


def test_2():
    """見つからないコマンド"""
    m = load("minishell")
    assert m.execute("no-such-command-xyz") == 127, "見つからないコマンドは 127"


def test_3():
    """cdはシェル自身が移動する"""
    m = load("minishell")
    before = os.getcwd()
    target = os.path.realpath(tempfile.gettempdir())
    try:
        assert m.execute(f"cd {_shlex.quote(target)}") == 0
        assert os.path.realpath(os.getcwd()) == target, "cd のあとは、シェル自身の今いる場所が変わるはず"
    finally:
        os.chdir(before)
