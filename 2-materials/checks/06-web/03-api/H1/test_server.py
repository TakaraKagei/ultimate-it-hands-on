"""B01-WEB-003-H1 のチェック内容。サーバーを空いているポートで起動して、リクエストを送る。"""

import importlib.util
import json
import os
import threading
import urllib.error
import urllib.request
from http.server import HTTPServer
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
FILE = TARGET / "server.py"


def load():
    spec = importlib.util.spec_from_file_location("server", FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module




def request(path):
    """サーバーを起動して path にGETし、(ステータスコード, ヘッダー, 本文) を返す。"""
    module = load()

    class Quiet(module.Handler):
        def log_message(self, *args):
            pass

        def handle_one_request(self):
            try:
                super().handle_one_request()
            except Exception as error:  # 雛形の ____ などでサーバー側が止まった場合
                self.server.error = error
                self.close_connection = True

    server = HTTPServer(("127.0.0.1", 0), Quiet)
    server.error = None
    thread = threading.Thread(target=server.handle_request, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{server.server_address[1]}{path}"
    try:
        with urllib.request.urlopen(url, timeout=5) as res:
            return res.status, res.headers, res.read().decode("utf-8")
    except urllib.error.HTTPError as res:
        return res.code, res.headers, res.read().decode("utf-8")
    except (urllib.error.URLError, ConnectionError) as error:
        detail = f"{type(server.error).__name__}: {server.error}" if server.error else str(error)
        raise AssertionError(f"{path} にアクセスすると、サーバーがエラーで止まりました → {detail}")
    finally:
        thread.join(5)
        server.server_close()


def test_1():
    """helloを返す"""
    status, _, body = request("/api/hello")
    assert status == 200 and json.loads(body) == {"message": "こんにちは"}, "/api/hello の返事が変わっています。この部分は変えないでください"


def test_2():
    """果物の一覧を返す"""
    status, headers, body = request("/api/items")
    assert status == 200, f"/api/items のステータスコードは200のはずですが、{status} でした"
    assert "application/json" in headers.get("Content-Type", ""), "JSONとして返していません。send_json を使おう"
    data = json.loads(body)
    assert isinstance(data, list) and len(data) == 3, "果物3つのリスト（ITEMS）を返していません"
    assert data[0]["name"] == "りんご", "ITEMS の中身をそのまま返そう"


def test_3():
    """ないページは404"""
    status, _, body = request("/api/nothing")
    assert status == 404, f"存在しないパスのステータスコードは404のはずですが、{status} でした"
    assert json.loads(body) == {"error": "見つかりません"}, '本文は {"error": "見つかりません"} にしよう'
