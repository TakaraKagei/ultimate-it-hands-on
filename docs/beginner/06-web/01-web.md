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

`exercises/beginner/web/001/starter/mini_web.py`の`____`を書き換えます。

- TODO 1：`parse_url`　ホストとポートに分ける。ポートがなければ、httpは80、httpsは443
- TODO 2：`parse_query`　`?`の後ろの`name=値&…`を辞書にする
- TODO 3：`make_response`　`/hello`は、名前を入れたページをその場で作って返す（動的なページ）

```bash
cd ~/ultimate-it-hands-on
source .venv/bin/activate
python exercises/beginner/web/001/check.py
python exercises/beginner/web/001/starter/mini_web.py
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
