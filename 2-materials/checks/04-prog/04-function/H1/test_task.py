"""B01-PROG-004-H1 のチェック内容。"""

import importlib.util
import os
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
TASK = TARGET / "task.py"


def load():
    spec = importlib.util.spec_from_file_location("task", TASK)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_1():
    """ファイルを読み込める"""
    try:
        load()
    except SyntaxError as e:
        raise AssertionError(f"task.py に書き方の誤りがあります（{e.lineno}行目）。____ が残っていないか確認しよう")


def test_2():
    """税込み価格を返す"""
    f = load().price_with_tax
    assert f(360) == 396, f"price_with_tax(360) は 396 のはずですが、{f(360)!r} が返りました。print ではなく return しているか確認しよう"
    assert f(1000) == 1100, "price_with_tax(1000) は 1100 のはずです"


def test_3():
    """切り捨てと0円"""
    f = load().price_with_tax
    assert f(99) == 108, f"price_with_tax(99) は 108（9.9円の税は9円に切り捨て）のはずですが、{f(99)!r} でした"
    assert f(0) == 0, "price_with_tax(0) は 0 のはずです"


def test_4():
    """マイナスはエラーになる"""
    f = load().price_with_tax
    try:
        f(-100)
    except ValueError:
        return
    raise AssertionError("price_with_tax(-100) で ValueError が起きません。raise を使おう")
