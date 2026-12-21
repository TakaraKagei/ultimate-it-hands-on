"""学習メモをSQLiteに保存・取り出しする部分（データベースの層）。"""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "data" / "notes.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS notes (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    title      TEXT    NOT NULL,
    minutes    INTEGER NOT NULL CHECK (minutes > 0),
    created_at TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
)
"""


def connect(path=DB_PATH):
    """データベースに接続し、表がなければ作る。"""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row  # 列の名前で値を取り出せるようにする
    conn.execute(SCHEMA)
    return conn


def add_note(conn, title, minutes):
    """メモを1件追加し、追加した行の id を返す。"""
    # TODO 1: INSERT 文でメモを追加しよう。値は ? で渡す（SQLインジェクション対策、SEC-003）
    #         追加したら conn.commit() で確定し、cursor.lastrowid を返す
    cursor = conn.execute(
        "INSERT INTO notes (title, minutes) VALUES (?, ?)",
        (title, minutes),
    )
    conn.commit()
    return cursor.lastrowid


def list_notes(conn):
    """メモを新しい順（id の大きい順）に、辞書のリストで返す。"""
    # TODO 2: SELECT 文で id, title, minutes, created_at を id の大きい順に取り出し、
    #         1行ずつ dict(row) で辞書にしたリストを返そう
    rows = conn.execute(
        "SELECT id, title, minutes, created_at FROM notes ORDER BY id DESC"
    ).fetchall()
    return [dict(row) for row in rows]


def total_minutes(conn):
    """勉強時間（minutes）の合計を返す。メモが0件なら 0。"""
    # TODO 3: SUM で合計を求めよう。0件のとき SUM は NULL（None）になるので、
    #         COALESCE(SUM(minutes), 0) を使う
    return conn.execute("SELECT COALESCE(SUM(minutes), 0) FROM notes").fetchone()[0]
