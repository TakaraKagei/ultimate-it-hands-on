"""B01-DATA-002-H2 のチェック内容。"""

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

import sqlite3

ROWS = [
    {"date": "2026-12-01", "store": "東京店", "product": "りんご", "category": "果物", "quantity": 3, "price": 150},
    {"date": "2026-12-01", "store": "大阪店", "product": "お茶", "category": "飲み物", "quantity": 2, "price": 120},
    {"date": "2026-12-02", "store": "大阪店", "product": "バナナ", "category": "果物", "quantity": 10, "price": 100},
]


def test_1():
    """読み込む"""
    m = load("load_db")
    conn = sqlite3.connect(":memory:")
    assert m.load(ROWS, conn) == 3
    assert conn.execute("SELECT COUNT(*) FROM sales").fetchone()[0] == 3
    assert m.load(ROWS, conn) == 3, "2回実行しても、データが2倍にならない"
    assert conn.execute("SELECT COUNT(*) FROM sales").fetchone()[0] == 3


def test_2():
    """店ごとに集計する"""
    m = load("load_db")
    conn = sqlite3.connect(":memory:")
    m.load(ROWS, conn)
    assert m.sales_by_store(conn) == [("大阪店", 1240), ("東京店", 450)], "多い順に並べよう"
