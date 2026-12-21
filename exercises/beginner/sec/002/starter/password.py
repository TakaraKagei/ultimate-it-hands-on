"""パスワードを安全に保存するためのモジュール。

パスワードそのもの（平文）は保存せず、ソルトを付けてハッシュにした値を保存する。
"""

import hashlib
import hmac
import os

ITERATIONS = 600_000  # ハッシュを計算する回数（多いほど、総当たりに時間がかかる）


def hash_password(password, salt=None):
    """パスワードをハッシュにして、(ソルト, ハッシュ) を16進数の文字列で返す。

    salt を省略すると、新しいランダムなソルトを作る。
    """
    if salt is None:
        salt = os.urandom(16)  # 16バイトのランダムな値

    # TODO 1: hashlib.pbkdf2_hmac を使って、パスワードのハッシュ digest を計算しよう
    # ヒント：hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS)
    ____

    return salt.hex(), digest.hex()


def verify_password(password, salt_hex, hash_hex):
    """入力されたパスワードが、保存してあるハッシュと一致すれば True を返す。"""
    salt = bytes.fromhex(salt_hex)

    # TODO 2: 同じソルトで password をハッシュにし直して、保存してある hash_hex と比べよう
    # ヒント：_, new_hash = hash_password(password, salt)
    #         比べるときは hmac.compare_digest(new_hash, hash_hex) を使う
    ____


if __name__ == "__main__":
    salt_hex, hash_hex = hash_password("password123")
    print("ソルト:", salt_hex)
    print("ハッシュ:", hash_hex)
    print("正しいパスワード:", verify_password("password123", salt_hex, hash_hex))
    print("間違ったパスワード:", verify_password("password124", salt_hex, hash_hex))
