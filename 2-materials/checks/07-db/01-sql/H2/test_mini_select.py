"""B01-DB-001-H2 のチェック内容。"""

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

SETUP = WORKSPACE / "07-db" / "data" / "setup.sql"


def fresh_db(path=":memory:"):
    conn = sqlite3.connect(path)
    conn.executescript(SETUP.read_text(encoding="utf-8"))
    conn.commit()
    return conn


def test_1():
    """条件で残す"""
    m = load("mini_select")
    rows = m.load_table(fresh_db(), "products")
    assert [r["name"] for r in m.where(rows, "category", "果物")] == ["りんご", "バナナ", "みかん"]


def test_2():
    """並べ替える"""
    m = load("mini_select")
    rows = m.load_table(fresh_db(), "products")
    assert [r["price"] for r in m.order_by(rows, "price")] == [80, 100, 120, 150, 200]
    assert [r["price"] for r in m.order_by(rows, "price", desc=True)][0] == 200


def test_3():
    """列を取り出す"""
    m = load("mini_select")
    rows = m.load_table(fresh_db(), "products")
    assert m.select(rows[:2], ["name", "price"]) == [("りんご", 150), ("バナナ", 100)]


def test_4():
    """SQLとPythonが同じ結果"""
    m = load("mini_select")
    conn = fresh_db()
    py = m.select(m.order_by(m.where(m.load_table(conn, "products"), "category", "飲み物"), "price"), ["name", "price"])
    assert py == [("お茶", 120), ("牛乳", 200)]
    try:
        sql = conn.execute(m.SQL).fetchall()
    except Exception as error:
        raise AssertionError(f"SQLがエラーになります → {error}")
    assert sql == py, f"SQL の結果 {sql} が Python の結果 {py} と違います"
