"""B01-SEC-002-H2 のチェック内容。"""

import importlib.util
import os
import sys
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）


def load(name):
    sys.path.insert(0, str(TARGET))
    try:
        spec = importlib.util.spec_from_file_location(name, TARGET / f"{name}.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    finally:
        sys.path.remove(str(TARGET))

def test_1():
    """署名は決まった値"""
    m = load("signed_cookie")
    assert len(m.sign("yamada")) == 64, "SHA-256 の16進数は64文字"
    assert m.sign("yamada") == m.sign("yamada"), "同じ値なら同じ署名"
    assert m.sign("yamada") != m.sign("admin")


def test_2():
    """正しいCookieは読める"""
    m = load("signed_cookie")
    assert m.read_cookie(m.make_cookie("yamada")) == "yamada"


def test_3():
    """書き換えを見破る"""
    m = load("signed_cookie")
    cookie = m.make_cookie("yamada")
    assert m.read_cookie(cookie.replace("yamada", "admin", 1)) is None, "ユーザー名を書き換えたら None"
    assert m.read_cookie("admin." + "0" * 64) is None, "でたらめな署名なら None"
