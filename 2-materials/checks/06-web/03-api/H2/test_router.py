"""B01-WEB-003-H2 のチェック内容。"""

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
    """パスの形に合わせる"""
    m = load("router")
    assert m.Router.match("/notes/{id}", "/notes/3") == {"id": "3"}
    assert m.Router.match("/notes/{id}", "/users/3") is None
    assert m.Router.match("/notes", "/notes") == {}
    assert m.Router.match("/a/{x}/b/{y}", "/a/1/b/2") == {"x": "1", "y": "2"}


def test_2():
    """関数を呼ぶ"""
    m = load("router")
    assert m.router.dispatch("GET", "/notes/2") == (200, "宿題をする")
    assert m.router.dispatch("GET", "/notes")[0] == 200


def test_3():
    """404と405"""
    m = load("router")
    assert m.router.dispatch("GET", "/users") == (404, "Not Found")
    assert m.router.dispatch("DELETE", "/notes/2") == (405, "Method Not Allowed")
