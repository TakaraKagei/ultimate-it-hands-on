"""B01-DB-002-H1 のチェック内容。毎回、最初の状態のデータベースをメモリ上に作って試す。"""

import importlib.util
import os
import sqlite3
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
SETUP = WORKSPACE / "07-db" / "data" / "setup.sql"


def load():
    spec = importlib.util.spec_from_file_location("queries", TARGET / "queries.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fresh_db():
    conn = sqlite3.connect(":memory:")
    conn.executescript(SETUP.read_text(encoding="utf-8"))
    return conn


def run(sql):
    conn = fresh_db()
    try:
        return conn, conn.execute(sql).fetchall()
    except sqlite3.Error as error:
        raise AssertionError(f"SQLがエラーになります → {error}")


def test_1():
    """100円以上の商品を高い順に"""
    _, rows = run(load().Q1)
    expected = [("牛乳", 200), ("りんご", 150), ("お茶", 120), ("バナナ", 100)]
    assert rows == expected, f"結果が違います。\n     期待：{expected}\n     実際：{rows}\n     100円ちょうど（バナナ）も含むか、並び順（DESC）を確認しよう"


def test_2():
    """JOINで注文の一覧"""
    _, rows = run(load().Q2)
    expected = [("山田", "りんご", 3), ("山田", "牛乳", 1), ("佐藤", "バナナ", 5),
                ("鈴木", "みかん", 10), ("鈴木", "りんご", 2), ("佐藤", "お茶", 2)]
    assert rows == expected, f"結果が違います。\n     期待：{expected}\n     実際：{rows}"


def test_3():
    """みかんだけ値段を変える"""
    conn, _ = run(load().Q3)
    prices = dict(conn.execute("SELECT name, price FROM products"))
    assert prices["みかん"] == 90, f"みかんの値段が90円になっていません（{prices['みかん']}円）"
    others = {k: v for k, v in prices.items() if k != "みかん"}
    assert others == {"りんご": 150, "バナナ": 100, "牛乳": 200, "お茶": 120}, f"みかん以外の値段も変わっています：{others}。WHERE を付けよう"
