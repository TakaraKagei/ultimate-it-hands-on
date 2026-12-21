"""第2部のまとめ：データベースを集計して、結果を JSON で返す API。

使い方:
    python exercises/beginner/db/004/starter/stats_api.py
    curl http://127.0.0.1:8010/stats/category
    curl http://127.0.0.1:8010/stats/customer/1
"""
import json
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8010
DB = "exercises/beginner/db/data/shop.db"

# TODO 1: カテゴリごとの売上（値段×個数の合計）を、売上の大きい順に取り出す SQL を書こう。
#         ヒント：orders と products を JOIN し、GROUP BY products.category、SUM(products.price * orders.quantity)
CATEGORY_SQL = """
SELECT products.category, SUM(products.price * orders.quantity) AS sales
FROM orders
JOIN products ON orders.product_id = products.id
GROUP BY products.category
ORDER BY sales DESC
"""

# TODO 2: 1人の客（id は ? で受け取る）の、名前と、注文の合計金額を取り出す SQL を書こう
CUSTOMER_SQL = """
SELECT customers.name, SUM(products.price * orders.quantity)
FROM orders
JOIN customers ON orders.customer_id = customers.id
JOIN products ON orders.product_id = products.id
WHERE customers.id = ?
"""


def handle(conn, path):
    """パスに合わせて SQL を実行し、(ステータスコード, JSON にするデータ) を返す。"""
    if path == "/stats/category":
        rows = conn.execute(CATEGORY_SQL).fetchall()
        return 200, [{"category": c, "sales": s} for c, s in rows]
    if path.startswith("/stats/customer/"):
        customer_id = path.rsplit("/", 1)[1]
        # TODO 3: CUSTOMER_SQL を customer_id で実行し、名前が None（その客がいない）なら 404 を返そう。
        #         いれば (200, {"name": 名前, "total": 合計}) を返す
        name, total = conn.execute(CUSTOMER_SQL, (customer_id,)).fetchone()
        if name is None:
            return 404, {"error": "その客はいません"}
        return 200, {"name": name, "total": total}
    return 404, {"error": "Not Found"}


class Handler(BaseHTTPRequestHandler):
    db_path = DB

    def do_GET(self):
        conn = sqlite3.connect(self.db_path)
        try:
            status, data = handle(conn, self.path)
        finally:
            conn.close()
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print(f"http://127.0.0.1:{PORT}/stats/category で待っています（Ctrl+C で止まります）")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
