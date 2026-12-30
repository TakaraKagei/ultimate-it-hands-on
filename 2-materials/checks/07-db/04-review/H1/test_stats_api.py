"""B01-DB-004-H1 のチェック内容。"""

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

import json
import tempfile
import threading
import urllib.error
import urllib.request
from http.server import HTTPServer


def start(m):
    path = Path(tempfile.mkdtemp()) / "shop.db"
    fresh_db(str(path)).close()
    m.Handler.db_path = str(path)
    m.Handler.log_message = lambda *args: None
    server = HTTPServer(("127.0.0.1", 0), m.Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_address[1]}"


def get(url):
    try:
        with urllib.request.urlopen(url, timeout=5) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


def test_1():
    """カテゴリごとの売上"""
    m = load("stats_api")
    conn = fresh_db()
    assert conn.execute(m.CATEGORY_SQL).fetchall() == [("果物", 2050), ("飲み物", 440)], \
        "果物：150×3＋100×5＋80×10＋150×2＝2050、飲み物：200×1＋120×2＝440"


def test_2():
    """客ごとの合計"""
    m = load("stats_api")
    conn = fresh_db()
    assert conn.execute(m.CUSTOMER_SQL, (1,)).fetchone() == ("山田", 650)


def test_3():
    """APIで返す"""
    m = load("stats_api")
    base = start(m)
    assert get(base + "/stats/category") == (200, [{"category": "果物", "sales": 2050}, {"category": "飲み物", "sales": 440}])
    assert get(base + "/stats/customer/3") == (200, {"name": "鈴木", "total": 1100})
    assert get(base + "/stats/customer/99")[0] == 404, "いない客は 404"
