---
id: B01-WEB-001
title: Webの仕組み
level: 初級
area: Web・アプリケーション
required: true
time_min: 50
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

- URLの各部分の意味を説明できる
- フロントエンドとバックエンドの役割を説明できる
- ブラウザの開発者ツールで、通信の様子を確かめられる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `06-web/01-web/mini_web.py` | 自分で作る（`B01-WEB-001-H2`） |
| `06-web/01-web/public/index.html` | 自分で作る（`B01-WEB-001-H2`） |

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

**作るファイル**（作業フォルダ`1-workspace`の中）：

- `06-web/01-web/mini_web.py`
- `06-web/01-web/public/index.html`

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 06-web/01-web 06-web/01-web/public
touch 06-web/01-web/mini_web.py 06-web/01-web/public/index.html
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="06-web/01-web/mini_web.py"
"""URL を分解し、静的なページと動的なページを返す、小さな Web サーバー。

使い方:
    python 06-web/01-web/mini_web.py
    ブラウザで http://127.0.0.1:8009/index.html と http://127.0.0.1:8009/hello?name=太郎 を開く
"""
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import unquote

PORT = 8009
PUBLIC = Path(__file__).parent / "public"     # 静的なファイルを置くフォルダ


def parse_url(url):
    """URL を、部品ごとの辞書に分ける。例：
    "https://example.com:8443/search?q=it&page=2#top" →
    {"scheme": "https", "host": "example.com", "port": 8443, "path": "/search",
     "query": {"q": "it", "page": "2"}}
    """
    url = url.split("#")[0]                               # # から後ろ（ページ内の場所）は使わない
    scheme, rest = url.split("://", 1)
    host_port, slash, path_query = rest.partition("/")
    path, _, query_text = ("/" + path_query).partition("?")
    # TODO 1: host_port が "example.com:8443" ならホストとポートに分ける。
    #         ポートがなければ、http なら 80、https なら 443
    ...
    return {"scheme": scheme, "host": host, "port": port, "path": path, "query": parse_query(query_text)}


def parse_query(text):
    """"q=it&page=2" を {"q": "it", "page": "2"} にする。"""
    query = {}
    for pair in text.split("&"):
        if not pair:
            continue
        # TODO 2: "名前=値" を「=」で分け、値は unquote で日本語などに戻して、query に入れよう
        ...
    return query


def make_response(path_and_query):
    """リクエストのパス（例："/hello?name=太郎"）から、(ステータスコード, 本文) を作る。"""
    info = parse_url("http://localhost" + path_and_query)
    if info["path"] == "/hello":
        # TODO 3: 動的なページ。名前（なければ「ゲスト」）を入れて「こんにちは、〇〇さん」を返そう
        ...
    file = PUBLIC / info["path"].lstrip("/")             # 静的なページ：ファイルをそのまま返す
    if file.is_file():
        return 200, file.read_text(encoding="utf-8")
    return 404, "<h1>ページが見つかりません</h1>"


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

骨組みの`...`の部分を、自分で書きます。

- TODO 1：`parse_url`　ホストとポートに分ける。ポートがなければ、httpは80、httpsは443
- TODO 2：`parse_query`　`?`の後ろの`name=値&…`を辞書にする
- TODO 3：`make_response`　`/hello`は、名前を入れたページをその場で作って返す（動的なページ）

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
