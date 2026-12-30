"""インデックスが速い理由と、トランザクションの「全部やるか、全部やらないか」をコードで確かめる。"""
import random
import sqlite3


# ---------- インデックス ----------
def scan(rows, city):
    """インデックスなし：全部の行を1つずつ調べる。(見つかった行, 調べた回数) を返す。"""
    found = []
    checks = 0
    for row in rows:
        checks += 1
        if row["city"] == city:
            found.append(row)
    return found, checks


def build_index(rows, column):
    """インデックスを作る：値 → その値を持つ行のリスト、という辞書。"""
    index = {}
    for row in rows:
        # TODO 1: index[row[column]] のリストに row を足そう（まだなければ空のリストから）
        index.setdefault(row[column], []).append(row)
    return index


def search(index, city):
    """インデックスあり：辞書で一度に探す。(見つかった行, 調べた回数) を返す。"""
    # TODO 2: index から city の行のリストを取り出そう（なければ空のリスト）。調べた回数は 1
    return index.get(city, []), 1


# ---------- トランザクション ----------
def setup_accounts():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE accounts (name TEXT PRIMARY KEY, balance INTEGER NOT NULL)")
    conn.executemany("INSERT INTO accounts VALUES (?, ?)", [("山田", 1000), ("佐藤", 500)])
    conn.commit()
    return conn


def transfer(conn, sender, receiver, amount):
    """sender から receiver へ amount 円を振り込む。残高が足りなければ、何も変えずに ValueError。"""
    # TODO 3: 「with conn:」の中に、2つの UPDATE と残高のチェックを入れよう。
    #         with conn: の中でエラーが起きると、中で行った変更はすべて取り消される（ロールバック）
    with conn:
        conn.execute("UPDATE accounts SET balance = balance - ? WHERE name = ?", (amount, sender))
        conn.execute("UPDATE accounts SET balance = balance + ? WHERE name = ?", (amount, receiver))
        row = conn.execute("SELECT balance FROM accounts WHERE name = ?", (sender,)).fetchone()
        balance = row[0]
        if balance < 0:
            raise ValueError(f"{sender}さんの残高が足りません")


def balances(conn):
    result = {}
    for name, balance in conn.execute("SELECT name, balance FROM accounts ORDER BY name").fetchall():
        result[name] = balance
    return result


if __name__ == "__main__":
    random.seed(0)
    cities = ["東京", "大阪", "名古屋", "福岡", "札幌"] + [f"町{i}" for i in range(995)]
    rows = [{"id": i, "city": random.choice(cities)} for i in range(100_000)]
    found, checks = scan(rows, "福岡")
    print(f"インデックスなし：{len(found)}行見つけるのに {checks:,} 回調べた")
    index = build_index(rows, "city")
    found, checks = search(index, "福岡")
    print(f"インデックスあり：{len(found)}行見つけるのに {checks} 回調べた")

    conn = setup_accounts()
    print(f"\n最初の残高        {balances(conn)}")
    transfer(conn, "山田", "佐藤", 300)
    print(f"300円振り込んだ後 {balances(conn)}")
    try:
        transfer(conn, "佐藤", "山田", 5000)
    except ValueError as error:
        print(f"5000円は失敗：{error}")
    print(f"失敗した後        {balances(conn)}")
