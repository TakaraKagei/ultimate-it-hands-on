"""B01-SEC-002-H1 のチェック内容。"""

import hashlib
import importlib.util
import os
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
SALT = bytes.fromhex("a1b2c3d4e5f60718293a4b5c6d7e8f90")


def load():
    spec = importlib.util.spec_from_file_location("password", TARGET / "password.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_1():
    """平文を保存しない"""
    salt_hex, hash_hex = load().hash_password("password123", SALT)
    assert "password123" not in hash_hex, "ハッシュの中に、パスワードがそのまま入っています"
    assert salt_hex == SALT.hex(), "ソルトは、渡された salt をそのまま16進数にして返そう"


def test_2():
    """PBKDF2でハッシュにしている"""
    _, hash_hex = load().hash_password("password123", SALT)
    expected = hashlib.pbkdf2_hmac("sha256", b"password123", SALT, 600_000).hex()
    assert hash_hex == expected, "hashlib.pbkdf2_hmac（sha256、ITERATIONS 回）で計算できていません"


def test_3():
    """ソルトが違えばハッシュも違う"""
    module = load()
    _, a = module.hash_password("password123")
    _, b = module.hash_password("password123")
    assert a != b, "同じパスワードでも、ソルトが違えば別のハッシュになるはずです。salt を省略したとき、os.urandom で作っているか確認しよう"


def test_4():
    """パスワードを確かめられる"""
    module = load()
    salt_hex, hash_hex = module.hash_password("password123", SALT)
    assert module.verify_password("password123", salt_hex, hash_hex) is True, "正しいパスワードで True になりません。return を書いたか確認しよう"
    assert module.verify_password("password124", salt_hex, hash_hex) is False, "間違ったパスワードで False になりません"
