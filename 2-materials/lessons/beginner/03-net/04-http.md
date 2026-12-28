---
id: B01-NET-004
title: HTTPとHTTPS
level: 初級
area: ネットワーク
required: true
time_min: 55
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
sources:
  - title: "MDN：HTTP の概要"
    url: "https://developer.mozilla.org/ja/docs/Web/HTTP/Guides/Overview"
---

# HTTPとHTTPS

## このページでできるようになること

- HTTPのリクエストとレスポンスの流れを説明できる
- HTTPとHTTPSの違い（TLSによる暗号化）を説明できる
- ファイアウォールの役割を説明できる
- `curl`でWebサーバーとのやり取りを確かめられる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `03-net/04-http/raw_http.py` | 自分で作る（`B01-NET-004-H2`） |

!!! mydiagram "今回の構成図"

    03章の最初に描いた自分の構成図（`03-net/01-overview/architecture.drawio`）を開いて、横に置こう。

    - 今回学ぶのは、PCとWebサーバーのあいだを行き来する、HTTPの中身です
    - PCからWebサーバーへの道に「リクエスト」、帰りに「レスポンス（200 OK）」と書きこもう

## まずイメージをつかもう

レストランでの注文を思い浮かべてください。お客さんが注文し（リクエスト）、お店が料理を出します（レスポンス）。

ブラウザとWebサーバーのやり取りも同じです。このやり取りの決まりごとが**HTTP**です。

```mermaid
sequenceDiagram
  participant B as ブラウザ（クライアント）
  participant S as Webサーバー
  B->>S: リクエスト「GET / （トップページをください）」
  S->>B: レスポンス「200 OK ＋ ページの中身」
```

## 仕組みを知ろう

### リクエストとレスポンス

リクエストには「何をしたいか（**メソッド**）」と「どれが欲しいか（パス）」を書きます。ページを取得するときのメソッドは`GET`です。

レスポンスには、結果を表す**ステータスコード**が付きます。

| コード | 意味 | たとえ |
|---|---|---|
| 200 | 成功 | 料理をお出しします |
| 404 | 見つからない | そのメニューはありません |
| 500 | サーバー側のエラー | 厨房でトラブルが起きました |

### HTTPSとTLS

HTTPは、やり取りの中身がそのまま流れます。途中で誰かにのぞかれると、パスワードなども見えてしまいます。

**HTTPS**は、HTTPのやり取りを**TLS**という仕組みで暗号化したものです。のぞかれても中身が読めず、相手が本物のサーバーかどうかも確かめられます（証明書については11章で学びます）。今のWebでは、HTTPSが標準です。

### ファイアウォール

**ファイアウォール**は、ネットワークの出入り口で、通してよい通信だけを通す「門番」です。「443番ポートへの通信は通す」「それ以外は通さない」のようにルールを決めて、不正な通信を防ぎます。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>HTTP | ブラウザとWebサーバーのやり取りの決まりごと |
| <span class="term-star">★</span>HTTPリクエスト / HTTPレスポンス | クライアントからの依頼 / サーバーからの返事 |
| <span class="term-star">★</span>HTTPS | TLSで暗号化したHTTP |
| <span class="term-star">★</span>TLS | 通信を暗号化し、相手が本物か確かめる仕組み |
| <span class="term-star">★</span>ファイアウォール（Firewall） | 通してよい通信だけを通す門番 |
| ☆VPN | 離れた場所から、暗号化した道で社内などのネットワークにつなぐ仕組み |

!!! question "考えてみよう　`B01-NET-004-Q1`"

    カフェの無料Wi-Fiにつないで、ネットショップでカード番号を入力するとします。

    そのサイトがHTTPとHTTPSのどちらだと安心でしょうか。理由を「のぞき見」という言葉を使って説明してください。

## やってみよう　`B01-NET-004-H1`

### STEP 1：レスポンスの見出しを見る

```bash
curl -I https://example.com
```

`curl`はターミナルからHTTPのリクエストを送るコマンドです。`-I`は、ページの中身ではなく、レスポンスの見出し（**ヘッダー**）だけを表示するオプションです。

**確認：** 1行目に`200`が表示されれば成功です。

```text
HTTP/2 200
date: Mon, 21 Dec 2026 01:27:17 GMT
content-type: text/html; charset=utf-8
server: cloudflare
```

`content-type`は中身の種類（ここではHTMLで、文字コードはUTF-8）を表しています。

### STEP 2：存在しないページを頼む

```bash
curl -s -o /dev/null -w "%{http_code}\n" https://example.com/no-such-page
```

| オプション | 意味 |
|---|---|
| `-s` | 進み具合を表示しない |
| `-o /dev/null` | 中身を捨てる（表示しない） |
| `-w "%{http_code}\n"` | ステータスコードだけを表示する |

!!! question "考えてみよう　`B01-NET-004-Q2`"

    実行する前に、表示されるステータスコードを予想してください。予想したら実行して確かめます。

### STEP 3：やり取りの様子をのぞく

```bash
curl -v https://example.com -o /dev/null
```

`-v`は、やり取りの様子を詳しく表示するオプションです。たくさん表示されるので、次の行を探してみましょう。

```text
* Connected to example.com (104.20.23.154) port 443
* SSL connection using TLSv1.3 / ...
> GET / HTTP/2
> Host: example.com
< HTTP/2 200
```

| 記号 | 意味 |
|---|---|
| `*` | curlからのお知らせ（接続、暗号化など） |
| `>` | 自分が送ったリクエスト |
| `<` | サーバーから届いたレスポンス |

**確認：** `port 443`への接続、`TLSv1.3`での暗号化、`GET`のリクエスト、`200`のレスポンスが見つかれば成功です。

## ソケットだけでHTTPを話そう　`B01-NET-004-H2`

curlやブラウザは、裏でどんな文字を送っているのでしょうか。HTTPの正体は、決まった形で書かれた「文字の列」です。ソケットだけで、HTTPのリクエストを作って送り、レスポンスを自分で読み解きます。

`parse_response`は、届いたバイト列を次のように切り分けます。

```mermaid
flowchart TD
  RAW["レスポンスのバイト列"] -->|"partition<br>最初の空の行で分ける"| H["見出し（head）"]
  RAW --> B["本文（body）"]
  H -->|"1行目"| S["HTTP/1.1 200 OK<br>→ status は 200"]
  H -->|"2行目から"| D["Content-Type: text/html<br>→ headers の辞書へ"]
```

**作るファイル：** `03-net/04-http/raw_http.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 03-net/04-http
touch 03-net/04-http/raw_http.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="03-net/04-http/raw_http.py"
"""curl やブラウザを使わずに、ソケットだけで HTTP のやり取りをするプログラム。

HTTP の正体は、決まった形で書かれた「文字の列」です。
行の終わりは \r\n（改行）で、見出し（ヘッダー）の終わりには空の行が入ります。
"""
import socket
import sys


def build_request(host, path):
    """GET リクエストの文字列を作る。"""
    # TODO 1: 次の4行をつなげた文字列を返そう（各行の終わりは \r\n、最後は空の行）
    #   GET {path} HTTP/1.1
    #   Host: {host}
    #   Connection: close
    #   （空の行）
    return ...


def parse_response(raw):
    """レスポンスのバイト列を、(ステータスコード, ヘッダーの辞書, 本文) に分ける。"""
    head, _, body = raw.partition(b"\r\n\r\n")       # 空の行で、見出しと本文に分かれる
    lines = head.decode("iso-8859-1").split("\r\n")
    # TODO 2: 1行目「HTTP/1.1 200 OK」の2つ目（200）を、整数のステータスコードにしよう
    status = ...
    headers = {}
    for line in lines[1:]:
        # TODO 3: 「Content-Type: text/html」を「:」で2つに分け、名前と値の前後の空白を取って headers に入れよう
        ...
    return status, headers, body


def fetch(host, path="/", port=80):
    """ソケットでサーバーにつながり、リクエストを送り、レスポンスを読む（完成済み）。"""
    with socket.create_connection((host, port), timeout=10) as s:
        s.sendall(build_request(host, path).encode("ascii"))
        chunks = []
        while chunk := s.recv(4096):            # サーバーが接続を閉じるまで読む
            chunks.append(chunk)
    return parse_response(b"".join(chunks))


if __name__ == "__main__":
    host = sys.argv[1] if len(sys.argv) > 1 else "example.com"
    path = sys.argv[2] if len(sys.argv) > 2 else "/"
    print("送ったリクエスト：")
    print(build_request(host, path).replace("\r\n", "\\r\\n\n"))
    status, headers, body = fetch(host, path)
    print(f"ステータスコード：{status}")
    for name in ["Content-Type", "Content-Length", "Transfer-Encoding"]:
        if name in headers:
            print(f"{name}: {headers[name]}")
    print(f"本文の最初の100バイト：{body[:100]!r}")
```

骨組みの`...`の部分を、自分で書きます。

- TODO 1：`build_request`　リクエストの文字列を作る（行の終わりは`\r\n`、最後に空の行）
- TODO 2：`parse_response`　1行目からステータスコードを取り出す
- TODO 3：`parse_response`　ヘッダーを「名前: 値」に分ける

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-NET-004-H2
python 03-net/04-http/raw_http.py
```

```text
送ったリクエスト：
GET / HTTP/1.1\r\n
Host: example.com\r\n
Connection: close\r\n
\r\n

ステータスコード：200
Content-Type: text/html; charset=utf-8
Transfer-Encoding: chunked
本文の最初の100バイト：b'241\r\n<!doctype html><html lang=en><head><meta charset=utf-8><link rel=icon href=data:,><meta name=vi'
```

表示されるヘッダーや本文は、サーバーの設定によって変わることがあります。本文の最初の`241`は、本文を小分けにして送る方法（`Transfer-Encoding: chunked`）で使う、次の固まりの大きさ（16進数）です。HTTPは、このような細かい決まりまで、すべて文字で書かれています。

存在しないページも頼んでみましょう。

```bash
python 03-net/04-http/raw_http.py example.com /nothing
```

**確認：** `check.py`で3/3になり、`example.com`から200、`/nothing`から404が返れば成功です。

## Claudeと答え合わせしよう

```text
B01-NET-004-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - HTTPは、リクエスト（GETなど）とレスポンス（ステータスコード付き）のやり取り
    - 200は成功、404は見つからない、500はサーバー側のエラー
    - HTTPSは、TLSで暗号化したHTTP。のぞき見やなりすましを防ぐ

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `curl: (6) Could not resolve host` | インターネットにつながっているか。URLのつづりが合っているか |
| H2で`ConnectionRefusedError`や`TimeoutError` | 学校や会社のネットワークでは、80番ポートへの通信が止められていることがある。家のネットワークで試す |
| H2で本文が文字化けしたように見える | `body`はバイト列のまま表示している。`b'...'`の形で出るのが正しい |

!!! next "次のレベル"

    中級では、HTTPのいろいろなメソッドやヘッダー、TLSの証明書の仕組みを詳しく学びます。
