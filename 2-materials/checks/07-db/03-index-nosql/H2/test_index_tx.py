"""B01-DB-003-H2 のチェック内容。"""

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


ROWS = [{"id": 1, "city": "東京"}, {"id": 2, "city": "大阪"}, {"id": 3, "city": "東京"}]


def test_1():
    """インデックスを作る"""
    m = load("index_tx")
    index = m.build_index(ROWS, "city")
    assert [r["id"] for r in index["東京"]] == [1, 3]
    assert [r["id"] for r in index["大阪"]] == [2]


def test_2():
    """インデックスで探す"""
    m = load("index_tx")
    index = m.build_index(ROWS, "city")
    found, checks = m.search(index, "東京")
    assert [r["id"] for r in found] == [1, 3] and checks == 1
    assert m.search(index, "福岡") == ([], 1), "ないときは空のリスト"


def test_3():
    """振り込みが成功する"""
    m = load("index_tx")
    conn = m.setup_accounts()
    m.transfer(conn, "山田", "佐藤", 300)
    assert m.balances(conn) == {"佐藤": 800, "山田": 700}


def test_4():
    """失敗したら全部取り消す"""
    m = load("index_tx")
    conn = m.setup_accounts()
    try:
        m.transfer(conn, "佐藤", "山田", 5000)
    except ValueError:
        pass
    else:
        raise AssertionError("残高が足りないときは ValueError を起こそう")
    assert m.balances(conn) == {"佐藤": 500, "山田": 1000}, "失敗したら、2つの UPDATE をどちらも取り消そう（with conn:）"
