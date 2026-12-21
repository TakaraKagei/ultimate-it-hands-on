"""データベースが SELECT の裏でしていることを、Python で再現するプログラム。

SELECT name, price FROM products WHERE category = '果物' ORDER BY price DESC;
は、データベースの中で次の順番に処理されます。
  ① FROM：表の行を全部用意する → ② WHERE：条件に合う行だけ残す
  → ③ ORDER BY：並べ替える → ④ SELECT：必要な列だけ取り出す
"""
import sqlite3

DB = "exercises/beginner/db/data/shop.db"


def load_table(conn, table):
    """① 表の行を、辞書のリストにする（完成済み）。"""
    cursor = conn.execute(f"SELECT * FROM {table}")
    columns = [c[0] for c in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]


def where(rows, column, value):
    """② column の値が value と同じ行だけを残す。"""
    # TODO 1: rows のうち、row[column] == value の行だけのリストを返そう
    return [row for row in rows if row[column] == value]


def order_by(rows, column, desc=False):
    """③ column の値で並べ替える。desc=True なら大きい順。"""
    # TODO 2: sorted と key=lambda row: row[column] を使い、desc なら reverse=True にしよう
    return sorted(rows, key=lambda row: row[column], reverse=desc)


def select(rows, columns):
    """④ 必要な列だけを、タプルのリストにして取り出す。"""
    # TODO 3: 1行ごとに、columns の順に値を並べたタプルを作ろう
    return [tuple(row[c] for c in columns) for row in rows]


# TODO 4: 上の Python と同じ結果になる SQL を書こう。
#         飲み物（category = '飲み物'）の名前と値段を、値段の安い順に
SQL = "SELECT name, price FROM products WHERE category = '飲み物' ORDER BY price"


if __name__ == "__main__":
    conn = sqlite3.connect(DB)
    rows = load_table(conn, "products")
    print(f"① FROM     {len(rows)}行")
    rows = where(rows, "category", "飲み物")
    print(f"② WHERE    {len(rows)}行")
    rows = order_by(rows, "price")
    print(f"③ ORDER BY {[r['name'] for r in rows]}")
    result = select(rows, ["name", "price"])
    print(f"④ SELECT   {result}")
    print(f"\nSQL の結果 {conn.execute(SQL).fetchall()}")
