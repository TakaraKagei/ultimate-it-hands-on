"""B01-CLOUD-002-H2 のチェック内容。"""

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


def test_1():
    """保存して取り出す"""
    m = load("services")
    s = m.ObjectStorage(tempfile.mkdtemp())
    s.put("a/b.txt", "こんにちは")
    assert s.get("a/b.txt") == "こんにちは"
    s.put("a/b.txt", "上書き")
    assert s.get("a/b.txt") == "上書き", "同じキーなら上書きする"


def test_2():
    """キーの一覧"""
    m = load("services")
    s = m.ObjectStorage(tempfile.mkdtemp())
    for k in ["photos/2.jpg", "docs/x.txt", "photos/1.jpg"]:
        s.put(k, "x")
    assert s.list("photos/") == ["photos/1.jpg", "photos/2.jpg"]
    assert s.list() == ["docs/x.txt", "photos/1.jpg", "photos/2.jpg"]


def test_3():
    """順番に振り分ける"""
    m = load("services")
    lb = m.LoadBalancer(["A", "B", "C"])
    assert [lb.next_server() for _ in range(4)] == ["A", "B", "C", "A"]


def test_4():
    """止まったサーバーを飛ばす"""
    m = load("services")
    lb = m.LoadBalancer(["A", "B", "C"])
    lb.mark_down("B")
    assert [lb.next_server() for _ in range(4)] == ["A", "C", "A", "C"]
    lb.mark_down("A")
    lb.mark_down("C")
    assert lb.next_server() is None, "すべて止まっていれば None"
