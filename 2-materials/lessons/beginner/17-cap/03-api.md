---
id: B01-CAP-003
title: APIを作ろう
level: 初級
area: 総合プロジェクト
required: true
time_min: 50
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
sources:
  - title: "Python ドキュメント：http.server"
    url: "https://docs.python.org/ja/3/library/http.server.html"
  - title: "MDN：HTTP リクエストメソッド"
    url: "https://developer.mozilla.org/ja/docs/Web/HTTP/Reference/Methods"
---

# APIを作ろう

## このページでできるようになること

- 送られてきたデータを、サーバーで確かめられる
- GETとPOSTのAPIを作り、データベースの層とつなげられる
- 正しいステータスコード（200・201・400・404）を返せる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `17-cap/app/server.py` | 自分で作る（`B01-CAP-003-H1`） |
| `17-cap/app/notes_db.py` | CAP-002で作ったファイル。APIから使う |

!!! mydiagram "今回の構成図"

    17章の最初に描いた自分の構成図（`17-cap/01-design/architecture.drawio`）を開いて、横に置こう。

    - 今回作るのは、図のAPI（server.py）です
    - 図のブラウザからAPIへの矢印に、GET /api/notes と POST /api/notes を書きこもう

## まずイメージをつかもう

APIの層は、お店の受付です。注文（リクエスト）を受け取り、中身を確かめ、問題なければ奥（データベースの層）に回し、結果を返します。

```mermaid
flowchart TB
  R["POST /api/notes"] --> J{"JSONとして<br>読める？"}
  J -- "いいえ" --> E1["400<br>JSONの形が正しくありません"]
  J -- "はい" --> V{"validate<br>ルールに合う？"}
  V -- "いいえ" --> E2["400<br>エラーの文"]
  V -- "はい" --> A["add_note"] --> OK["201<br>追加した id を返す"]
```

## 仕組みを知ろう

### validate関数

`validate`は、問題があれば**エラーの文**を、なければ`None`を返します。

| 書き方 | 意味 |
|---|---|
| `isinstance(x, str)` | `x`が文字列かどうか |
| `isinstance(x, int)` | `x`が整数かどうか |
| `len(title.strip())` | 前後の空白を除いた文字数 |
| `1 <= n <= 100` | `n`が1以上100以下かどうか |

`validate`は、次の順に調べて、最初に見つかった問題を返します。

```mermaid
flowchart TD
  D["data"] --> A{"辞書？"}
  A -->|"いいえ"| E["エラーの文を返す"]
  A -->|"はい"| T{"title は文字列で<br>空白を除いて1〜100文字？"}
  T -->|"いいえ"| E
  T -->|"はい"| M{"minutes は bool でない整数で<br>1〜1440？"}
  M -->|"いいえ"| E
  M -->|"はい"| N["None を返す（問題なし）"]
```

注意：Pythonでは`True`と`False`も`int`の仲間です（`isinstance(True, int)`は`True`）。`"minutes": true`のようなJSONを防ぐため、`bool`を先に除きます。

### サーバーとデータベースの層をつなぐ

```python
conn = notes_db.connect(self.db_path)
try:
    ...  # notes_db の関数を使う
finally:
    conn.close()  # エラーが起きても、必ず接続を閉じる
```

`try`と`finally`を使うと、途中でエラーが起きても、`finally`の中は必ず実行されます。

## コードを読もう

**作るファイル：** `17-cap/app/server.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 17-cap/app
touch 17-cap/app/server.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:17-cap/app/server.py -->
**`17-cap/app/server.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="17-cap/app/server.py（ファイル全体の形）"
"""学習メモアプリのAPIサーバー。画面のファイル（static/）も配る。"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import notes_db

PORT = 8005
STATIC = Path(__file__).resolve().parent / "static"
FILES = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
    "/app.js": ("app.js", "text/javascript; charset=utf-8"),
}


def validate(data):
    """送られてきたメモを確かめる。問題があればエラーの文、なければ None を返す。"""
    ...  # 自分で書く


class Handler(BaseHTTPRequestHandler):
    db_path = notes_db.DB_PATH

    def send_body(self, status, body, content_type):
        """body（バイト列）を、ステータスコードと種類（Content-Type）を付けて返す。"""
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, status, data):
        """data をJSONにして返す。"""
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_body(status, body, "application/json; charset=utf-8")

    def do_GET(self):
        """GET のリクエストに答える。FILES にあるパス → 画面のファイル、/api/notes → メモの一覧と合計時間、それ以外 → 404。"""
        ...  # 自分で書く

    def do_POST(self):
        """POST /api/notes で届いた JSON を確かめ、メモを追加する。それ以外のパス → 404。"""
        ...  # 自分で書く


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"http://127.0.0.1:{PORT} で待ち受けています（Ctrl + C で止める）")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n止めました")
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""学習メモアプリのAPIサーバー。画面のファイル（static/）も配る。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `validate(data)` | 送られてきたメモを確かめる。問題があればエラーの文、なければ None を返す。<br>・`data` は辞書であること<br>・`title` は文字列で、前後の空白を除いて1〜100文字<br>・`minutes` は整数（`int`）で、1〜1440（1日の分数） |

5. クラス`Handler`を作ります（1行目は`class Handler(BaseHTTPRequestHandler):`）。

    次のメソッドを、**中身を自分で考えて**書きます。

    | メソッド | すること |
    |---|---|
    | `Handler.do_GET()` | GET のリクエストに答える。FILES にあるパス → 画面のファイル、`/api/notes` → メモの一覧と合計時間、それ以外 → 404。 |
    | `Handler.do_POST()` | `POST /api/notes` で届いた JSON を確かめ、メモを追加する。それ以外のパス → 404。 |

    それ以外（`db_path`、`send_body`、`send_json`）は、形のとおりに打ち込みます。どのメソッドも、`class Handler`の中（4文字下げ）に並べます。

6. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `validate`：`title` が文字列でない、または前後の空白を除いて空・100文字より長いときは、`"title は1〜100文字で入力してください"` を返す
- `validate`：`minutes` が整数でない、または1〜1440の範囲の外のときは、`"minutes は1〜1440の整数で入力してください"` を返す。注意：`True / False` も `int` の仲間なので、`bool` は除く
- `Handler.do_GET`：`self.path` が `FILES` にあれば、`name, content_type = FILES[self.path]` で、ファイル名と種類を取り出す。画面のファイルは `(STATIC / name).read_bytes()` で読み、`send_body` で返す
- `Handler.do_GET`：データベースからメモの一覧と合計時間を取り出し、`{"notes": [...], "total_minutes": 合計}` をステータス200で返す
- `Handler.do_POST`：パスが `/api/notes` でなければ、404 と `{"error": "見つかりません"}` を返して終わる
- `Handler.do_POST`：届いたデータの長さは `int(self.headers.get("Content-Length", 0))`、中身は `self.rfile.read(長さ)`。`json.loads` で辞書に戻す。JSON として読めなければ（`json.JSONDecodeError`）400 を返す
- `Handler.do_POST`：`validate(data)` でエラーがあれば、ステータス400で `{"error": エラーの文}` を返す。問題がなければ、`title` の前後の空白を除いてデータベースに追加し、ステータス201で `{"id": 追加したid}` を返す
<!-- /design -->

`17-cap/app/server.py`の`do_GET`の最初の部分（`FILES`を配るところ）と、`do_POST`の最初の部分を読みます。

!!! question "読んで説明しよう　`B01-CAP-003-Q1`"

    1. `do_POST`の`length = int(self.headers.get("Content-Length", 0))`は、何のためにあるでしょうか。
    2. JSONとして読めないデータが送られてきたとき、サーバーはどうしていますか。もしこの部分がなかったら、どうなるでしょうか。

## 自分で書いてみよう　`B01-CAP-003-H1`

```bash
python check.py B01-CAP-003-H1
```

## 結果を確認しよう

```text
✅ 1 入力を確かめる
✅ 2 一覧を返す
✅ 3 メモを追加する
✅ 4 おかしな入力は400

合格：4/4。Claudeと答え合わせをしてみよう。
```

合格したら、サーバーを起動して、06章と同じように`curl`で試します。

```bash
python 17-cap/app/server.py
```

別のターミナルで実行します。

```bash
curl -i -X POST http://127.0.0.1:8005/api/notes -H "Content-Type: application/json" -d '{"title": "SQLのJOIN", "minutes": 30}'
curl -X POST http://127.0.0.1:8005/api/notes -H "Content-Type: application/json" -d '{"title": "", "minutes": 30}'
curl http://127.0.0.1:8005/api/notes
```

`-X POST`は、POSTのリクエストを送る指定です（書かなければGET）。`-H`は見出し（ヘッダー）、`-d`は送る本文です。

```text
HTTP/1.0 201 Created
…
{"error": "title は1〜100文字で入力してください"}
{"notes": [{"id": 1, "title": "SQLのJOIN", "minutes": 30, "created_at": "2026-12-21 11:19:41"}], "total_minutes": 30}
```

CAP-002で試したメモが残っていれば、それも一覧に出ます。確かめたら、サーバーを`Ctrl + C`で止めて、コミットします。

```bash
git add 17-cap/app/server.py
git commit -m "Add notes API with input validation"
```

!!! question "考えてみよう　`B01-CAP-003-Q2`"

    おかしな入力に`400`ではなく`500`を返したり、エラーで止まって何も返さなかったりすると、APIを使う側（画面を作る人）は、どんなことに困るでしょうか。

## Claudeと答え合わせしよう

```text
B01-CAP-003-Q2
私の考え：
（ここに書く）
```

エラーが出て分からないときは、Claude Codeにエラー調査の相棒になってもらいましょう。

```text
B01-CAP-003-H1 の check.py で、次のエラーが出ました：（エラーを貼る）
私は、原因は（自分の考え）だと思います。
答えのコードは書かずに、どこを確かめればよいか、ヒントをください。
```

!!! essential "ここが大事"

    - サーバーは、受け取ったデータを必ず確かめてから使う
    - 結果に合ったステータスコードを返す（成功201、入力の間違い400）
    - 接続は`finally`で必ず閉じる

## よくあるつまずき

| 症状 | 原因と対処 |
|---|---|
| `Address already in use` | 前に起動したサーバーが残っています。`Ctrl + C`で止めるか、06章の`lsof`で探します |
| `ModuleNotFoundError: No module named 'notes_db'` | `server.py`は、`app`フォルダの`notes_db.py`を読みます。ファイルの場所を確認します |
| 日本語が`\u5b66`のように表示される | `json.dumps`の`ensure_ascii=False`を確認します（`send_json`は設定済み） |

!!! next "次のレベル"

    中級では、FastAPIなどのフレームワークで、入力の確認やAPIの説明書（OpenAPI）を自動で作る方法を学びます。
