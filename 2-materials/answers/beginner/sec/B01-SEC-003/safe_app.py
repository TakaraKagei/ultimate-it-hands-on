"""insecure_app.py の問題を直した、会員登録とログインのプログラム。

直したところ：
  1. SQL は ? のプレースホルダーを使い、入力を SQL の一部として扱わない（SQLインジェクション対策）
  2. パスワードはそのまま保存せず、ソルト付きでハッシュにして保存する（11章 SEC-002）
  3. 秘密情報はコードに書かず、環境変数から読む
  4. パスワードを画面（ログ）に出さない
"""
import hashlib
import hmac
import os
import sqlite3

MAIL_API_KEY = os.environ.get("MAIL_API_KEY", "")   # 秘密情報は環境変数から読む


def create_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (name TEXT PRIMARY KEY, salt BLOB, hash BLOB)")
    return conn


def hash_password(password, salt):
    """ソルトを混ぜて、何度も計算した（遅い）ハッシュを返す。"""
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)


def register(conn, name, password):
    """会員を登録する。パスワードはソルト付きのハッシュにして保存する。"""
    salt = os.urandom(16)     # 利用者ごとに違う、ランダムなソルト
    # TODO 1: ? を3つ使って、name・salt・hash_password(password, salt) を保存しよう。
    #         f文字列で SQL に値を埋め込んではいけない
    conn.execute("INSERT INTO users VALUES (?, ?, ?)", (name, salt, hash_password(password, salt)))
    print(f"登録しました: name={name}")   # パスワードは表示しない


def login(conn, name, password):
    """名前とパスワードが合っていれば True を返す。"""
    # TODO 2: ? を使って、name が一致する行の salt と hash を取り出そう（fetchone）
    row = conn.execute("SELECT salt, hash FROM users WHERE name = ?", (name,)).fetchone()
    if row is None:
        return False
    salt, saved = row
    # TODO 3: 入力された password を同じソルトでハッシュにして、保存したハッシュと比べよう（hmac.compare_digest）
    return hmac.compare_digest(hash_password(password, salt), saved)


if __name__ == "__main__":
    conn = create_db()
    register(conn, "yamada", "himitsu")
    print("正しいパスワード:", login(conn, "yamada", "himitsu"))
    print("間違ったパスワード:", login(conn, "yamada", "machigai"))
    print("おかしな入力:", login(conn, "yamada", "' OR '1'='1"))
    print("保存されている内容:", conn.execute("SELECT name, length(salt), length(hash) FROM users").fetchall())
