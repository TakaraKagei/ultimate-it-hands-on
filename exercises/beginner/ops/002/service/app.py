"""ヘルスチェック付きの小さなAPIサーバー。

起動：python exercises/beginner/ops/002/service/app.py
GET /health で、サーバーが正しく動ける状態かを返す。
"""

import json
import logging
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
PORT = 8004

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("service")

config = json.loads((HERE / "config.json").read_text(encoding="utf-8"))
DB_PATH = HERE / config["db_path"]


def check_database():
    """データベースに接続できれば None、できなければ理由を返す。"""
    if not DB_PATH.exists():
        return f"データベースのファイルが見つかりません: {config['db_path']}"
    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("SELECT 1")
    except sqlite3.Error as error:
        return f"データベースに接続できません: {error}"
    return None


class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            problem = check_database()
            if problem:
                log.error("ヘルスチェック失敗: %s", problem)
                self.send_json(503, {"status": "ng", "reason": problem})
            else:
                self.send_json(200, {"status": "ok"})
        else:
            self.send_json(404, {"error": "見つかりません"})

    def log_message(self, format, *args):
        log.info("%s %s", self.address_string(), format % args)


if __name__ == "__main__":
    log.info("起動します（設定：db_path=%s）", config["db_path"])
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    log.info("http://127.0.0.1:%d で待ち受けています", PORT)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        log.info("止めました")
