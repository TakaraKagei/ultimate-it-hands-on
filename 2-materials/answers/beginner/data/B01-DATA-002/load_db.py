"""整えた売上データを、データベース（SQLite）に読み込み（Load）、SQL で集計するプログラム。

H1 の clean.py で整えた行（Transform まで終わったもの）を使います。
データが大きくなると、データベースに入れてから SQL で集計するほうが、速くて柔軟です。
"""
import sqlite3

from clean import clean_rows, read_rows   # H1 で作った関数を使う（同じフォルダにある clean.py）

DB_PATH = "13-data/02-csv/sales.db"


def load(rows, conn):
    """整えた行を sales テーブルに入れ、入れた行数を返す。"""
    conn.execute("DROP TABLE IF EXISTS sales")
    conn.execute("""CREATE TABLE sales (
        date TEXT, store TEXT, product TEXT, category TEXT, quantity INTEGER, price INTEGER)""")
    values = [(r["date"], r["store"], r["product"], r["category"], r["quantity"], r["price"]) for r in rows]
    # TODO 1: executemany と ? のプレースホルダー6つで、values をまとめて INSERT しよう
    conn.executemany("INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?)", values)
    conn.commit()
    return len(values)


def sales_by_store(conn):
    """店ごとの売上（数量×単価の合計）を、多い順に [(店, 売上), ...] で返す。"""
    # TODO 2: GROUP BY store と SUM(quantity * price) と ORDER BY を使う SQL を書こう
    sql = "SELECT store, SUM(quantity * price) AS total FROM sales GROUP BY store ORDER BY total DESC"
    return conn.execute(sql).fetchall()


if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)
    print(f"{load(clean_rows(read_rows()), conn)}行を {DB_PATH} に入れました")
    for store, total in sales_by_store(conn):
        print(f"  {store}：{total:,}円")
    conn.close()
