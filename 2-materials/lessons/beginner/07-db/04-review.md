---
id: B01-DB-004
title: 第2部 確認問題
level: 初級
area: データベース
required: true
time_min: 50
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
---

# 第2部 確認問題

第2部「作る」（04 プログラミング・05 Git・06 Web・07 データベース）のまとめです。

## ここまでで、できるようになったこと

- Pythonで小さなプログラムを書き、テストで確かめられる
- Gitで変更を記録し、GitHubでPR・レビュー・マージができる
- Webページを作り、PythonでAPIを動かせる
- SQLでデータベースを操作できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `07-db/04-review/stats_api.py` | 自分で作る（`B01-DB-004-H1`） |
| `07-db/data/` | 練習用のデータベースを作るSQL（`setup.sql`）と、作ったデータベース（`shop.db`） |

## 問題

1問ずつ、自分の考えを`progress/notes.md`に書いてから、Claudeと答え合わせしましょう。

!!! question "`B01-DB-004-Q1`"

    PROG-004のエラー`TypeError: can only concatenate str (not "int") to str`と、WEB-003の`OSError: Address already in use`。この2つのエラーを解決したときの考え方には、共通点がありました。エラーを読んで原因を探す手順を、自分の言葉でまとめてください。

!!! question "`B01-DB-004-Q2`"

    チームで開発しているとき、「`main`に直接コミットせず、ブランチを作ってPRを出す」ルールにするのはなぜでしょうか。レビューと自動チェックという言葉を使って説明してください。

!!! question "`B01-DB-004-Q3`"

    ネットショップで、ブラウザに商品一覧が表示されるまでの流れを説明してください。「フロントエンド」「API」「JSON」「データベース」「SQL」を使ってください。

!!! question "`B01-DB-004-Q4`"

    WEB-003のAPIサーバーは、果物の一覧をPythonのリスト`ITEMS`に持っていました。これをデータベースに保存するように変えると、どんなよいことがあるでしょうか。

!!! question "`B01-DB-004-Q5`"

    「テストが合格した」「レビューで指摘がなかった」「`WHERE`を付けた」。どれも安全のための工夫ですが、それでも問題が起きることはあります。第2部で学んだことの中から、問題を防ぐ・小さくする仕組みを3つ挙げて、それぞれが何を防ぐのか説明してください。

## 第2部をつなげよう：集計APIを作ろう　`B01-DB-004-H1`

第2部で学んだ「プログラム・データベース・Web API」を1本につなげます。データベースを`JOIN`と`GROUP BY`で集計し、結果をJSONで返すAPIを作ります。多くのWebサービスの裏側は、この形でできています。

**作るファイル：** `07-db/04-review/stats_api.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 07-db/04-review
touch 07-db/04-review/stats_api.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="07-db/04-review/stats_api.py"
"""第2部のまとめ：データベースを集計して、結果を JSON で返す API。

使い方:
    python 07-db/04-review/stats_api.py
    curl http://127.0.0.1:8010/stats/category
    curl http://127.0.0.1:8010/stats/customer/1
"""
import json
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8010
DB = "07-db/data/shop.db"

# TODO 1: カテゴリごとの売上（値段×個数の合計）を、売上の大きい順に取り出す SQL を書こう。
#         ヒント：orders と products を JOIN し、GROUP BY products.category、SUM(products.price * orders.quantity)
CATEGORY_SQL = """
...
"""

# TODO 2: 1人の客（id は ? で受け取る）の、名前と、注文の合計金額を取り出す SQL を書こう
CUSTOMER_SQL = """
...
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
        ...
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
```

骨組みの`...`の部分を、自分で書きます。

- TODO 1：カテゴリごとの売上（値段×個数の合計）を、大きい順に取り出すSQL
- TODO 2：1人の客の名前と、注文の合計金額を取り出すSQL
- TODO 3：その客がいなければ404を返す

`GROUP BY`は「同じ値の行をまとめる」、`SUM`は「まとめた行の合計」です。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 07-db/01-sql/make_db.py
python check.py B01-DB-004-H1
python 07-db/04-review/stats_api.py
```

別のターミナルから、APIを呼びます。

```bash
curl http://127.0.0.1:8010/stats/category
curl http://127.0.0.1:8010/stats/customer/1
curl -i http://127.0.0.1:8010/stats/customer/99
```

```text
[{"category": "果物", "sales": 2050}, {"category": "飲み物", "sales": 440}]
{"name": "山田", "total": 650}
HTTP/1.0 404 Not Found
…
{"error": "その客はいません"}
```

終わったら、1つ目のターミナルで`Ctrl+C`を押して止めます。

**確認：** `check.py`で3/3になり、`curl`で3つの結果が返れば成功です。

## Claudeと答え合わせしよう

```text
B01-DB-004-Q3
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - 第2部は「作る」。第3部では、作ったものを動かし、届ける仕組みを学ぶ
    - 分からなかった問題は、該当する章に戻って読み直そう
