"""B01-PROG-007-H1 のチェック内容。"""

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
    """単語に分ける"""
    m = load("word_stats")
    assert m.split_words("The cat, the DOG!") == ["the", "cat", "the", "dog"]
    assert m.split_words("") == []


def test_2():
    """回数を数える"""
    m = load("word_stats")
    assert m.count_words(["a", "b", "a"]) == {"a": 2, "b": 1}
    assert m.count_words([]) == {}


def test_3():
    """多い順に並べる"""
    m = load("word_stats")
    counts = {"cat": 3, "dog": 2, "ant": 2, "bee": 1}
    assert m.top_words(counts, 3) == [("cat", 3), ("ant", 2), ("dog", 2)], "同じ回数なら、アルファベット順"
    assert m.top_words(counts, 10) == [("cat", 3), ("ant", 2), ("dog", 2), ("bee", 1)]
