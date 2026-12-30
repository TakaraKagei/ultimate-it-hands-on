"""B01-NET-004-H2 のチェック内容。"""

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
    """リクエストを作る"""
    m = load("raw_http")
    assert m.build_request("example.com", "/a") == "GET /a HTTP/1.1\r\nHost: example.com\r\nConnection: close\r\n\r\n", \
        "行の終わりは \\r\\n、最後に空の行（\\r\\n をもう1つ）"


def test_2():
    """レスポンスを分ける"""
    m = load("raw_http")
    raw = b"HTTP/1.1 404 Not Found\r\nContent-Type: text/plain\r\nX-Note: a:b\r\n\r\nno page"
    status, headers, body = m.parse_response(raw)
    assert status == 404, "1行目の2つ目がステータスコード"
    assert headers == {"Content-Type": "text/plain", "X-Note": "a:b"}, "最初の「:」だけで分けよう"
    assert body == b"no page"


def test_3():
    """本物のサーバーとやり取りする"""
    m = load("raw_http")
    port = start_http()
    status, headers, body = m.fetch("127.0.0.1", "/", port)
    assert status == 200
    assert body == b"path=/ host=127.0.0.1"
    assert m.fetch("127.0.0.1", "/nothing", port)[0] == 404
