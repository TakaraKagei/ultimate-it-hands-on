---
id: B01-WEB-003
title: APIとJSON
level: 初級
area: Web・アプリケーション
required: true
time_min: 65
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
sources:
  - title: "MDN：JSON の操作"
    url: "https://developer.mozilla.org/ja/docs/Learn_web_development/Core/Scripting/JSON"
  - title: "Python ドキュメント：http.server"
    url: "https://docs.python.org/ja/3/library/http.server.html"
  - title: "MDN：HTTP レスポンスステータスコード"
    url: "https://developer.mozilla.org/ja/docs/Web/HTTP/Reference/Status"
---

# APIとJSON

## このページでできるようになること

- APIが何のためにあるか説明できる
- JSON・CSV・YAMLの違いと使い分けを説明できる
- PythonでAPIサーバーを動かし、`curl`でリクエストできる
- 「ポートが使われている」エラーの原因を調べられる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `06-web/03-api/server.py` | 自分で作る（`B01-WEB-003-H1`） |
| `06-web/03-api/router.py` | 自分で作る（`B01-WEB-003-H2`） |

## まずイメージをつかもう

レストランの注文票には、決まった書き方があります。客は厨房の中を知らなくても、注文票に書けば料理が出てきます。

**API**は、プログラムどうしがやり取りするための「注文票の決まり」です。「`/api/items`にGETすると、果物の一覧をJSONで返す」のように決めておけば、フロントエンド・スマホアプリ・別のサーバーのどれからでも、同じAPIを使えます。

```mermaid
sequenceDiagram
  participant C as クライアント（curl・ブラウザ・アプリ）
  participant A as APIサーバー（Python）
  C->>A: GET /api/items
  A->>C: 200 OK ＋ JSON [{"name": "りんご", ...}, ...]
  C->>A: GET /api/nothing
  A->>C: 404 Not Found ＋ JSON {"error": "見つかりません"}
```

## 仕組みを知ろう

### JSON

**JSON**は、データを文字で表す形式です。PythonのリストやJSの配列、辞書とよく似ています。

```json
[
  {"id": 1, "name": "りんご", "price": 150},
  {"id": 2, "name": "バナナ", "price": 100}
]
```

### データ形式の使い分け

| 形式 | 例 | よく使う場面 |
|---|---|---|
| JSON | `{"name": "りんご", "price": 150}` | APIのやり取り |
| CSV | `name,price`（1行目）、`りんご,150`（2行目） | 表のデータ、Excelとのやり取り |
| YAML | `name: りんご`（1行目）、`price: 150`（2行目） | 設定ファイル（10章のGitHub Actionsなど） |

### REST

URLで「何を」、メソッドで「どうする」を表すAPIの設計の考え方を**REST**と呼びます。

| メソッド | URL | 意味 |
|---|---|---|
| GET | `/api/items` | 一覧を取得する |
| POST | `/api/items` | 新しく追加する |
| GET | `/api/items/1` | id=1を取得する |
| DELETE | `/api/items/1` | id=1を削除する |

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>API | プログラムどうしがやり取りするための窓口・決まり |
| <span class="term-star">★</span>JSON | データを文字で表す形式。APIでよく使う |
| <span class="term-star">★</span>HTTPリクエスト / レスポンス | クライアントからのお願い / サーバーからの返事 |
| <span class="term-star">★</span>ステータスコード | レスポンスの結果を表す番号（200、404など） |
| ☆REST | URLとメソッドで操作を表すAPIの設計の考え方 |

## コードを読もう

`06-web/03-api/server.py`の中心部分です。

```python
class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, data):
        """data をJSONにして、ステータスコード status で返す。"""
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        ...

    def do_GET(self):
        if self.path == "/api/hello":
            self.send_json(200, {"message": "こんにちは"})
        elif self.path == "/api/items":
            # TODO 1
        else:
            # TODO 2
```

| 部分 | 意味 |
|---|---|
| `do_GET` | GETリクエストが来たときに呼ばれる関数 |
| `self.path` | リクエストされたパス（`/api/hello`など） |
| `json.dumps` | Pythonのデータを、JSONの文字列にする |
| `Content-Type` | 中身の種類を知らせるヘッダー（03章） |

!!! question "読んで説明しよう　`B01-WEB-003-Q1`"

    - `/api/hello`にリクエストすると、どんなステータスコードと本文が返るでしょうか。
    - `send_json`という関数を作っておくと、どんなよいことがあるでしょうか。

## 動かしてみよう

### STEP 1：サーバーを起動する

**作るファイル：** `06-web/03-api/server.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 06-web/03-api
touch 06-web/03-api/server.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="06-web/03-api/server.py"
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
        if self.path == "/api/hello":
            self.send_json(200, {"message": "こんにちは"})
        elif self.path == "/api/items":
            # TODO 1: 果物の一覧 ITEMS を、ステータスコード200で返そう
            # ヒント：上の /api/hello と同じように send_json を使う
            ...
        else:
            # TODO 2: それ以外のパスには、ステータスコード404と
            #         {"error": "見つかりません"} を返そう
            ...


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"http://127.0.0.1:{PORT} で待ち受けています（Ctrl + C で止める）")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n止めました")
```

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 06-web/03-api/server.py
```

**確認：** `http://127.0.0.1:8001 で待ち受けています`と表示されれば成功です。サーバーは動き続けるので、このターミナルはそのままにします。

### STEP 2：別のターミナルからリクエストする

新しいターミナルを開いて、次を実行します。

```bash
curl http://127.0.0.1:8001/api/hello
```

**確認：** 次のように表示されれば成功です。

```text
{"message": "こんにちは"}
```

サーバー側のターミナルにも、リクエストの記録（ログ）が表示されます。

```text
127.0.0.1 - - [21/Dec/2026 10:41:25] "GET /api/hello HTTP/1.1" 200 -
```

## 自分で書いてみよう　`B01-WEB-003-H1`

骨組みの`...`の部分を、自分で書きます。

- TODO 1：`/api/items`に、`ITEMS`をステータスコード200で返す
- TODO 2：それ以外のパスに、ステータスコード404と`{"error": "見つかりません"}`を返す

書き換えたら、サーバーを`Ctrl`＋`C`で止めて、もう一度起動します（変更は起動し直すまで反映されません）。

```bash
curl http://127.0.0.1:8001/api/items
curl -i http://127.0.0.1:8001/api/nothing
```

`-i`は、ヘッダーも表示するオプションです。

## 結果を確認しよう

サーバーを止めてから、動作確認スクリプトを実行します。

```bash
python check.py B01-WEB-003-H1
```

```text
✅ 1 helloを返す
✅ 2 果物の一覧を返す
✅ 3 ないページは404

合格：3/3。Claudeと答え合わせをしてみよう。
```

## エラーを読んでみよう　`B01-WEB-003-R1`

サーバーを起動したまま、別のターミナルで、もう一度同じサーバーを起動してみます。

```bash
python 06-web/03-api/server.py
```

```text
    self.socket.bind(self.server_address)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
OSError: [Errno 48] Address already in use
```

Linux・WSL2では`[Errno 98]`と表示されます。

!!! question "調べてみよう　`B01-WEB-003-R1`"

    1. `Address already in use`は、どんな意味でしょうか。03章の「ポート」を使って説明してください。
    2. 8001番ポートを使っているプロセスを調べるには、次のコマンドを使います。表示から何が分かりますか。

        ```bash
        lsof -nP -iTCP:8001 -sTCP:LISTEN
        ```

    3. このエラーを解決する方法を、2つ考えてください。

## ルーターを自分で作ろう　`B01-WEB-003-H2`

H1では、`do_GET`の中で`if self.path == …`と書いて、パスごとに処理を分けました。パスが増えると、この`if`はどんどん長くなります。FlaskやFastAPIのようなWebフレームワークは、「メソッドとパスの形」と「呼ぶ関数」の対応表（**ルーター**）で、この問題を解決しています。その中身を自分で作ります。

**作るファイル：** `06-web/03-api/router.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 06-web/03-api
touch 06-web/03-api/router.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="06-web/03-api/router.py"
"""Web フレームワークの心臓部「ルーター」を自分で作る。

Flask の @app.route("/notes/<id>") のように、フレームワークは
「メソッドとパスの形」と「呼び出す関数」の対応表を持っていて、届いたリクエストに合う関数を探して呼びます。
"""


class Router:
    def __init__(self):
        self.routes = []                     # (メソッド, パスの形, 関数) のリスト

    def add(self, method, pattern, func):
        self.routes.append((method, pattern, func))

    def route(self, method, pattern):
        """@router.route("GET", "/notes") のように書くためのデコレーター（完成済み）。"""
        def register(func):
            self.add(method, pattern, func)
            return func
        return register

    @staticmethod
    def match(pattern, path):
        """パスがパスの形に合えば、{} の部分を取り出した辞書を、合わなければ None を返す。

        例：match("/notes/{id}", "/notes/3") → {"id": "3"}
            match("/notes/{id}", "/users/3") → None
        """
        p_parts = pattern.strip("/").split("/")
        a_parts = path.strip("/").split("/")
        if len(p_parts) != len(a_parts):
            return None
        params = {}
        for p, a in zip(p_parts, a_parts):
            # TODO 1: p が "{id}" のような形なら、params["id"] = a とする。
            #         そうでなければ、p と a が同じでないと合わない（None を返す）
            ...
        return params

    def dispatch(self, method, path):
        """リクエストに合う関数を呼び、(ステータスコード, 結果) を返す。"""
        path_found = False
        for r_method, pattern, func in self.routes:
            params = self.match(pattern, path)
            if params is None:
                continue
            path_found = True
            # TODO 2: メソッドも合えば、関数に params を渡して呼び（func(**params)）、(200, 結果) を返そう
            ...
        # TODO 3: パスは合ったがメソッドが違えば 405、パスが1つも合わなければ 404 を返そう
        return ...


router = Router()
NOTES = {"1": "牛乳を買う", "2": "宿題をする"}


@router.route("GET", "/notes")
def list_notes():
    return NOTES


@router.route("GET", "/notes/{note_id}")
def get_note(note_id):
    return NOTES.get(note_id, "（ありません）")


if __name__ == "__main__":
    for method, path in [("GET", "/notes"), ("GET", "/notes/2"), ("DELETE", "/notes/2"), ("GET", "/users")]:
        print(f"{method:<6} {path:<10} → {router.dispatch(method, path)}")
```

骨組みの`...`の部分を、自分で書きます。

- TODO 1：`match`　`/notes/{id}`のような形と、実際のパスを1区切りずつ比べる
- TODO 2：`dispatch`　メソッドも合えば、関数を呼ぶ
- TODO 3：`dispatch`　パスは合うがメソッドが違えば405、どれにも合わなければ404

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-WEB-003-H2
python 06-web/03-api/router.py
```

```text
GET    /notes     → (200, {'1': '牛乳を買う', '2': '宿題をする'})
GET    /notes/2   → (200, '宿題をする')
DELETE /notes/2   → (405, 'Method Not Allowed')
GET    /users     → (404, 'Not Found')
```

ファイルの下のほうにある`@router.route("GET", "/notes/{note_id}")`は、Flaskの`@app.route`と同じ形です。フレームワークの「魔法」に見える部分も、中身は辞書やリストと`for`です。

**確認：** `check.py`で3/3になれば成功です。

## Claudeと答え合わせしよう

```text
B01-WEB-003-R1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - APIは、プログラムどうしのやり取りの窓口。URLとメソッドで何をするか決める
    - APIのデータはJSONでやり取りすることが多い。結果はステータスコードで知らせる
    - 1つのポートで待ち受けられるのは1つのプロセスだけ

## 片付け

起動しているサーバーは、すべて`Ctrl`＋`C`で止めます。

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `curl: (7) Failed to connect` | サーバーを起動しているか。ポート番号が合っているか |
| 書き換えたのに結果が変わらない | サーバーを止めて、起動し直したか |
| 日本語が`\u308a`のように表示される | `json.dumps`の`ensure_ascii=False`を消していないか |

!!! next "次のレベル"

    中級では、FastAPIなどのフレームワークでAPIを作る方法や、POSTでデータを受け取る方法を学びます。
