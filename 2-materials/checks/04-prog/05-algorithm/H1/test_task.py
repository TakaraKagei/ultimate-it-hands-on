"""B01-PROG-005-H1 のチェック内容。"""

import importlib.util
import os
import threading
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
TASK = TARGET / "task.py"
NUMBERS = list(range(1, 1001))


def load():
    spec = importlib.util.spec_from_file_location("task", TASK)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def call_with_timeout(f, *args):
    result = {}

    def run():
        try:
            result["value"] = f(*args)
        except Exception as error:
            result["error"] = error

    t = threading.Thread(target=run, daemon=True)
    t.start()
    t.join(2)
    if t.is_alive():
        raise AssertionError("2秒たっても終わりません。範囲（low か high）が変わらず、無限ループになっていないか確認しよう")
    if "error" in result:
        raise result["error"]
    return result["value"]


def test_1():
    """ファイルを読み込める"""
    try:
        load()
    except SyntaxError as e:
        raise AssertionError(f"task.py に書き方の誤りがあります（{e.lineno}行目）。____ が残っていないか確認しよう")


def test_2():
    """見つかる"""
    f = load().binary_search
    for target in [1, 500, 1000, 737]:
        pos, _ = call_with_timeout(f, NUMBERS, target)
        assert pos == target - 1, f"{target} の位置は {target - 1} のはずですが、{pos} が返りました"


def test_3():
    """見つからない"""
    f = load().binary_search
    pos, _ = call_with_timeout(f, NUMBERS, 2000)
    assert pos == -1, "リストにない数を探したときは -1 を返すはずです"


def test_4():
    """少ない回数で見つかる"""
    f = load().binary_search
    worst = max(call_with_timeout(f, NUMBERS, t)[1] for t in NUMBERS)
    assert worst <= 10, f"1000個から探すとき、二分探索なら10回以内で終わるはずですが、最大 {worst} 回かかりました"
