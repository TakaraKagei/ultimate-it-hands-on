"""B01-CLOUD-005-H1 のチェック内容。"""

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
    """トップページ"""
    m = load("api_core")
    status, body = m.handle("GET", "/", {})
    assert status == 200, f"/ のステータスコードが違います：{status}"
    assert body.get("routes") == ["/", "/add", "/echo"], f"/ の routes が違います：{body}"


def test_2():
    """足し算"""
    m = load("api_core")
    assert m.handle("GET", "/add", {"a": "2", "b": "3"}) == (200, {"a": 2, "b": 3, "sum": 5}), "2 + 3 の結果が違います"
    status, body = m.handle("GET", "/add", {"a": "2", "b": "3.5"})
    assert status == 200 and body["sum"] == 5.5, f"2 + 3.5 の結果が違います：{body}"


def test_3():
    """数でなければ400"""
    m = load("api_core")
    for params in ({"a": "2", "b": "abc"}, {"a": "2"}, {}, {"a": "inf", "b": "1"}):
        status, body = m.handle("GET", "/add", params)
        assert status == 400 and "error" in body, f"{params} のときは 400 と error を返します（{status}, {body}）"


def test_4():
    """エコー"""
    m = load("api_core")
    assert m.handle("GET", "/echo", {"text": "クラウド"}) == (200, {"text": "クラウド", "length": 4}), "/echo の結果が違います"
    assert m.handle("GET", "/echo", {}) == (200, {"text": "", "length": 0}), "text がないときは空の文字列にします"


def test_5():
    """404と405"""
    m = load("api_core")
    assert m.handle("GET", "/nothing", {})[0] == 404, "ないパスは 404 にします"
    assert m.handle("POST", "/", {})[0] == 405, "GET 以外は 405 にします"
    assert m.to_json({"a": "日本語"}) == '{"a": "日本語"}', "to_json は日本語をそのまま残します（ensure_ascii=False）"
