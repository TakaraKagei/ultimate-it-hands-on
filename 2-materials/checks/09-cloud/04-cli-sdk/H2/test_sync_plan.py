"""B01-CLOUD-004-H2 のチェック内容。"""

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

import tempfile


def make_folder(files):
    folder = Path(tempfile.mkdtemp())
    for name, text in files.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return folder


def test_1():
    """フォルダの中身をMD5で一覧にする"""
    m = load("sync_plan")
    folder = make_folder({"a.txt": "hello", "sub/b.txt": "world", ".DS_Store": "x"})
    inv = m.local_inventory(folder)
    assert set(inv) == {"a.txt", "sub/b.txt"}, f"キーが違います：{sorted(inv)}（「.」で始まるファイルは飛ばし、サブフォルダは「/」区切りにします）"
    assert inv["a.txt"] == "5d41402abc4b2a76b9719d911017c592", "MD5（16進数）が違います"


def test_2():
    """アップロードと削除の計画を作る"""
    m = load("sync_plan")
    local = {"a": "1", "b": "2", "c": "3"}
    remote = {"a": "1", "b": "x", "d": "4"}
    plan = m.make_plan(local, remote)
    assert plan["upload"] == ["b", "c"], f"upload が違います：{plan['upload']}"
    assert plan["delete"] == ["d"], f"delete が違います：{plan['delete']}"
    assert plan["same"] == ["a"], f"same が違います：{plan['same']}"


def test_3():
    """同じなら何もしない"""
    m = load("sync_plan")
    plan = m.make_plan({"a": "1"}, {"a": "1"})
    assert plan == {"upload": [], "delete": [], "same": ["a"]}, f"計画が違います：{plan}"


def test_4():
    """用意されたサイトを一覧にできる"""
    m = load("sync_plan")
    inv = m.local_inventory(TARGET / "site")
    assert sorted(inv) == ["about.html", "css/style.css", "index.html"], f"site の一覧が違います：{sorted(inv)}"
