"""B01-DATA-002-H1 のチェック内容。"""

import importlib.util
import os
import tempfile
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
DATA = TARGET / "data" / "sales.csv"


def load():
    spec = importlib.util.spec_from_file_location("clean", TARGET / "clean.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def cleaned():
    m = load()
    return m, m.clean_rows(m.read_rows(DATA))


def test_1():
    """不正な個数の行を除く"""
    _, rows = cleaned()
    assert all(isinstance(r["quantity"], int) and r["quantity"] >= 1 for r in rows), "個数が空・文字・0以下の行が残っています"


def test_2():
    """重複を除く"""
    _, rows = cleaned()
    tea = [r for r in rows if r["date"] == "2026-12-02" and r["product"] == "お茶"]
    assert len(tea) == 1, f"12/02 大阪店のお茶の行が {len(tea)} 行あります。同じ内容の2行目は除こう"
    assert len(rows) == 8, f"整えた後は8行になるはずですが、{len(rows)} 行でした"


def test_3():
    """カテゴリーの空白を取る"""
    _, rows = cleaned()
    assert {r["category"] for r in rows} == {"果物", "飲み物"}, "カテゴリーに余分な空白が残っています"


def test_4():
    """集計と書き出し"""
    m, rows = cleaned()
    totals = m.summarize(rows)
    assert totals == {"果物": 2200, "飲み物": 800}, f"集計結果が違います：{totals}"
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "summary.csv"
        m.write_summary(totals, out)
        lines = out.read_text(encoding="utf-8").splitlines()
    assert lines == ["category,sales", "果物,2200", "飲み物,800"], f"書き出したCSVが違います：{lines}"
