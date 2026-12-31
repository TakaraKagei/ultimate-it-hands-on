---
id: B01-WEB-003
title: APIとJSON
level: 初級
area: Web・アプリケーション
required: true
time_min: 105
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

```json title="一般形"
{"キー": 値, "キー": 値}
[値, 値, 値]
```

`{ }`は、キーと値の組の集まり（Pythonの辞書）、`[ ]`は、値の並び（Pythonのリスト）です。キーと文字の値は、必ず`"`（ダブルクォート）で囲みます。値には、文字・数・`true`／`false`・`null`（何もない）・`{ }`・`[ ]`を書けます。JSONには、コメントは書けません。たとえば、商品の一覧は次のようになります。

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

`06-web/03-api/server.py`の中心部分です。06章01の`hello_server.py`と同じく、`BaseHTTPRequestHandler`を継承したクラスの`do_GET`で、パスを見て返すものを選びます。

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

    def do_GET(self):
        if self.path == "/api/hello":
            self.send_json(200, {"message": "こんにちは"})
        elif self.path == "/api/items":
            ...  # 果物の一覧を返す（このあと自分で書く）
        else:
            ...  # 404 を返す（このあと自分で書く）
```

`...`は「まだ書いていない」という印です。`send_json`は、06章01の`do_GET`の後半（レスポンスを送る部分）を、メソッドにまとめたものです。同じクラスの中のメソッドは、`self.send_json(...)`のように`self.`を付けて呼びます。

| 部分 | 意味 |
|---|---|
| `do_GET` | GETリクエストが来たときに呼ばれる関数 |
| `self.path` | リクエストされたパス（`/api/hello`など） |
| `json.dumps` | Pythonのデータを、JSONの文字列にする（下で試します） |
| `Content-Type` | 中身の種類を知らせるヘッダー（03章） |

対話モード（`python`）で、`json.dumps`を試してみます。

`json`モジュールの`json.dumps(データ)`は、Pythonの辞書やリストを、JSONの文字列にします（05章03の`json.loads`の逆です）。`ensure_ascii=False`を付けると、日本語を`\u3053`のような形にせず、そのまま書きます。

```pycon
>>> import json
>>> json.dumps({"message": "こんにちは"})
'{"message": "\\u3053\\u3093\\u306b\\u3061\\u306f"}'
>>> json.dumps({"message": "こんにちは"}, ensure_ascii=False)
'{"message": "こんにちは"}'
>>> json.dumps([{"id": 1, "name": "りんご"}], ensure_ascii=False)
'[{"id": 1, "name": "りんご"}]'
```

試し終わったら、`exit()`で対話モードを終わります。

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

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="06-web/03-api/server.py（ファイル全体の形）"
"""果物の値段を返す、小さなAPIサーバー。"""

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

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""果物の値段を返す、小さなAPIサーバー。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. クラス`Handler`と、動かして確かめる部分を書きます。`do_GET`の中身（形で`...  # 自分で書く`になっているところ）を、自分で考えて書きます。それ以外は、形のとおりに打ち込みます。`do_GET`は`send_json`と同じ深さ（4文字下げ）で、`class Handler`の中に書きます。

    `Ctrl`＋`C`を押すと、Pythonは`KeyboardInterrupt`というエラーを起こして、プログラムを止めます。`try`と`except KeyboardInterrupt:`で受け止めると、エラーの長い表示を出さずに、「止めました」と表示して終われます（`try`と`except`は02章01で試しました）。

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

        ```bash title="一般形"
        lsof -nP -iTCP:ポート番号 -sTCP:LISTEN   # そのポートで待ち受けているプロセスを表示する
        ```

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

### 設計で使う書き方を小さく試そう

**これから何をするか：** このあと`router.py`に、APIの「ルーター」を作ります。ルーターは、届いたリクエスト（`GET /notes/3`など）を見て、どの関数を呼ぶかを決める部品です。自分で書くのは、次の2つです。

- `match(pattern, path)`：パス`/notes/3`が、パスの形`/notes/{id}`に合うかを調べる。合えば、`{id}`の部分を取り出した辞書`{"id": "3"}`を返し、合わなければ`None`を返す
- `Router.dispatch(method, path)`：対応表`routes`を上から見て、メソッドとパスが合う関数を呼び、`(200, 結果)`を返す。パスは合ってもメソッドが違えば405、どれにも合わなければ404を返す

そのために必要な書き方を、対話モードで試しておきます。

| 順 | 試すこと | 設計のどこで使うか |
|---|---|---|
| 1 | パスを部品に分けて、同じ位置どうしを比べる | `match`で、`/notes/{id}`と`/notes/3`を部品ごとに比べる |
| 2 | `{id}`から名前だけを取り出す | `match`で、`{`と`}`で囲まれた部品か調べ、名前`id`を取り出す |
| 3 | 辞書を引数として渡す | `dispatch`で、`match`が返した辞書を、関数の引数にして呼ぶ |
| 4 | 関数の入ったタプルを、分けて取り出す | `dispatch`で、対応表から`(メソッド, パスの形, 関数)`を1つずつ取り出す |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

#### 1. パスを部品に分けて、同じ位置どうしを比べる

**目的：** `match`は、パスの形`/notes/{id}`とパス`/notes/3`を、それぞれ`["notes", "{id}"]`と`["notes", "3"]`に分け、同じ位置の部品どうしを比べます。分け方は02章02、組にする`zip`は04章03で試しました。ここでは、その2つを組み合わせます。

```python title="一般形"
文字列.strip("/").split("/")     # 前後の / を取ってから、/ で分ける
for 変数, 変数 in zip(リスト, リスト):   # 2つのリストの、同じ位置の要素を組にして取り出す
    処理
```

```pycon
>>> p_parts = "/notes/{id}".strip("/").split("/")
>>> a_parts = "/notes/3".strip("/").split("/")
>>> p_parts
['notes', '{id}']
>>> a_parts
['notes', '3']
>>> for p, a in zip(p_parts, a_parts):
...     print(p, a)
...
notes notes
{id} 3
```

| 行 | すること |
|---|---|
| `"/notes/{id}".strip("/").split("/")` | パスの形を部品のリストにする。前後の`/`を取らないと、空の部品ができてしまう |
| `"/notes/3".strip("/").split("/")` | 届いたパスも、同じように部品のリストにする |
| `for p, a in zip(p_parts, a_parts):` | 同じ位置の部品を組にして取り出す。1組目は`notes`と`notes`（同じなので合う）、2組目は`{id}`と`3` |

2組目のように、パスの形の部品が`{id}`なら、どんな値でも合うことにして、その値（`3`）を取り出します。それが次の2です。

#### 2. `{id}`から名前だけを取り出す

**目的：** `match`は、パスの形の部品が`{id}`のように`{`と`}`で囲まれていれば、「ここは値が入る場所」と判断します。そして、`{`と`}`を除いた`id`を辞書のキーにして、届いた値を入れます。

```python title="一般形"
文字列.startswith("{") and 文字列.endswith("}")   # { で始まり、} で終わるか
文字列[1:-1]                                      # 最初と最後の1文字を除く
```

```pycon
>>> p = "{id}"
>>> p.startswith("{") and p.endswith("}")
True
>>> p[1:-1]
'id'
>>> "notes".startswith("{")
False
```

| 行 | すること |
|---|---|
| `p.startswith("{") and p.endswith("}")` | 値が入る場所の部品か調べる |
| `p[1:-1]` | 2文字目から、最後の1文字の手前までを切り出す（`-1`は後ろから1つ目）。`{id}`から`id`が取り出せる |
| `"notes".startswith("{")` | ふつうの部品は`False`。このときは、届いた部品と同じ文字かを比べる |

#### 3. 辞書を引数として渡す

**目的：** `match`が返した辞書`{"note_id": "2"}`を使って、`get_note(note_id="2")`のように関数を呼びます。関数ごとに引数の名前は違うので、辞書をそのまま引数にできる書き方を使います。

```python title="一般形"
関数(**辞書)   # 辞書のキーを引数の名前、値を引数の値として渡す
```

```pycon
>>> def greet(name, time):
...     return f"{time}の{name}さん、こんにちは"
...
>>> params = {"name": "太郎", "time": "朝"}
>>> greet(**params)
'朝の太郎さん、こんにちは'
>>> def hello():
...     return "やあ"
...
>>> hello(**{})
'やあ'
```

| 行 | すること |
|---|---|
| `greet(**params)` | `greet(name="太郎", time="朝")`と同じ意味になる |
| `hello(**{})` | 空の辞書なら、引数なしで呼ぶのと同じ。`/notes`のように`{}`のないパスでは、`match`が空の辞書を返すので、この形になる |

#### 4. 関数の入ったタプルを、分けて取り出す

**目的：** 対応表`routes`は、`(メソッド, パスの形, 関数)`のタプルのリストです。`dispatch`は、これを`for`で1つずつ取り出し、メソッドとパスが合えば、その関数を呼びます。関数も値なので、タプルに入れておけます（04章08）。

```pycon
>>> routes = [("GET", "/hello", hello)]
>>> for r_method, pattern, func in routes:
...     print(r_method, pattern, func())
...
GET /hello やあ
```

| 行 | すること |
|---|---|
| `routes = [("GET", "/hello", hello)]` | 対応表を1行だけ作る。3つ目は、3で作った関数`hello`そのもの（かっこを付けない） |
| `for r_method, pattern, func in routes:` | タプルを3つに分けながら取り出す（01章02） |
| `func()` | 取り出した関数を呼ぶ。`dispatch`では、ここを`func(**params)`にする |

試し終わったら、`exit()`で対話モードを終わります。

`@router.route("GET", "/notes")`は、04章08の`@book.command("hello")`と同じ形のデコレーターです。違うのは、引数が「メソッドとパスの形」の2つになっていることだけです。

### 書いてみよう

**作るファイル：** `06-web/03-api/router.py`（作業フォルダ`1-workspace`の中）

空のファイルを作ります。`06-web/03-api`は、H1で作りました。まだない人（前の演習を飛ばした人など）は、先に`mkdir -p 06-web/03-api`でフォルダを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
touch 06-web/03-api/router.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら書きます。

<!-- design:06-web/03-api/router.py -->
**`06-web/03-api/router.py`の設計**

ファイル全体は、次の形になります。`...  # STEP 1で書く`と`...  # STEP 2で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。`dispatch`は`class Router:`の中（4文字下げ）、`match`はクラスの外（下げない）です。

```python title="06-web/03-api/router.py（ファイル全体の形）"
"""Web フレームワークの心臓部「ルーター」を自分で作る。"""


def match(pattern, path):
    """パスがパスの形に合えば、{} の部分を取り出した辞書を、合わなければ None を返す。"""
    ...  # STEP 1で書く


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

    def dispatch(self, method, path):
        """リクエストに合う関数を呼び、(ステータスコード, 結果) を返す。"""
        ...  # STEP 2で書く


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

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # STEP 1で書く`などの行を消して、そこに中身を書きます。

自分で書く2つの関数は、次のことをします。

| 関数 | すること |
|---|---|
| `match(pattern, path)` | パスがパスの形に合えば、`{}` の部分を取り出した辞書を、合わなければ None を返す。 例：`match("/notes/{id}", "/notes/3")` → `{"id": "3"}`、`match("/notes/{id}", "/users/3")` → None |
| `Router.dispatch(method, path)` | リクエストに合う関数を呼び、(ステータスコード, 結果) を返す。 |

**書き方のヒント**（迷ったときに読みます）

- `match`：`pattern` と `path` を、前後の「/」を取ってから「/」で分ける（`strip("/").split("/")`）。区切りの数が違えば None を返す
- `match`：空の辞書 `params` を用意し、`zip` で2つのリストの部品を1つずつ組にして（`p` と `a`）比べる
- `match`：`p` が `"{id}"` のような形なら、`params["id"] = a` とする（`{` と `}` を除いた名前は `p[1:-1]`）。そうでなければ、`p` と `a` が同じときだけ合う（違えば None を返す）。全部の部品を見終わったら `params` を返す
- `Router.dispatch`：最初に `path_found = False` とする。`self.routes` の `(メソッド, パスの形, 関数)` を `for` で1つずつ見る
- `Router.dispatch`：`match(パスの形, path)` が None なら、次の行へ（`continue`）。None でなければ、「パスは合った」と覚えておく（`path_found = True`）
- `Router.dispatch`：メソッドも合えば、関数に `params` を渡して呼び（`func(**params)`）、`(200, 結果)` を返す
- `Router.dispatch`：`for` が終わったら、`path_found` が `True` なら `(405, "Method Not Allowed")` を返す。そうでなければ `(404, "Not Found")` を返す。この部分は、インデントを`for`と同じ深さに戻して書く
<!-- /design -->

次の順番で、1つ書くごとに`check.py`で確かめながら進めます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-WEB-003-H2
```

| STEP | 書くもの | ✅になるもの |
|---|---|---|
| 1 | 上の形を全部打ち込み、`match`の中身を書く | 1 パスの形に合わせる |
| 2 | `dispatch`の中身を書く | 2 関数を呼ぶ、3 404と405 |

STEP 1では、`dispatch`がまだ`...`なので、2と3は❌になります。それで正しい状態です。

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
