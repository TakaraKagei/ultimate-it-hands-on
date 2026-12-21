"""コンテナの中で動かす、小さなAPIサーバー。

GET / に {"message": "コンテナの中から、こんにちは"} を返す。
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "0.0.0.0"  # コンテナの外からの接続も受け付ける
PORT = 8000


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps({"message": "コンテナの中から、こんにちは"}, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print(f"{HOST}:{PORT} で待ち受けています", flush=True)
    HTTPServer((HOST, PORT), Handler).serve_forever()
