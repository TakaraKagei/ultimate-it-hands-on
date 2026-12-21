"""練習用のデータベース 07-db/data/shop.db を作る（何度実行しても、最初の状態に戻る）。

使い方（作業フォルダ 1-workspace で実行）:
    python 07-db/01-sql/make_db.py
"""
import sqlite3

SQL_FILE = "07-db/data/setup.sql"   # 表を作り、データを入れる SQL が書いてあるファイル
DB_FILE = "07-db/data/shop.db"      # 作るデータベースのファイル

with open(SQL_FILE, encoding="utf-8") as f:
    sql = f.read()

with sqlite3.connect(DB_FILE) as conn:   # ファイルがなければ、新しく作られる
    conn.executescript(sql)              # SQL を上から順に全部実行する

print(f"✅ {DB_FILE} を作りました（最初の状態）")
