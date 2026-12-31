---
id: B01-DB-004
title: 第2部 確認問題
level: 初級
area: データベース
required: true
time_min: 60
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

1問ずつ、自分の考えをこの章のノート（`progress/note_07.md`）に書いてから、Claudeと答え合わせしましょう。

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

作るAPIでは、1つのリクエストが次のように処理されます。

```mermaid
sequenceDiagram
  participant C as curl
  participant H as Handler（do_GET）
  participant F as handle
  participant D as shop.db
  C->>H: GET /stats/category
  H->>D: sqlite3.connect でつなぐ
  H->>F: handle(conn, パス)
  F->>D: CATEGORY_SQL（JOIN と GROUP BY）
  D-->>F: カテゴリごとの売上
  F-->>H: (200, データ)
  H-->>C: JSON で返す
```

### 設計で使う書き方を小さく試そう

**これから何をするか：** この演習では、`stats_api.py`に、データベースを集計して、結果をJSONで返すAPIを作ります。自分で書くのは、次の3つです。

- `CATEGORY_SQL`：カテゴリ（果物・飲み物）ごとの売上（値段×個数の合計）を、大きい順に取り出すSQL
- `CUSTOMER_SQL`：1人の客の、名前と注文の合計金額を取り出すSQL
- `handle(conn, path)`：パスが`/stats/category`か`/stats/customer/1`かで、どちらのSQLを実行するかを決め、結果を返す

`handle`は、07章01と03で試した`execute`・`fetchall`・`fetchone`と、05章02の`removeprefix`があれば書けます。新しいのは、2つのSQLで使う「**同じ値の行をまとめて、合計する**」書き方です。そこで、SQLの集計の書き方を、先に練習用のデータベースで試します。

集計には、`GROUP BY`と`SUM`を使います。`GROUP BY`は「同じ値の行を1つにまとめる」、`SUM`は「まとめた行の値の合計」です。

```sql title="一般形"
SELECT まとめる列名, SUM(列名) AS 別名   -- まとめた行ごとに合計する（AS で、結果の列に名前を付ける）
FROM 表名
GROUP BY まとめる列名                    -- 同じ値の行を、1つにまとめる
ORDER BY 別名 DESC;                      -- 付けた名前で並べられる
```

`SUM(列名 * 列名)`のように、かっこの中に計算を書くこともできます。

練習用のデータベースにつないで、注文の個数を、客ごとに合計してみます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 07-db/01-sql/make_db.py
python -m sqlite3 07-db/data/shop.db
```

```sql
SELECT customer_id, SUM(quantity) FROM orders GROUP BY customer_id;
SELECT customer_id, SUM(quantity) AS total FROM orders GROUP BY customer_id ORDER BY total DESC;
```

```text
(1, 4)
(2, 7)
(3, 12)
(3, 12)
(2, 7)
(1, 4)
```

| SQL | すること | 設計のどこで使うか |
|---|---|---|
| 1つ目 | `customer_id`が同じ注文の行を1つにまとめ、`quantity`（個数）を合計する。客1は4個、客2は7個、客3は12個 | `CUSTOMER_SQL`の「客ごとに合計する」 |
| 2つ目 | 合計に`AS total`で名前を付け、その名前で大きい順（`DESC`）に並べる | `CATEGORY_SQL`の「売上の大きい順に並べる」 |

`CATEGORY_SQL`では、まとめる列が`products.category`、合計するものが`products.price * orders.quantity`（値段×個数）に変わります。`orders`と`products`の2つの表を使うので、07章02の`JOIN`でつないでから集計します。終わったら、`.quit`で終了します。

**作るファイル：** `07-db/04-review/stats_api.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 07-db/04-review
touch 07-db/04-review/stats_api.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:07-db/04-review/stats_api.py -->
**`07-db/04-review/stats_api.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="07-db/04-review/stats_api.py（ファイル全体の形）"
"""第2部のまとめ：データベースを集計して、結果を JSON で返す API。"""
import json
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8010
DB = "07-db/data/shop.db"

CATEGORY_SQL = ...  # 自分で書く（SQL を、3つの " で囲んだ文字列で）

CUSTOMER_SQL = ...  # 自分で書く（SQL を、3つの " で囲んだ文字列で）


def handle(conn, path):
    """パスに合わせて SQL を実行し、(ステータスコード, JSON にするデータ) を返す。"""
    ...  # 自分で書く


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

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""第2部のまとめ：データベースを集計して、結果を JSON で返す API。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. 次の値を、**自分で考えて**書きます：`CATEGORY_SQL`、`CUSTOMER_SQL`（SQLを、3つの`"`で囲んだ文字列として書きます。中身は「書き方のヒント」を見ます）
5. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `handle(conn, path)` | パスに合わせて SQL を実行し、(ステータスコード, JSON にするデータ) を返す。 |

6. クラス`Handler`を作ります。クラス全体を、形のとおりに打ち込みます（自分で書くところはありません）。

    `db_path = DB`のように、クラスの中でメソッドの外に書いた変数は、クラスの属性になります。どのインスタンスからも`self.db_path`で読めます（テストでは、別のデータベースへ差しかえられるようにしています）。`try:`のあとの`finally:`の中は、エラーが起きたかどうかに関係なく、最後に必ず実行されます。ここでは、データベースとのつながりを`conn.close()`で必ず閉じています。

7. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `CATEGORY_SQL`：カテゴリごとの売上（値段×個数の合計）を、売上の大きい順に取り出す SQL を書く。ヒント：`orders` と `products` を JOIN し、`GROUP BY products.category`、`SUM(products.price * orders.quantity)`
- `CUSTOMER_SQL`：1人の客（`id` は ? で受け取る）の、名前と、注文の合計金額を取り出す SQL を書く
- `handle`：パスが `/stats/category` なら、`CATEGORY_SQL` の結果を `fetchall()` で取り出す。`{"category": カテゴリ, "sales": 売上}` の辞書のリストにして、200で返す
- `handle`：パスが `/stats/customer/` で始まれば、その後ろを客の `id` にする（`path.removeprefix("/stats/customer/")`。05章02で試しました）。どちらでもなければ 404
- `handle`：`CUSTOMER_SQL` を `customer_id` で実行し（`fetchone()` で名前と合計の組を受け取る）、名前が None（その客がいない）なら 404 を返す。いれば `(200, {"name": 名前, "total": 合計})` を返す
<!-- /design -->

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
