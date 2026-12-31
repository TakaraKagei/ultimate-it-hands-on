---
id: B01-NET-004
title: HTTPとHTTPS
level: 初級
area: ネットワーク
required: true
time_min: 75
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

`content-type`は中身の種類（ここではHTMLで、文字コードはUTF-8）を表しています。HTMLは、Webページを書くための言葉です（06章02で学びます）。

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

## H2で使う書き方を小さく試そう

**これから何をするか：** H2では、`raw_http.py`で、ブラウザやライブラリを使わずに、ソケットだけでHTTPを話します。書く関数は、次の3つです。

- `build_request(host, path)`：HTTPのリクエスト（`GET / HTTP/1.1`で始まる数行の文字列）を組み立てる（TODO 1）
- `parse_response(raw)`：届いたレスポンスのバイト列を、見出し（ヘッダー）と本文に切り分け、ステータスコードとヘッダーの辞書を取り出す（TODO 2・3）
- `fetch(host, path)`：サーバーにつないでリクエストを送り、レスポンスを最後まで受け取る

そのために必要な、文字列とバイト列を組み立てる・切り分ける書き方を、先に対話モードで試します。

| 試すこと | 設計のどこで使うか |
|---|---|
| 改行を表す文字 | `build_request`で、各行の終わりに`\r\n`を付ける |
| 置きかえる | 目に見えない`\r\n`を、見える形にして確かめる |
| 最初の区切りで3つに分ける | `parse_response`で、レスポンスを見出しと本文に分ける |
| 決まった回数だけ分ける | `parse_response`で、1行目からステータスコードを、ヘッダーの行から名前と値を取り出す |
| 空になるまで受け取る | `fetch`で、レスポンスを最後まで受け取ってつなげる |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

### 改行を表す文字

**目的：** HTTPのリクエストは、行の終わりを`\r\n`で表す決まりです。`build_request`は、この目に見えない2文字を使って、数行の文字列を組み立てます（TODO 1）。

文字列の中の`\n`は「改行」、`\r`は「行の始めに戻る」という、目に見えない1文字です。`\`と次の1文字で、1つの特別な文字を表します。HTTPでは、行の終わりを`\r\n`の2文字で表す決まりです。

`\`そのものを文字として書きたいときは、`\\`と2つ重ねます。

```pycon
>>> print("1行目\n2行目")
1行目
2行目
>>> len("\r\n")
2
>>> print("\\r\\n")
\r\n
```

### 置きかえる

**目的：** `\r\n`は目に見えないので、組み立てた文字列が正しいかを確かめにくいです。目に見える文字へ置きかえて、確かめる方法を試します。

`文字列.replace(古い, 新しい)`は、文字列の中の「古い」を、すべて「新しい」に置きかえた文字列を返します。

```pycon
>>> "a-b-c".replace("-", "+")
'a+b+c'
>>> print("GET / HTTP/1.1\r\nHost: example.com\r\n".replace("\r\n", "\\r\\n\n"))
GET / HTTP/1.1\r\n
Host: example.com\r\n
```

目に見えない`\r\n`を、`\r\n`という4文字と改行に置きかえて、見えるようにしました。

### 最初の区切りで3つに分ける

**目的：** レスポンスは、見出し（ヘッダー）と本文のあいだに、空の行（`\r\n\r\n`）があります。`parse_response`は、最初の空の行で、見出しと本文に分けます。

`partition(区切り)`は、最初に見つかった区切りの前・区切り・後ろの3つに分けて、タプルで返します。バイト列にも使えます。

3つのうち、使わないものには`_`という名前を付けるのが習慣です（「捨てる」という印）。

```pycon
>>> raw = b"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n<html>hello</html>"
>>> raw.partition(b"\r\n\r\n")
(b'HTTP/1.1 200 OK\r\nContent-Type: text/html', b'\r\n\r\n', b'<html>hello</html>')
>>> head, _, body = raw.partition(b"\r\n\r\n")
>>> head
b'HTTP/1.1 200 OK\r\nContent-Type: text/html'
>>> body
b'<html>hello</html>'
```

### 決まった回数だけ分ける

**目的：** `parse_response`は、見出しの1行目`HTTP/1.1 200 OK`から`200`を取り出します（TODO 2）。また、`Content-Type: text/html`のような行を名前と値に分けて、辞書に入れます（TODO 3）。時刻のように値に`:`が入っていても、正しく分けられる書き方を試します。

`split(区切り, 1)`のように2つ目に数を書くと、前から**その回数だけ**分けます。ヘッダーの値に`:`が入っていても（時刻など）、最初の`:`だけで名前と値に分けられます。

```pycon
>>> "Date: Mon, 21 Dec 2026 09:00:01".split(":")
['Date', ' Mon, 21 Dec 2026 09', '00', '01']
>>> "Date: Mon, 21 Dec 2026 09:00:01".split(":", 1)
['Date', ' Mon, 21 Dec 2026 09:00:01']
>>> name, value = "Content-Type: text/html".split(":", 1)
>>> name
'Content-Type'
>>> value
' text/html'
>>> value.strip()
'text/html'
```

1行目のステータスコードは、空白で分けた2つ目です。

```pycon
>>> "HTTP/1.1 200 OK".split()
['HTTP/1.1', '200', 'OK']
>>> "HTTP/1.1 200 OK".split()[1]
'200'
>>> int("HTTP/1.1 200 OK".split()[1])
200
```

`iso-8859-1`は、1バイトをそのまま1文字にする文字コードです。HTTPの見出しはこれで文字列にする決まりなので、H2では`head.decode("iso-8859-1")`と書きます。

### 空になるまで受け取る

**目的：** レスポンスは、一度の`recv`で全部を受け取れるとはかぎりません。`fetch`は、サーバーが接続を閉じる（空が返る）まで受け取りをくり返し、最後にまとめて1つのバイト列にします。その形を試します。

ソケットの`recv`は、相手が接続を閉じると、空のバイト列`b""`を返します。空のバイト列は、空のリストと同じように`if`では「成り立たない」と扱われます。そこで「受け取る → 空なら`break` → 空でなければリストに足す」をくり返します。最後に`b"".join(リスト)`で、受け取った固まりを1つのバイト列につなげます。

```pycon
>>> not b""
True
>>> not b"abc"
False
>>> chunks = [b"HTTP/1.1 ", b"200 OK"]
>>> b"".join(chunks)
b'HTTP/1.1 200 OK'
```

試し終わったら、`exit()`で対話モードを終わります。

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

3つのSTEPに分けて進めます。STEP 1と2は、インターネットなしで確かめられます。

### STEP 1：リクエストを組み立てる（build_request）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 03-net/04-http
touch 03-net/04-http/raw_http.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分（TODO 1）は、自分で考えて書きます。

```python title="03-net/04-http/raw_http.py（STEP 1）"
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


if __name__ == "__main__":
    print(build_request("example.com", "/").replace("\r\n", "\\r\\n\n"))
```

TODO 1のヒント：

f文字列1つで書けます。`f"GET {path} HTTP/1.1\r\n"`の後ろに、`Host: {host}\r\n`と`Connection: close\r\n`と、空の行の`\r\n`を続けます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 03-net/04-http/raw_http.py
```

```text
GET / HTTP/1.1\r\n
Host: example.com\r\n
Connection: close\r\n
\r\n
```

4行目が`\r\n`だけ（空の行）になれば、STEP 1は完成です。

### STEP 2：レスポンスを切り分ける（parse_response）

`build_request`の下に`parse_response`を書き足し、`if __name__ == "__main__":`の中を書きかえます。今は、自分で用意したレスポンス（`sample`）で試します。ファイルの後半は次のとおりです。

```python title="03-net/04-http/raw_http.py（STEP 2・後半）"
def build_request(host, path):
    # （STEP 1で書いたまま）


def parse_response(raw):
    """レスポンスのバイト列を、(ステータスコード, ヘッダーの辞書, 本文) に分ける。"""
    head, _, body = raw.partition(b"\r\n\r\n")       # 空の行で、見出しと本文に分かれる
    lines = head.decode("iso-8859-1").split("\r\n")
    # TODO 2: 1行目「HTTP/1.1 200 OK」の2つ目（200）を、整数のステータスコードにしよう
    ...


if __name__ == "__main__":
    sample = b"HTTP/1.1 404 Not Found\r\nContent-Type: text/html\r\nContent-Length: 9\r\n\r\nnot found"
    print(parse_response(sample))
```

`lines[1:]`は「1番目から最後まで」なので、2行目から後ろのヘッダーの行を1つずつ取り出します。

TODO 2・3のヒント：

- TODO 2：上で試した`int("HTTP/1.1 200 OK".split()[1])`の、文字列のところを`lines[0]`にする
- TODO 3：`name, value = line.split(":", 1)`で分けて、`headers[name.strip()] = value.strip()`で辞書に入れる

```bash
python 03-net/04-http/raw_http.py
```

```text
(404, {'Content-Type': 'text/html', 'Content-Length': '9'}, b'not found')
```

ステータスコード・ヘッダーの辞書・本文の3つに分かれれば、STEP 2は完成です。

### STEP 3：本物のサーバーとやり取りする（fetch）

`parse_response`の下に`fetch`を書き足し、`if __name__ == "__main__":`の中を書きかえます。`fetch`は完成済みです。ファイルの後半は次のとおりです。

```python title="03-net/04-http/raw_http.py（STEP 3・後半）"
def parse_response(raw):
    # （STEP 2で書いたまま）


def fetch(host, path="/", port=80):
    """ソケットでサーバーにつながり、リクエストを送り、レスポンスを読む（完成済み）。"""
    with socket.create_connection((host, port), timeout=10) as s:
        s.sendall(build_request(host, path).encode("ascii"))
        chunks = []
        while True:
            chunk = s.recv(4096)
            if not chunk:                        # 空なら、サーバーが接続を閉じた
                break
            chunks.append(chunk)
    return parse_response(b"".join(chunks))


if __name__ == "__main__":
    host = "example.com"
    path = "/"
    if len(sys.argv) > 1:
        host = sys.argv[1]
    if len(sys.argv) > 2:
        path = sys.argv[2]
    print("送ったリクエスト：")
    print(build_request(host, path).replace("\r\n", "\\r\\n\n"))
    status, headers, body = fetch(host, path)
    print(f"ステータスコード：{status}")
    for name in ["Content-Type", "Content-Length", "Transfer-Encoding"]:
        if name in headers:
            print(f"{name}: {headers[name]}")
    print("本文の最初の100バイト：", body[:100])
```

`fetch`は、03章03の`send`と同じ流れです。違うのは、レスポンスが1回の`recv`に収まらないことがあるので、上で試した「空になるまで受け取る」をしているところです。`timeout=10`は「10秒たっても返事がなければあきらめる」という指定です。

下の`if __name__ == "__main__":`では、`python raw_http.py ホスト名 パス`のように引数を書けば、その相手に頼みます。書かなければ`example.com`の`/`です。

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
本文の最初の100バイト： b'241\r\n<!doctype html><html lang=en><head><meta charset=utf-8><link rel=icon href=data:,><meta name=vi'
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
