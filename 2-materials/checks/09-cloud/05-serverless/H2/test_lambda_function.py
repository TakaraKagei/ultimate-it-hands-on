"""B01-CLOUD-005-H2 のチェック内容。"""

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

import json
import types


def providers():
    found = [n for n in ("lambda_function", "main") if (TARGET / f"{n}.py").exists()]
    assert found, "lambda_function.py（AWS）か main.py（Google Cloud）を、選んだクラウドの方だけ作ってください"
    return found


def load_wrapper(name):
    """functions_framework を、まねたものに差し替えて読み込む。"""
    fake = types.ModuleType("functions_framework")
    fake.http = lambda func: func
    saved = sys.modules.get("functions_framework")
    sys.modules["functions_framework"] = fake
    sys.modules.pop("api_core", None)
    try:
        return load(name)
    finally:
        if saved is None:
            sys.modules.pop("functions_framework", None)
        else:
            sys.modules["functions_framework"] = saved


class Args(dict):
    def to_dict(self):
        return dict(self)


def call(name, method, path, query):
    """選んだクラウドの入口を呼び、(ステータスコード, ヘッダー, 本文) にそろえて返す。"""
    m = load_wrapper(name)
    if name == "lambda_function":
        event = {"rawPath": path, "requestContext": {"http": {"method": method}}}
        if query:
            event["queryStringParameters"] = query
        res = m.lambda_handler(event, None)
        assert isinstance(res, dict), "lambda_handler は辞書を返します"
        return res["statusCode"], res["headers"], res["body"]
    request = types.SimpleNamespace(method=method, path=path, args=Args(query))
    body, status, headers = m.api(request)
    return status, headers, body


def test_1():
    """クエリ付きのリクエスト"""
    for name in providers():
        status, headers, body = call(name, "GET", "/add", {"a": "2", "b": "3"})
        assert status == 200, f"{name}：ステータスコードが違います：{status}"
        assert json.loads(body) == {"a": 2, "b": 3, "sum": 5}, f"{name}：本文が違います：{body}"


def test_2():
    """クエリなしと404"""
    for name in providers():
        status, headers, body = call(name, "GET", "/", {})
        assert status == 200, f"{name}：クエリがないときに失敗しています（{status}）"
        status, headers, body = call(name, "GET", "/nothing", {})
        assert status == 404, f"{name}：ないパスのステータスコードが違います：{status}"


def test_3():
    """JSONと日本語"""
    for name in providers():
        status, headers, body = call(name, "GET", "/echo", {"text": "雲"})
        assert headers.get("Content-Type") == "application/json; charset=utf-8", f"{name}：Content-Type が違います：{headers}"
        assert isinstance(body, str) and "雲" in body, f"{name}：本文は to_json で作った文字列にします（日本語をそのまま残す）：{body!r}"
