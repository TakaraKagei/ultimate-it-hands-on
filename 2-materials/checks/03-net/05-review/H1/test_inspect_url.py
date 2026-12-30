"""B01-NET-005-H1 のチェック内容。"""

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


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = f"path={self.path} host={self.headers['Host']}".encode()
        self.send_response(200 if self.path == "/" else 404)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def start_http():
    server = http.server.HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_address[1]


def test_1():
    """ローカルのサーバーを調べる"""
    m = load("inspect_url")
    port = start_http()
    r = m.inspect(f"http://localhost:{port}/")
    assert r["ip"] == "127.0.0.1", "localhost は DNS（hosts ファイル）で 127.0.0.1 になるはず"
    assert r["port"] == port
    assert r["status"] == 200
    assert r["connect_ms"] >= 0


def test_2():
    """存在しないページ"""
    m = load("inspect_url")
    port = start_http()
    assert m.inspect(f"http://127.0.0.1:{port}/nothing")["status"] == 404
