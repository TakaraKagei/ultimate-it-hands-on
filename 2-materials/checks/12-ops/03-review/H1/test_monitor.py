"""B01-OPS-003-H1 のチェック内容。"""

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

import http.server
import threading


def test_1():
    """続けて失敗したら知らせる"""
    m = load("monitor")
    a = m.Alerter(threshold=3)
    events = [a.record(ok) for ok in [True, False, False, False, False, True, True]]
    assert events == [None, None, None, "ALERT", None, "RECOVERED", None]


def test_2():
    """途中で成功したら数え直す"""
    m = load("monitor")
    a = m.Alerter(threshold=3)
    events = [a.record(ok) for ok in [False, False, True, False, False]]
    assert events == [None] * 5, "続けて3回ではないので、知らせない"


def test_3():
    """本物のサーバーを確かめる"""
    m = load("monitor")

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200 if self.path == "/" else 500)
            self.end_headers()

        def log_message(self, *args):
            pass

    server = http.server.HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    port = server.server_address[1]
    try:
        assert m.check(f"http://127.0.0.1:{port}/")[0] is True
        assert m.check(f"http://127.0.0.1:{port}/broken")[0] is False, "500 は失敗"
    finally:
        server.shutdown()
    assert m.check(f"http://127.0.0.1:{port}/", timeout=1)[0] is False, "止まったサーバーは失敗"
