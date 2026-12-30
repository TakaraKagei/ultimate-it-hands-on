"""B01-AIML-003-H1 のチェック内容。"""

import importlib.util
import os
from collections import Counter
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
HERE = TARGET


def load():
    spec = importlib.util.spec_from_file_location("next_char", TARGET / "next_char.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_1():
    """次の文字を数える"""
    m = load()
    counts = m.count_next("あいあう")
    assert counts == {"あ": Counter({"い": 1, "う": 1}), "い": Counter({"あ": 1})}, f"数え方が違います：{counts}"


def test_2():
    """いちばん来やすい文字"""
    m = load()
    counts = m.count_next("あいあいあう")
    assert m.most_likely_next(counts, "あ") == "い", "「あ」の次は「い」が2回、「う」が1回なので「い」"
    assert m.most_likely_next(counts, "ん") is None, "一度も出てこない文字には None を返そう"


def test_3():
    """文章を作る"""
    m = load()
    counts = m.count_next("あいうえお")
    assert m.generate(counts, "あ", 3) == "あいうえ", "「あ」から3文字つなげると「あいうえ」"
    assert m.generate(counts, "う", 10) == "うえお", "次の文字がなくなったら、そこで止めよう"


def test_4():
    """本物の文章で試す"""
    m = load()
    counts = m.count_next((HERE / "data" / "corpus.txt").read_text(encoding="utf-8"))
    assert m.generate(counts, "機", 10) == "機械学習はデータを受け", "corpus.txt で「機」から10文字つなげた結果が違います"
