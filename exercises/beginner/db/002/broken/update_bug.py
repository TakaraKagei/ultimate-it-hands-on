"""みかんを値上げするはずのプログラム（不具合あり）。

shop.db をコピーした練習用のデータで実行するので、元のデータは変わりません。
"""

import sqlite3
from pathlib import Path

SETUP = Path(__file__).resolve().parents[2] / "data" / "setup.sql"

conn = sqlite3.connect(":memory:")  # メモリ上に、練習用のデータベースを作る
conn.executescript(SETUP.read_text(encoding="utf-8"))

conn.execute("UPDATE products SET price = 90")

for name, price in conn.execute("SELECT name, price FROM products"):
    print(name, price, "円")
