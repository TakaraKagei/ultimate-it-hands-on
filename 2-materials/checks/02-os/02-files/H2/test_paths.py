"""B01-OS-002-H2 のチェック内容。"""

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

from pathlib import Path as _P

SANDBOX = WORKSPACE / "02-os" / "sandbox"


def test_1():
    """相対パス"""
    m = load("paths")
    assert m.resolve("/home/taro/docs", "report.txt") == "/home/taro/docs/report.txt"
    assert m.resolve("/home/taro/docs", "../music/./a.mp3") == "/home/taro/music/a.mp3", ".. で1つ上に戻ろう"


def test_2():
    """絶対パスと一番上"""
    m = load("paths")
    assert m.resolve("/home/taro", "/etc/hosts") == "/etc/hosts", "/ から始まるパスは cwd を使わない"
    assert m.resolve("/", "../..") == "/", "一番上（/）より上には行けない"


def test_3():
    """ファイルを探す"""
    m = load("paths")
    found = [_P(p).relative_to(SANDBOX).as_posix() for p in m.find_files(str(SANDBOX), ".txt")]
    assert found == ["school/class-a/members.txt", "school/class-b/members.txt"], "下の階層のフォルダの中も探そう"
