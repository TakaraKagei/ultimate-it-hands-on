"""B01-MAP-001-H2 のチェック内容。"""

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
    """キューは先に入れたものが先に出る"""
    m = load("queue_cache")
    q = m.Queue()
    for x in "abc":
        q.put(x)
    assert [q.get(), q.get(), q.get(), q.get()] == ["a", "b", "c", None]


def test_2():
    """キャッシュは同じ質問にすぐ答える"""
    m = load("queue_cache")
    calls = []
    c = m.LRUCache(2)
    f = lambda k: calls.append(k) or k * 2
    assert c.get(1, f) == 2 and c.get(1, f) == 2
    assert calls == [1], "2回目は計算しない"
    assert (c.hits, c.misses) == (1, 1)


def test_3():
    """いちばん長く使っていないものを捨てる"""
    m = load("queue_cache")
    c = m.LRUCache(2)
    f = lambda k: k
    for k in ["A", "B", "A", "C"]:
        c.get(k, f)
    assert list(c.data) == ["A", "C"], "B がいちばん長く使われていない"
