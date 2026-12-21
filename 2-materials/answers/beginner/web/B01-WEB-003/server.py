"""果物の値段を返す、小さなAPIサーバー。

起動：python 06-web/03-api/server.py
止める：Ctrl + C
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8001

ITEMS = [
    {"id": 1, "name": "りんご", "price": 150},
    {"id": 2, "name": "バナナ", "price": 100},
    {"id": 3, "name": "みかん", "price": 80},
]


class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, data):
        """data をJSONにして、ステータスコード status で返す。"""
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        """GET のリクエストに答える。/api/hello → {"message": "こんにちは"}、/api/items → ITEMS、それ以外 → 404。"""
        # ヒント：どのパスが来たかは self.path に入っている。if / elif / else でパスごとに分ける
        if self.path == "/api/hello":
            self.send_json(200, {"message": "こんにちは"})
        elif self.path == "/api/items":
            # TODO 1: 果物の一覧 ITEMS を、ステータスコード200で返そう
            self.send_json(200, ITEMS)
        else:
            # TODO 2: それ以外のパスには、ステータスコード404と
            #         {"error": "見つかりません"} を返そう
            self.send_json(404, {"error": "見つかりません"})


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"http://127.0.0.1:{PORT} で待ち受けています（Ctrl + C で止める）")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n止めました")
