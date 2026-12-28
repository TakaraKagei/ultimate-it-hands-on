---
id: B01-WEB-003
title: APIとJSON
level: 初級
area: Web・アプリケーション
required: true
time_min: 85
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

!!! mydiagram "今回の構成図"

    06章の最初に描いた自分の構成図（`06-web/01-web/architecture.drawio`）を開いて、横に置こう。

    - 今回作るのは、図のAPIです。リクエストのパスを見て、JSONを返します
    - 図のAPIに、作るパス（/api/hello、/api/items など）を書きこもう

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
            ...  # 果物の一覧を返す（このあと自分で書く）
        else:
            ...  # 404 を返す（このあと自分で書く）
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

`do_GET`は、届いたパスを見て、返すものを選びます。

```mermaid
flowchart TD
  R["GET リクエスト<br>self.path を見る"] --> A{"どのパス？"}
  A -->|"/api/hello"| H["200<br>message: こんにちは"]
  A -->|"/api/items"| I["200<br>ITEMS（果物の一覧）"]
  A -->|"それ以外"| N["404<br>error: 見つかりません"]
```

**作るファイル：** `06-web/03-api/server.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 06-web/03-api
touch 06-web/03-api/server.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:06-web/03-api/server.py -->
**`06-web/03-api/server.py`の設計**

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""果物の値段を返す、小さなAPIサーバー。"""`
2. 使うモジュールを読み込みます。

    ```python
    import json
    from http.server import BaseHTTPRequestHandler, HTTPServer
    ```

3. 決まった値を書きます。

    ```python
    PORT = 8001
    ITEMS = [
        {"id": 1, "name": "りんご", "price": 150},
        {"id": 2, "name": "バナナ", "price": 100},
        {"id": 3, "name": "みかん", "price": 80},
    ]
    ```

4. クラス`Handler`を作ります（1行目は`class Handler(BaseHTTPRequestHandler):`）。

    次のメソッドを、**中身を自分で考えて**書きます。

    | メソッド | すること |
    |---|---|
    | `Handler.do_GET()` | GET のリクエストに答える。`/api/hello` → `{"message": "こんにちは"}`、`/api/items` → ITEMS、それ以外 → 404。 |

    クラスの中の、次の部分は、このまま打ち込みます。

    ```python
    class Handler(BaseHTTPRequestHandler):
        def send_json(self, status, data):
            """data をJSONにして、ステータスコード status で返す。"""
            body = json.dumps(data, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
    ```

5. 最後に、動かして確かめる部分を書きます。ここは、このまま打ち込んでかまいません。

    ```python
    if __name__ == "__main__":
        server = HTTPServer(("127.0.0.1", PORT), Handler)
        print(f"http://127.0.0.1:{PORT} で待ち受けています（Ctrl + C で止める）")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\n止めました")
    ```

**書き方のヒント**（迷ったときに読みます）

- `Handler.do_GET`：どのパスが来たかは `self.path` に入っている。`if / elif / else` でパスごとに分ける
- `Handler.do_GET`：果物の一覧 ITEMS を、ステータスコード200で返す
- `Handler.do_GET`：それ以外のパスには、ステータスコード404と`{"error": "見つかりません"}` を返す
<!-- /design -->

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

設計の`do_GET`のうち、まだ書いていない部分（`/api/items`と、それ以外のパスに404を返す部分）を書き足します。STEP 1で全部書けた人は、そのまま確かめに進みます。

書き足したら、サーバーを`Ctrl`＋`C`で止めて、もう一度起動します（変更は起動し直すまで反映されません）。起動したまま、別のターミナルで次を実行します。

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

`dispatch("GET", "/notes/2")`は、対応表`routes`を上から順に見ていきます。

```mermaid
flowchart TD
  D["dispatch(GET, /notes/2)"] --> N{"routes に<br>次の行がある？"}
  N -->|"はい"| M{"match(パスの形, パス)"}
  M -->|"None：合わない"| N
  M -->|"note_id: 2"| K{"メソッドも同じ？"}
  K -->|"はい"| F["get_note(note_id=2) を呼ぶ<br>(200, 宿題をする)"]
  K -->|"いいえ：パスだけ合った"| N
  N -->|"いいえ：全部見た"| E{"パスが合った行は<br>あった？"}
  E -->|"はい"| X["(405, Method Not Allowed)"]
  E -->|"いいえ"| Y["(404, Not Found)"]
```

**作るファイル：** `06-web/03-api/router.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 06-web/03-api
touch 06-web/03-api/router.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:06-web/03-api/router.py -->
**`06-web/03-api/router.py`の設計**

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""Web フレームワークの心臓部「ルーター」を自分で作る。"""`
2. クラス`Router`を作ります（1行目は`class Router:`）。

    `Router()`で作ったときに、`__init__`で次の属性を用意します。

    | 属性 | 最初の値 | 意味 |
    |---|---|---|
    | `self.routes` | `[]` | (メソッド, パスの形, 関数) のリスト |

    次のメソッドを、**中身を自分で考えて**書きます。

    | メソッド | すること |
    |---|---|
    | `@staticmethod Router.match(pattern, path)` | パスがパスの形に合えば、`{}` の部分を取り出した辞書を、合わなければ None を返す。 例：`match("/notes/{id}", "/notes/3")` → `{"id": "3"}` `match("/notes/{id}", "/users/3")` → None |
    | `Router.dispatch(method, path)` | リクエストに合う関数を呼び、(ステータスコード, 結果) を返す。 |

    クラスの中の、次の部分は、このまま打ち込みます。

    ```python
    class Router:
        def add(self, method, pattern, func):
            self.routes.append((method, pattern, func))

        def route(self, method, pattern):
            """@router.route("GET", "/notes") のように書くためのデコレーター（完成済み）。"""
            def register(func):
                self.add(method, pattern, func)
                return func
            return register
    ```

3. 決まった値を書きます。

    ```python
    router = Router()
    NOTES = {"1": "牛乳を買う", "2": "宿題をする"}
    ```

4. 次の下準備の関数は、このまま打ち込みます。

    ```python
    @router.route("GET", "/notes")
    def list_notes():
        return NOTES

    @router.route("GET", "/notes/{note_id}")
    def get_note(note_id):
        return NOTES.get(note_id, "（ありません）")
    ```

5. 最後に、動かして確かめる部分を書きます。ここは、このまま打ち込んでかまいません。

    ```python
    if __name__ == "__main__":
        for method, path in [("GET", "/notes"), ("GET", "/notes/2"), ("DELETE", "/notes/2"), ("GET", "/users")]:
            print(f"{method:<6} {path:<10} → {router.dispatch(method, path)}")
    ```

**書き方のヒント**（迷ったときに読みます）

- `Router.match`：`pattern` と `path` を、前後の「/」を取ってから「/」で分ける（`strip("/").split("/")`）。区切りの数が違えば None を返す
- `Router.match`：空の辞書 `params` を用意し、`zip` で2つのリストの部品を1つずつ組にして（`p` と `a`）比べる
- `Router.match`：`p` が `"{id}"` のような形なら、`params["id"] = a` とする（`{` と `}` を除いた名前は `p[1:-1]`）。そうでなければ、`p` と `a` が同じときだけ合う（違えば None を返す）
- `Router.dispatch`：`self.routes` の `(メソッド, パスの形, 関数)` を1つずつ見る。`self.match(パスの形, path)` が None でなければ、「パスは合った」と覚えておく（`path_found = True`）
- `Router.dispatch`：メソッドも合えば、関数に `params` を渡して呼び（`func(**params)`）、`(200, 結果)` を返す
- `Router.dispatch`：パスは合ったがメソッドが違えば 405、パスが1つも合わなければ 404 を返す
<!-- /design -->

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
