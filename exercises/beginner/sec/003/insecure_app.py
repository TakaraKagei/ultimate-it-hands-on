"""会員登録とログインをするプログラム（レビュー用：安全でない書き方を含む）。

レビューの練習のためのコードです。このまま本物のサービスで使ってはいけません。
"""

import sqlite3

ADMIN_PASSWORD = "admin1234"  # 管理者のパスワード
MAIL_API_KEY = "mail-demo-key-5d1e9a0b"  # メール送信サービスのキー

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE users (name TEXT, password TEXT)")


def register(name, password):
    """会員を登録する。"""
    conn.execute(f"INSERT INTO users VALUES ('{name}', '{password}')")
    print(f"登録しました: name={name}, password={password}")


def login(name, password):
    """名前とパスワードが合っていれば True を返す。"""
    sql = f"SELECT * FROM users WHERE name = '{name}' AND password = '{password}'"
    return conn.execute(sql).fetchone() is not None


if __name__ == "__main__":
    register("yamada", "himitsu")
    print("正しいパスワード:", login("yamada", "himitsu"))
    print("間違ったパスワード:", login("yamada", "machigai"))
    print("おかしな入力:", login("yamada", "' OR '1'='1"))
