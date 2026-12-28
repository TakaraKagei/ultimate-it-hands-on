---
id: B01-WEB-001
title: Webの仕組み
level: 初級
area: Web・アプリケーション
required: true
time_min: 90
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

**作るファイル**（作業フォルダ`1-workspace`の中）：

- `06-web/01-web/mini_web.py`
- `06-web/01-web/public/index.html`

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 06-web/01-web 06-web/01-web/public
touch 06-web/01-web/mini_web.py 06-web/01-web/public/index.html
```

VS Codeのエクスプローラーで作ったファイルを開き、自分で書きます。Pythonのファイルは、設計を見ながら一から書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。それ以外のファイルは、載せてある内容を、1行ずつ意味を考えながら打ち込みます。

<!-- design:06-web/01-web/mini_web.py -->
**`06-web/01-web/mini_web.py`の設計**

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""URL を分解し、静的なページと動的なページを返す、小さな Web サーバー。"""`
2. 使うモジュールを読み込みます。

    ```python
    from http.server import BaseHTTPRequestHandler, HTTPServer
    from pathlib import Path
    from urllib.parse import unquote
    ```

3. 決まった値を書きます。

    ```python
    PORT = 8009
    PUBLIC = Path(__file__).parent / "public"     # 静的なファイルを置くフォルダ
    ```

4. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `parse_url(url)` | URL を、部品ごとの辞書に分ける。例： `"https://example.com:8443/search?q=it&page=2#top"` → `{"scheme": "https", "host": "example.com", "port": 8443, "path": "/search", "query": {"q": "it", "page": "2"}}` |
    | `parse_query(text)` | `"q=it&page=2"` を `{"q": "it", "page": "2"}` にする。 |
    | `make_response(path_and_query)` | リクエストのパス（例：`"/hello?name=太郎"`）から、(ステータスコード, 本文) を作る。 |

5. クラス`Handler`を作ります（1行目は`class Handler(BaseHTTPRequestHandler):`）。

    クラスの中の、次の部分は、このまま打ち込みます。

    ```python
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            status, body = make_response(self.path)
            data = body.encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
    ```

6. 最後に、動かして確かめる部分を書きます。ここは、このまま打ち込んでかまいません。

    ```python
    if __name__ == "__main__":
        for url in ["https://example.com/", "http://127.0.0.1:8009/hello?name=%E5%A4%AA%E9%83%8E#top"]:
            print(parse_url(url))
        print(f"\nhttp://127.0.0.1:{PORT}/index.html で待っています（Ctrl+C で止まります）")
        HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
    ```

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
