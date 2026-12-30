"""B01-WEB-001-H2 のチェック内容。"""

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
    """URLを分解する"""
    m = load("mini_web")
    assert m.parse_url("https://example.com:8443/search?q=it&page=2#top") == {
        "scheme": "https", "host": "example.com", "port": 8443, "path": "/search", "query": {"q": "it", "page": "2"}}


def test_2():
    """ポートを省略したURL"""
    m = load("mini_web")
    assert m.parse_url("https://example.com/")["port"] == 443, "https の決まったポートは 443"
    assert m.parse_url("http://example.com")["port"] == 80, "http の決まったポートは 80"
    assert m.parse_url("http://example.com")["path"] == "/"


def test_3():
    """日本語のクエリ"""
    m = load("mini_web")
    assert m.parse_query("name=%E5%A4%AA%E9%83%8E") == {"name": "太郎"}, "unquote で %E5… を日本語に戻そう"


def test_4():
    """静的なページと動的なページ"""
    m = load("mini_web")
    assert m.make_response("/hello?name=%E8%8A%B1%E5%AD%90") == (200, "<h1>こんにちは、花子さん</h1>")
    assert m.make_response("/hello") == (200, "<h1>こんにちは、ゲストさん</h1>")
    status, body = m.make_response("/index.html")
    assert status == 200 and "<h1>" in body
    assert m.make_response("/nothing.html")[0] == 404
