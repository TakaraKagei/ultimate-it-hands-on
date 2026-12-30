"""B01-SEC-003-H2 のチェック内容。"""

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
    """正しくログインできる"""
    m = load("safe_app")
    conn = m.create_db()
    m.register(conn, "yamada", "himitsu")
    assert m.login(conn, "yamada", "himitsu") is True
    assert m.login(conn, "yamada", "machigai") is False
    assert m.login(conn, "nobody", "himitsu") is False


def test_2():
    """SQLインジェクションが効かない"""
    m = load("safe_app")
    conn = m.create_db()
    m.register(conn, "yamada", "himitsu")
    assert m.login(conn, "yamada", "' OR '1'='1") is False
    assert m.login(conn, "' OR '1'='1' --", "x") is False
    m.register(conn, "o'brien", "pw")
    assert m.login(conn, "o'brien", "pw") is True, "名前に ' が入っていても登録・ログインできる"


def test_3():
    """パスワードをそのまま保存しない"""
    m = load("safe_app")
    conn = m.create_db()
    m.register(conn, "a", "same-password")
    m.register(conn, "b", "same-password")
    rows = conn.execute("SELECT * FROM users").fetchall()
    for row in rows:
        assert all(v != "same-password" for v in row), "パスワードをそのまま保存してはいけない"
    assert rows[0][2] != rows[1][2], "同じパスワードでも、ソルトが違えばハッシュは違う"


def test_4():
    """コードに秘密を書かない"""
    text = (TARGET / "safe_app.py").read_text(encoding="utf-8")
    assert "admin1234" not in text and "mail-demo-key" not in text, "秘密情報をコードに書かない"
    assert 'f"SELECT' not in text and 'f"INSERT' not in text, "SQL を f文字列で組み立てない"
