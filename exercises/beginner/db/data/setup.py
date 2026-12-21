"""練習用のデータベース shop.db を作る（何度実行しても、最初の状態に戻る）。

使い方（教材のフォルダで実行）:
    python exercises/beginner/db/data/setup.py
"""

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE / "shop.db"

with sqlite3.connect(DB) as conn:
    conn.executescript((HERE / "setup.sql").read_text(encoding="utf-8"))

print(f"✅ {DB.relative_to(HERE.parents[3])} を作りました（最初の状態）")
