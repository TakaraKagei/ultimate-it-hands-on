"""B01-CAP-002-H1 のチェック内容（データベースの層）。"""

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from helpers import load  # noqa: E402


def with_db(test):
    def run():
        db = load("notes_db")
        with tempfile.TemporaryDirectory() as tmp:
            conn = db.connect(Path(tmp) / "test.db")
            try:
                test(db, conn)
            finally:
                conn.close()
    run.__name__ = test.__name__
    run.__doc__ = test.__doc__
    return run


@with_db
def test_1(db, conn):
    """メモを追加する"""
    first = db.add_note(conn, "SQLのJOIN", 30)
    second = db.add_note(conn, "Gitのブランチ", 45)
    assert (first, second) == (1, 2), f"add_note は追加した id を返そう（1件目 {first}、2件目 {second}）"


@with_db
def test_2(db, conn):
    """メモを新しい順に取り出す"""
    db.add_note(conn, "SQLのJOIN", 30)
    db.add_note(conn, "Gitのブランチ", 45)
    notes = db.list_notes(conn)
    assert isinstance(notes, list) and len(notes) == 2, "list_notes はメモのリストを返そう"
    assert all(isinstance(n, dict) for n in notes), "1件ずつ dict(row) で辞書にしよう"
    assert [n["title"] for n in notes] == ["Gitのブランチ", "SQLのJOIN"], "id の大きい順（新しい順）に並べよう"
    assert set(notes[0]) == {"id", "title", "minutes", "created_at"}, f"列が違います：{sorted(notes[0])}"


@with_db
def test_3(db, conn):
    """合計時間を求める"""
    assert db.total_minutes(conn) == 0, "メモが0件のときは 0 を返そう（COALESCE を使う）"
    db.add_note(conn, "SQLのJOIN", 30)
    db.add_note(conn, "Gitのブランチ", 45)
    assert db.total_minutes(conn) == 75, "合計時間が違います"


@with_db
def test_4(db, conn):
    """SQLインジェクションに強い"""
    title = "'); DROP TABLE notes; --"
    db.add_note(conn, title, 10)
    notes = db.list_notes(conn)
    assert notes[0]["title"] == title, "メモの文字が、そのまま保存されていません。値は ? で渡そう"
