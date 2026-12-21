"""CAP の動作確認で共通に使う道具。"""

import importlib
import json
import os
import sys
import tempfile
import threading
import urllib.error
import urllib.request
from contextlib import contextmanager
from http.server import HTTPServer
from pathlib import Path

SERVER_ERRORS = []

TARGET = Path(os.environ.get("UITHO_TARGET", Path(__file__).resolve().parent / "app"))


def load(name):
    """app/ フォルダの name.py を、毎回読み込み直して返す。"""
    if str(TARGET) not in sys.path:
        sys.path.insert(0, str(TARGET))
    for cached in ("notes_db", "server"):
        sys.modules.pop(cached, None)
    return importlib.import_module(name)


class QuietServer(HTTPServer):
    """サーバーの中で起きたエラーを、長い表示の代わりに記録しておく。"""

    def handle_error(self, request, client_address):
        error = sys.exc_info()[1]
        SERVER_ERRORS.append(f"{type(error).__name__}: {error}")


@contextmanager
def running_server():
    """一時的なデータベースを使って、サーバーを動かす。"""
    server_module = load("server")
    with tempfile.TemporaryDirectory() as tmp:
        handler = type("TestHandler", (server_module.Handler,), {"db_path": Path(tmp) / "test.db"})
        handler.log_message = lambda *args: None
        httpd = QuietServer(("127.0.0.1", 0), handler)
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{httpd.server_address[1]}"
        finally:
            httpd.shutdown()
            httpd.server_close()


def request(url, data=None):
    """(ステータスコード, ヘッダー, 本文) を返す。data を渡すと JSON で POST する。"""
    body = None if data is None else json.dumps(data).encode("utf-8")
    req = urllib.request.Request(url, data=body, method="GET" if data is None else "POST")
    if body is not None:
        req.add_header("Content-Type", "application/json")
    SERVER_ERRORS.clear()
    try:
        with urllib.request.urlopen(req, timeout=5) as res:
            return res.status, res.headers, res.read().decode("utf-8")
    except urllib.error.HTTPError as error:
        return error.code, error.headers, error.read().decode("utf-8")
    except OSError:
        if SERVER_ERRORS:
            raise AssertionError(f"サーバーの中でエラーが起きました：{SERVER_ERRORS[-1]}") from None
        raise
