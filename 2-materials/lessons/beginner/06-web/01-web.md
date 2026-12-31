---
id: B01-WEB-001
title: Webの仕組み
level: 初級
area: Web・アプリケーション
required: true
time_min: 110
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
sources:
  - title: "MDN：URL とは何か"
    url: "https://developer.mozilla.org/ja/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_URL"
  - title: "Chrome DevTools：ネットワーク"
    url: "https://developer.chrome.com/docs/devtools/network?hl=ja"
---

# Webの仕組み

## このページでできるようになること

- 仕組みを構成図に描き、AIのレビューを手がかりに直せる
- URLの各部分の意味を説明できる
- フロントエンドとバックエンドの役割を説明できる
- ブラウザの開発者ツールで、通信の様子を確かめられる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `06-web/01-web/hello_server.py` | 打ち込む（`B01-WEB-001-H2`の準備） |
| `06-web/01-web/mini_web.py` | 自分で作る（`B01-WEB-001-H2`） |
| `06-web/01-web/public/index.html` | 自分で作る（`B01-WEB-001-H2`） |
| `06-web/01-web/architecture.drawio` | 自分で描く（`B01-WEB-001-D1`） |

## まずイメージをつかもう

Webアプリは、レストランに似ています。

| レストラン | Webアプリ | 役割 |
|---|---|---|
| 客席・メニュー表 | **フロントエンド** | 利用者が見て操作する画面（ブラウザで動く） |
| 厨房 | **バックエンド** | データを処理・保存する（サーバーで動く） |
| 食材の倉庫 | **データベース** | データをしまっておく（07章） |
| 注文票 | **API** | フロントエンドとバックエンドのやり取りの窓口 |

```mermaid
flowchart LR
  B["ブラウザ<br>フロントエンド<br>HTML・CSS・JavaScript"] -- "HTTPリクエスト" --> S["Webサーバー<br>バックエンド<br>Python など"]
  S -- "HTTPレスポンス<br>HTML・JSON" --> B
  S <--> D[("データベース")]
```

## まず想像で構成図を描こう　`B01-WEB-001-D1`

この章の仕組みをくわしく学ぶ前に、頭の中にあるイメージを、図にしてみます。まちがえてかまいません。描いた図はClaudeにレビューしてもらって直し、**この章の構成図**として、章の最後まで使います。

**作るファイル：** `06-web/01-web/architecture.drawio`

!!! tip "draw.ioの使い方"

    使い方は、03章の「[まず想像で構成図を描こう](../03-net/01-overview.md)」にまとめてあります。図形には役割の分かる名前を付け、矢印の両端を図形につなぎます。AIに見えている形は、`python diagram.py 06-web/01-web/architecture.drawio`で確かめられます。

### 描くもの

メモを書いて保存できる、小さなWebアプリを考えます。ブラウザで画面を開き、メモを送ると保存されて、一覧に出ます。このアプリの構成を図にします。

描き方は2つから選べます。何も見ずに描きたい人は、1つめのタブだけを読もう。

=== "流れから描く"

    次の流れが、図から読み取れるようにします。

    - ブラウザに、画面（HTML・CSS・JavaScript）が届くまで
    - 画面から送ったメモが、保存されるまで
    - 保存したメモの一覧が、画面に表示されるまで

=== "文章を図に直す"

    次の文章を、図に直そう。太字が図形、「〜に」「〜から」が矢印です。

    1. 利用者の**ブラウザ**は、HTTPで**Webサーバー**にリクエストを送る
    2. Webサーバーは、**静的なファイル**（HTML・CSS・JavaScript）を、そのまま返す
    3. 画面のJavaScriptは、Webサーバーの**API**（/api/notes）に、JSONでメモを送る
    4. APIは、メモを**データベース**に保存する。一覧を求められたら、データベースから読んで、JSONで返す

### 確かめる

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-WEB-001-D1
```

チェックが見るのは、骨組み（だれが、何を通って、どこにつながるか）だけです。足りない部品や、もっと良い置き方は、Claudeに見てもらいます。

### Claudeにレビューしてもらう

```text
B01-WEB-001-D1
architecture.drawio をレビューしてください。「描くもの」の流れに合わないところや、足りない部品を教えてください。答えは言わずに、ヒントからお願いします。
```

言われたことは、すぐに直さないで、どの流れに関係するかを確かめてから直そう。

!!! mydiagram "これが、この章の構成図"

    レビューで直した図を、この章のあいだ使います。このあとのレッスンでは、最初にこの図を開き、「今回学ぶのは図のどこか」を確かめてから進めます。

    このレッスンを読み終えたら、もう一度図を見直そう。分かったことを書きこんだり、まちがいに気づいたところを直したりしてかまいません。

## 仕組みを知ろう

### URL

**URL**は、Web上の場所を表す住所です。

```text
https://example.com:443/beginner/index.html?lang=ja
└─┬─┘   └────┬────┘└┬┘└──────────┬────────┘└──┬──┘
スキーム   ドメイン  ポート      パス          クエリ
```

| 部分 | 意味 |
|---|---|
| スキーム | 通信の方法（`https`など） |
| ドメイン | サーバーの名前（DNSでIPアドレスに変える：03章） |
| ポート | サーバーの中のどのアプリか（HTTPSは443。省略できる） |
| パス | サーバーの中のどのページ・データか |
| クエリ | 追加の条件（検索する言葉など） |

### 静的なページと動的なページ

| 種類 | 説明 | 例 |
|---|---|---|
| 静的 | 用意しておいたファイルを、そのまま返す | この教材サイト |
| 動的 | リクエストのたびに、サーバーがプログラムで中身を作る | 検索結果、SNSのタイムライン |

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>Web | インターネット上で、ページやデータをHTTPでやり取りする仕組み |
| <span class="term-star">★</span>ブラウザ（Browser） | Webページを表示するアプリ |
| <span class="term-star">★</span>Webサーバー | リクエストを受けて、ページやデータを返すプログラム |
| <span class="term-star">★</span>フロントエンド / バックエンド | 利用者が操作する画面側 / サーバーで処理する側 |
| <span class="term-star">★</span>URL | Web上の場所を表す住所 |
| ☆静的サイト | 用意したファイルをそのまま返すサイト |

!!! question "考えてみよう　`B01-WEB-001-Q1`"

    ネットショップで「りんご」を検索すると、検索結果のページが表示されます。

    このとき、フロントエンドとバックエンドは、それぞれ何をしているでしょうか。データベースも登場させて、順番に説明してください。

## やってみよう　`B01-WEB-001-H1`

ブラウザの**開発者ツール**で、ページを表示するときの通信を見てみます。ChromeかEdgeを使います。

1. この教材サイトのトップページを開く。
2. `F12`キー（Macは`Cmd`＋`Option`＋`I`）を押して、開発者ツールを開く。
3. 「Network」（ネットワーク）タブを選ぶ。
4. ページを再読み込みする。

**確認：** 一覧に、HTML・CSS・JavaScript・画像など、たくさんのファイルが表示されれば成功です。1つを押すと、ステータスコード（03章）やヘッダーが見られます。

!!! question "考えてみよう　`B01-WEB-001-Q2`"

    1つのページを表示するのに、なぜたくさんのファイルを受け取っているのでしょうか。「Type」（種類）の列を見て考えてください。

## URLを分解して、小さなWebサーバーを作ろう　`B01-WEB-001-H2`

URLは「どの方法で・どのサーバーの・どの番号の窓口に・何を頼むか」を1行にまとめたものです。URLを自分で分解し、静的なページと動的なページの両方を返す、小さなWebサーバーを作ります。

### まず、いちばん小さなWebサーバーを動かそう

URLを分解する前に、Webサーバーが「パスを受け取って、ステータスコードと本文を返す」ところを、小さなプログラムで確かめます。

03章04で見たとおり、ブラウザは`GET /index.html HTTP/1.1`のように、パスを付けてリクエストを送ります。サーバーは、1行目にステータスコード（`200 OK`、`404 Not Found`など）、次にヘッダー、空の行のあとに本文を付けて返します。

Pythonには、Webサーバーを作るための`http.server`モジュールがあります。使い方は、次のとおりです。

1. `BaseHTTPRequestHandler`というクラスを継承して、自分のクラス（ここでは`Handler`）を作る（継承は04章08で試しました）
2. その中に`do_GET`というメソッドを書く。GETのリクエストが届くたびに、`HTTPServer`がこのメソッドを呼ぶ
3. `do_GET`の中で、届いたパスを見て、レスポンスを送る

`do_GET`の中では、親クラスが用意した次のものを使います。`self`は、届いたリクエスト1つ分のインスタンスです。

| 書き方 | すること |
|---|---|
| `self.path` | 届いたパス（`/menu`など。クエリがあれば`?`から後ろも入る） |
| `self.send_response(ステータスコード)` | 1行目（`HTTP/1.0 404 Not Found`など）を送る |
| `self.send_header(名前, 値)` | ヘッダーを1行送る |
| `self.end_headers()` | ヘッダーの終わり（空の行）を送る |
| `self.wfile.write(バイト列)` | 本文を送る。文字列は`encode`でバイト列にしてから渡す |
| `HTTPServer((IPアドレス, ポート), クラス)` | 待ち受けるサーバーを作る |
| `サーバー.serve_forever()` | リクエストを待ち続ける（`Ctrl+C`で止まる） |

**作るファイル：** `06-web/01-web/hello_server.py`（作業フォルダ`1-workspace`の中）

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 06-web/01-web
touch 06-web/01-web/hello_server.py
```

次の内容を、1行ずつ意味を考えながら打ち込みます。パスが`/`なら200、それ以外なら404を返すサーバーです。

```python title="06-web/01-web/hello_server.py"
from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        print("届いたパス：", self.path)
        if self.path == "/":
            status = 200
            body = "<h1>トップページです</h1>"
        else:
            status = 404
            body = "<h1>ページが見つかりません</h1>"
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    print("http://127.0.0.1:8009/ で待っています（Ctrl+C で止まります）")
    HTTPServer(("127.0.0.1", 8009), Handler).serve_forever()
```

`Content-Length`は本文のバイト数です。日本語は1文字が3バイトなので、文字数ではなく`encode`したあとの`len(data)`を使います（01章03）。

サーバーを起動します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 06-web/01-web/hello_server.py
```

ターミナルをもう1つ開き、`curl -i`でリクエストを送ります。`-i`は、ヘッダーも表示する指定です（03章04）。

```bash
curl -i http://127.0.0.1:8009/
```

```text
HTTP/1.0 200 OK
Server: BaseHTTP/0.6 Python/3.14.6
Date: Wed, 30 Dec 2026 16:18:25 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 33

<h1>トップページです</h1>
```

```bash
curl -i http://127.0.0.1:8009/menu
```

```text
HTTP/1.0 404 Not Found
Server: BaseHTTP/0.6 Python/3.14.6
Date: Wed, 30 Dec 2026 16:18:25 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 42

<h1>ページが見つかりません</h1>
```

`send_response`・`send_header`で送ったものが、1行目とヘッダーになっていることを確かめましょう。`Server`と`Date`のヘッダーは、親クラスが自動で付けます。本文の最後に改行がないので、次のプロンプトが本文のすぐ後ろに続いて表示されることがあります。

!!! question "予想してから試そう"

    `curl -i "http://127.0.0.1:8009/?name=taro"`のステータスコードは、200と404のどちらでしょうか。予想してから実行します。

実行したら、サーバーのターミナルを見ます。

```text
http://127.0.0.1:8009/ で待っています（Ctrl+C で止まります）
届いたパス： /
127.0.0.1 - - [31/Dec/2026 01:18:25] "GET / HTTP/1.1" 200 -
届いたパス： /menu
127.0.0.1 - - [31/Dec/2026 01:18:25] "GET /menu HTTP/1.1" 404 -
届いたパス： /?name=taro
127.0.0.1 - - [31/Dec/2026 01:18:25] "GET /?name=taro HTTP/1.1" 404 -
```

答えは404です。`self.path`には、クエリ（`?name=taro`）も付いたまま届くので、`"/"`と同じになりません。パスとクエリを分けてから判断する必要があります。それが、このあと作る`parse_url`と`make_response`の役割です。`127.0.0.1 - -`で始まる行は、親クラスが自動で表示する記録です。

確かめたら、サーバーのターミナルで`Ctrl+C`を押して止めます。

### URLを分解するWebサーバーを作ろう

`parse_url`は、URLを次のように部品に分けます。

```mermaid
flowchart LR
  U["https://example.com:8443/search?q=it&page=2"] --> S["scheme<br>https"]
  U --> H["host<br>example.com"]
  U --> P["port<br>8443"]
  U --> A["path<br>/search"]
  U --> Q["query<br>q=it&page=2"]
  Q -->|"parse_query"| D["{q: it, page: 2}"]
```

`make_response`は、パスを見て、動的なページと静的なページを作り分けます。

```mermaid
flowchart TD
  R["リクエストのパス"] --> Q{"path は /hello？"}
  Q -->|"はい（動的）"| D["名前を入れて作る<br>こんにちは、太郎さん"]
  Q -->|"いいえ"| F{"public の中に<br>そのファイルがある？"}
  F -->|"はい（静的）"| S["ファイルの中身を<br>そのまま返す"]
  F -->|"いいえ"| N["404"]
```

### 設計で使う書き方を小さく試そう

**これから何をするか：** このあと`mini_web.py`に、小さなWebサーバーを作ります。自分で書くのは、次の3つの関数です。

- `parse_url(url)`：`https://example.com:8443/search?q=it&page=2#top`のようなURLを、スキーム・ホスト・ポート・パス・クエリに分けて辞書にする
- `parse_query(text)`：`q=it&page=2`のようなクエリの文字を、`{"q": "it", "page": "2"}`の辞書にする
- `make_response(path_and_query)`：届いたパスから、返す中身を決める。`/hello`なら名前を入れたあいさつ（動的なページ）、それ以外は`public`フォルダのファイル（静的なページ）

そのために必要な書き方を、対話モードで試しておきます。

| 順 | 試すこと | 設計のどこで使うか |
|---|---|---|
| 1 | URLを前から順に切り分ける | `parse_url`で、URLを部品に分ける |
| 2 | URLの中の日本語を元に戻す | `parse_query`で、`%E5%A4%AA…`のような値を`太郎`に戻す |
| 3 | 先頭の文字を取り除く | `make_response`で、パス`/index.html`から`public`の中のファイルのパスを作る |
| 4 | ないときの値を決めて取り出す | `make_response`で、名前がクエリになければ「ゲスト」にする |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

#### 1. URLを前から順に切り分ける

**目的：** `parse_url`は、URLを前から順に「`#`から後ろを捨てる → `://`でスキームと残りに分ける → 最初の`/`でホストとパスに分ける → `?`でパスとクエリに分ける」と切り分けます。その順番どおりに、1行ずつ試します。

```python title="一般形"
文字列.split(区切り, 1)       # 最初の1か所だけで分ける（2つのリストになる）
前, 区切り, 後ろ = 文字列.partition(区切り)   # 最初の区切りで、3つに分ける（03章04）
```

```pycon
>>> url = "https://example.com:8443/search?q=it#top"
>>> url.split("#")[0]
'https://example.com:8443/search?q=it'
>>> url = url.split("#")[0]
>>> scheme, rest = url.split("://", 1)
>>> scheme
'https'
>>> rest
'example.com:8443/search?q=it'
>>> host_port, slash, path_query = rest.partition("/")
>>> host_port
'example.com:8443'
>>> path_query
'search?q=it'
>>> "/" + path_query
'/search?q=it'
>>> ("/" + path_query).partition("?")
('/search', '?', 'q=it')
```

| 行 | すること |
|---|---|
| `url.split("#")[0]` | `#`で分けた0番目で、`#top`（ページの中の場所）を捨てる。次の行で`url`に入れ直す |
| `scheme, rest = url.split("://", 1)` | 最初の`://`だけで分けて、スキーム（`https`）と残りに分ける |
| `rest.partition("/")` | 最初の`/`で、ホストとポート（`example.com:8443`）と、その後ろに分ける |
| `"/" + path_query` | `partition`は区切りの`/`を取り除いてしまう。パスは`/`で始まる決まりなので、頭に付け直す |
| `("/" + path_query).partition("?")` | `?`で、パス（`/search`）とクエリの文字（`q=it`）に分ける |

`example.com:8443`のホストとポートも、同じように`:`で分けられます。ポートは`int`で数にします。

#### 2. URLの中の日本語を元に戻す

**目的：** `/hello?name=太郎`のようなURLの日本語は、`%E5%A4%AA…`のような形（URLエンコード）で届きます。`parse_query`は、`名前=値`を`=`で分けたあと、値を元の文字に戻してから辞書に入れます。

```python title="一般形"
from urllib.parse import unquote
unquote(URLエンコードの文字)   # %E5%A4%AA… を、元の文字に戻す
```

```pycon
>>> from urllib.parse import unquote
>>> unquote("%E5%A4%AA%E9%83%8E")
'太郎'
>>> "name=%E5%A4%AA%E9%83%8E".partition("=")
('name', '=', '%E5%A4%AA%E9%83%8E')
```

| 行 | すること |
|---|---|
| `unquote("%E5%A4%AA%E9%83%8E")` | URLエンコードされた文字を、`太郎`に戻す |
| `"name=%E5…".partition("=")` | クエリの1組を、名前と値に分ける。`parse_query`では、この値を`unquote`に渡す |

#### 3. 先頭の文字を取り除く

**目的：** 静的なページでは、パス`/index.html`から、`public`フォルダの中のファイル`public/index.html`を探します。そのために、パスの先頭の`/`を取り除いてから、`public`のパスにつなげます。

```python title="一般形"
文字列.lstrip(文字)   # 文字列の左側（先頭）から、その文字を取り除く
```

```pycon
>>> "/index.html".lstrip("/")
'index.html'
>>> from pathlib import Path
>>> Path("public") / "/index.html".lstrip("/")
PosixPath('public/index.html')
```

`/`を取り除いてから`Path("public") /`でつなげると、`public/index.html`になりました。

#### 4. ないときの値を決めて取り出す

**目的：** `/hello?name=太郎`なら「太郎さん」とあいさつしますが、`/hello`だけで名前がないときは「ゲスト」にします。02章04で試した辞書の`get`を、数ではなく文字で使います。

```python title="一般形"
辞書.get(キー, なかったときの値)
```

```pycon
>>> query = {}
>>> query.get("name", "ゲスト")
'ゲスト'
>>> query = {"name": "太郎"}
>>> query.get("name", "ゲスト")
'太郎'
```

クエリが空の辞書なら「ゲスト」、`name`があればその値が取り出せました。

試し終わったら、`exit()`で対話モードを終わります。

設計の`PUBLIC = Path(__file__).parent / "public"`の`__file__`は、実行しているPythonファイル自身のパスが入る変数です。ファイルを実行したときだけ使えます。`パス.parent`はその1つ上のフォルダなので、`PUBLIC`は「`mini_web.py`と同じフォルダの中の`public`」になります。どのフォルダから実行しても、同じ場所を指せます。

### 書いてみよう

**作るファイル**（作業フォルダ`1-workspace`の中）：

- `06-web/01-web/mini_web.py`
- `06-web/01-web/public/index.html`

空のファイルを作ります（`06-web/01-web`は、上で作りました）。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 06-web/01-web/public
touch 06-web/01-web/mini_web.py 06-web/01-web/public/index.html
```

VS Codeのエクスプローラーで作ったファイルを開き、自分で書きます。Pythonのファイルは、設計を見ながら一から書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。それ以外のファイルは、載せてある内容を、1行ずつ意味を考えながら打ち込みます。

<!-- design:06-web/01-web/mini_web.py -->
**`06-web/01-web/mini_web.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="06-web/01-web/mini_web.py（ファイル全体の形）"
"""URL を分解し、静的なページと動的なページを返す、小さな Web サーバー。"""
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import unquote

PORT = 8009
PUBLIC = Path(__file__).parent / "public"     # 静的なファイルを置くフォルダ


def parse_url(url):
    """URL を、部品ごとの辞書に分ける。例："""
    ...  # 自分で書く


def parse_query(text):
    """"q=it&page=2" を {"q": "it", "page": "2"} にする。"""
    ...  # 自分で書く


def make_response(path_and_query):
    """リクエストのパス（例："/hello?name=太郎"）から、(ステータスコード, 本文) を作る。"""
    ...  # 自分で書く


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, body = make_response(self.path)
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    for url in ["https://example.com/", "http://127.0.0.1:8009/hello?name=%E5%A4%AA%E9%83%8E#top"]:
        print(parse_url(url))
    print(f"\nhttp://127.0.0.1:{PORT}/index.html で待っています（Ctrl+C で止まります）")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""URL を分解し、静的なページと動的なページを返す、小さな Web サーバー。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `parse_url(url)` | URL を、部品ごとの辞書に分ける。例： `"https://example.com:8443/search?q=it&page=2#top"` → `{"scheme": "https", "host": "example.com", "port": 8443, "path": "/search", "query": {"q": "it", "page": "2"}}` |
    | `parse_query(text)` | `"q=it&page=2"` を `{"q": "it", "page": "2"}` にする。 |
    | `make_response(path_and_query)` | リクエストのパス（例：`"/hello?name=太郎"`）から、(ステータスコード, 本文) を作る。 |

5. クラス`Handler`を作ります。`hello_server.py`の`Handler`と同じ形です。違うのは、`status`と`body`を、`if`で決める代わりに`make_response(self.path)`で作るところです。

    中身は、形のとおりに打ち込みます。

6. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `parse_url`：まず `url.split("#")[0]` で `#` から後ろを捨てる。次に `split("://", 1)` で `scheme`（`https`）と残りに分ける
- `parse_url`：残りを `partition("/")` で、`host_port`（`example.com:8443`）と、その後ろに分ける。後ろの頭に `"/"` を付け直し、`partition("?")` でパスとクエリの文字に分ける
- `parse_url`：`host_port` が `"example.com:8443"` ならホストとポートに分ける（ポートは `int` にする）。ポートがなければ、`http` なら 80、`https` なら 443
- `parse_url`：`query` には、クエリの文字を `parse_query` で辞書にしたものを入れる
- `parse_query`：空の辞書 `query` を用意し、`text.split("&")` の1つずつ（`pair`）を見る。`pair` が空なら飛ばす（`continue`）
- `parse_query`：`"名前=値"` を「`=`」で分け、値は `unquote` で日本語などに戻して、`query` に入れる
- `make_response`：届くのはパスだけなので、`parse_url("http://localhost" + path_and_query)` のように頭を付けて、`parse_url` で分ける
- `make_response`：パスが `/hello` なら動的なページ。名前（`query` の `"name"`、なければ「ゲスト」）を入れて、`(200, "<h1>こんにちは、〇〇さん</h1>")` を返す
- `make_response`：それ以外は静的なページ。`PUBLIC / パス.lstrip("/")` のファイルがあれば、その中身を200で返す。なければ 404 と「ページが見つかりません」を返す
<!-- /design -->

一度に全部を書かず、次の順番で、1つ書くごとに`check.py`で確かめながら進めます。`check.py`は、関数ごとに✅か❌を表示します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-WEB-001-H2
```

| STEP | 書くもの | ✅になるもの |
|---|---|---|
| 1 | 設計の1〜3（docstring・読み込み・決まった値）と`parse_query` | 3 日本語のクエリ |
| 2 | `parse_url` | 1 URLを分解する、2 ポートを省略したURL |
| 3 | `public/index.html`（下に載せた内容）と`make_response` | 4 静的なページと動的なページ |
| 4 | 設計の5〜6（`Handler`と、動かして確かめる部分） | 下の手順で、ブラウザで確かめる |

STEP 1では、まだ書いていない関数の項目が❌になります。それで正しい状態です。

`public/index.html`は、HTMLで書いたWebページです。HTMLの書き方は、次のレッスン（`B01-WEB-002`）で詳しく学びます。ここでは、形だけを見ておきます。HTMLでは、`<タグ名>中身</タグ名>`のように、中身を**タグ**で囲みます。

```html title="一般形"
<!DOCTYPE html>                       <!-- HTMLのファイルだという印 -->
<html lang="ja">                      <!-- ページ全体（lang は言語） -->
<head>タイトルなど、画面に出ない情報</head>
<body>
  <タグ名>中身</タグ名>               <!-- 画面に出す中身。h1 は見出し、p は段落 -->
  <a href="リンク先">文字</a>         <!-- 押すと、リンク先に移るリンク -->
</body>
</html>
```

`<!--`と`-->`の間は、説明のメモ（コメント）で、画面には出ません。

```html title="06-web/01-web/public/index.html"
<!DOCTYPE html>
<html lang="ja">
<head><meta charset="utf-8"><title>静的なページ</title></head>
<body>
  <h1>これは静的なページです</h1>
  <p>このファイルの中身が、そのまま届きます。何回開いても同じです。</p>
  <p><a href="/hello?name=太郎">動的なページへ</a></p>
</body>
</html>
```

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-WEB-001-H2
python 06-web/01-web/mini_web.py
```

```text
{'scheme': 'https', 'host': 'example.com', 'port': 443, 'path': '/', 'query': {}}
{'scheme': 'http', 'host': '127.0.0.1', 'port': 8009, 'path': '/hello', 'query': {'name': '太郎'}}

http://127.0.0.1:8009/index.html で待っています（Ctrl+C で止まります）
```

ブラウザで次の2つを開き、開発者ツールの「ネットワーク」タブも見てみましょう。

- `http://127.0.0.1:8009/index.html`：`public/index.html`の中身が、そのまま届く（静的なページ）
- `http://127.0.0.1:8009/hello?name=花子`：URLの名前を変えるたびに、中身が変わる（動的なページ）

ターミナルには、届いたリクエストの記録が表示されます。日本語の名前は`%E8%8A%B1…`のような形に変換されて届きます（URLエンコード）。終わったら`Ctrl+C`で止めます。

**確認：** `check.py`で4/4になり、ブラウザで2つのページを開ければ成功です。

## Claudeと答え合わせしよう

```text
B01-WEB-001-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - フロントエンドはブラウザで動く画面、バックエンドはサーバーで動く処理
    - 両者はHTTPでやり取りし、その窓口がAPI
    - URLは、スキーム・ドメイン・ポート・パス・クエリでできている

!!! next "次のレベル"

    中級では、Cookieやセッションでログイン状態を保つ仕組みや、Webアプリの構成を学びます。
