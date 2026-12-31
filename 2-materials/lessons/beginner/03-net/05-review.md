---
id: B01-NET-005
title: 第1部 確認問題
level: 初級
area: ネットワーク
required: true
time_min: 55
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
---

# 第1部 確認問題

第1部「コンピュータの基本」（01 コンピュータ基礎・02 OS・03 ネットワーク）のまとめです。

## ここまでで、できるようになったこと

- コンピュータの部品と、データが0と1で表される仕組みを説明できる
- OSの役割を説明でき、ターミナルでファイル・権限・プロセスを扱える
- データがネットワークを通って届く流れを説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `03-net/05-review/inspect_url.py` | 自分で作る（`B01-NET-005-H1`） |

!!! mydiagram "今回の構成図"

    03章の最初に描いた自分の構成図（`03-net/01-overview/architecture.drawio`）を開いて、横に置こう。

    - この確認問題で作る`inspect_url.py`は、図の道を ① DNS → ② TCP → ③ HTTP の順にたどります
    - 図に、①②③の番号を書きこんでから始めよう

## 問題

1問ずつ、自分の考えをこの章のノート（`progress/note_03.md`）に書いてから、Claudeと答え合わせしましょう。

!!! question "`B01-NET-005-Q1`"

    パソコンでWebページを見ているとき、ブラウザのプログラムは、ストレージ・メモリ・CPUのどこで、どのように使われているでしょうか。「プロセス」という言葉も使って説明してください。

!!! question "`B01-NET-005-Q2`"

    ターミナルで`./backup.sh`を実行したら「permission denied」と表示されました。考えられる原因と、確かめる方法、直す方法を説明してください。

!!! question "`B01-NET-005-Q3`"

    ブラウザのアドレス欄に`https://example.com`と入力してから、ページが表示されるまでに何が起きているでしょうか。「DNS」「IPアドレス」「ポート」「HTTPS」を使って、順番に説明してください。

!!! question "`B01-NET-005-Q4`"

    「Webサイトが表示されない」と友達から相談されました。この部で学んだコマンドを使って、どこに問題があるかを調べる手順を考えてください。

!!! question "`B01-NET-005-Q5`"

    第1部で学んだ言葉の中から3つ選び、それぞれを中学生に説明するつもりで、身近なたとえを使って説明してください。

## 第1部をつなげよう　`B01-NET-005-H1`

ブラウザにURLを入れてからページが届くまでに、裏では「URLの分解 → DNSの名前解決 → TCPの接続 → HTTPの要求」が順に起きています。第1部で学んだことを1本のプログラムにまとめ、この流れを再現します。

作るプログラムは、①〜④を順に実行します。

```mermaid
flowchart TD
  U["URL<br>http://example.com/"] -->|"① urlsplit"| H["ホスト・ポート・パス"]
  H -->|"② gethostbyname<br>（DNS）"| IP["IPアドレス"]
  IP -->|"③ create_connection<br>（TCP）"| T["接続<br>かかった時間"]
  T -->|"④ GET を送る<br>（HTTP）"| S["ステータスコード"]
```

### この演習で新しく使う書き方を小さく試そう

ほとんどは、これまでのH2で使った書き方です。新しく使うものだけ、先に対話モードで試します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

`urllib.parse`モジュールの`urlsplit(URL)`は、URLを部品に分けます。`from モジュール名 import 名前`と書くと、`モジュール名.`を付けずに、その名前だけで使えます。

```pycon
>>> from urllib.parse import urlsplit
>>> parts = urlsplit("http://example.com:8080/news")
>>> parts.hostname
'example.com'
>>> parts.port
8080
>>> parts.path
'/news'
>>> parts = urlsplit("http://example.com")
>>> parts.port is None
True
>>> parts.path
''
```

URLにポートが書いていなければ`parts.port`は`None`、パスが書いていなければ`parts.path`は空の文字列`""`になります。

`time`モジュールの`time.perf_counter()`は、時間を測るための「ストップウォッチの今の値」（秒）を返します。始まりと終わりの値の差が、かかった時間です。`round(数, 1)`は、小数第1位までに丸めます。

```pycon
>>> import time
>>> start = time.perf_counter()
>>> time.sleep(0.2)
>>> elapsed_ms = (time.perf_counter() - start) * 1000
>>> round(elapsed_ms, 1)
210.3
```

結果は、毎回少しずつ違います。

辞書は、`{キー: 値, キー: 値}`の形で、最初から中身を書いて作れます。

f文字列の中で辞書の値を取り出すときは、キーを`'`で囲みます（外側の`"`とぶつからないように）。

```pycon
>>> result = {"host": "example.com", "status": 200}
>>> result["status"]
200
>>> f"ステータスコード={result['status']}"
'ステータスコード=200'
```

試し終わったら、`exit()`で対話モードを終わります。

### 書いてみよう

**作るファイル：** `03-net/05-review/inspect_url.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 03-net/05-review
touch 03-net/05-review/inspect_url.py
```

2つのSTEPに分けて、少しずつ書いて動かします。

### STEP 1：URLを分解して、IPアドレスを調べる（①と②）

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="03-net/05-review/inspect_url.py（STEP 1）"
"""第1部のまとめ：URLを1つ受け取り、ブラウザが裏でしていることを順番に実行して報告する。

  ① URL を分解する → ② DNS で名前を IPアドレスにする → ③ TCP でつながる → ④ HTTP で頼む
"""
import socket
import sys
import time
from urllib.parse import urlsplit


def inspect(url):
    """url について調べた結果を辞書で返す。"""
    # ① URL を分解する（完成済み）
    parts = urlsplit(url)
    host = parts.hostname
    port = parts.port
    if port is None:          # ポートが書いていなければ、HTTP の 80
        port = 80
    path = parts.path
    if path == "":            # パスが書いていなければ、"/"
        path = "/"

    # TODO 1: ② DNS で、host の IPアドレスを調べよう（socket.gethostbyname）
    ip = ...

    # （STEP 2で、ここに ③ と ④ を書き足す）

    return {"host": host, "ip": ip, "port": port}


if __name__ == "__main__":
    url = "http://example.com/"
    if len(sys.argv) > 1:
        url = sys.argv[1]
    result = inspect(url)
    print(f"① URLを分解      ホスト={result['host']} ポート={result['port']}")
    print(f"② DNSで名前解決  IPアドレス={result['ip']}")
```

TODO 1のヒント：`socket.gethostbyname(名前)`は、名前をIPアドレスの文字列にします（03章02）。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 03-net/05-review/inspect_url.py
```

```text
① URLを分解      ホスト=example.com ポート=80
② DNSで名前解決  IPアドレス=104.20.23.154
```

IPアドレスは、環境や時間によって変わります。2行が表示されれば、STEP 1は完成です。

### STEP 2：TCPでつながり、HTTPで頼む（③と④）

`# （STEP 2で、ここに ③ と ④ を書き足す）`の行を、③と④の処理に書きかえます。`return`の行と、`if __name__ == "__main__":`の中にも、書き足します。ファイルの後半は次のとおりです。

```python title="03-net/05-review/inspect_url.py（STEP 2・後半）"
def inspect(url):
    # ① と ② は、STEP 1で書いたまま

    # ③ TCP でつながる。つながるまでの時間も測る
    start = time.perf_counter()
    # TODO 2: (ip, port) につながろう（socket.create_connection、timeout=10）
    conn = ...
    connect_ms = (time.perf_counter() - start) * 1000

    # ④ HTTP で頼む
    with conn:
        request = f"GET {path} HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"
        # TODO 3: request を送り、返事の最初の1行（例：HTTP/1.1 200 OK）から、ステータスコードを取り出そう
        ...

    return {"host": host, "ip": ip, "port": port, "connect_ms": round(connect_ms, 1), "status": status}


if __name__ == "__main__":
    url = "http://example.com/"
    if len(sys.argv) > 1:
        url = sys.argv[1]
    result = inspect(url)
    print(f"① URLを分解      ホスト={result['host']} ポート={result['port']}")
    print(f"② DNSで名前解決  IPアドレス={result['ip']}")
    print(f"③ TCPで接続      {result['connect_ms']} ミリ秒")
    print(f"④ HTTPで要求     ステータスコード={result['status']}")
```

- TODO 2：TCPでつながる（`(ip, port)`はタプルにして渡す）
- TODO 3：HTTPで頼み、ステータスコードを取り出す（03章04の`parse_response`と同じ考え方。返事を`\r\n`で分けた最初の1行を、空白で分けた2つ目）
- `return`の辞書に、`connect_ms`と`status`が増えています

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-NET-005-H1
python 03-net/05-review/inspect_url.py
```

```text
① URLを分解      ホスト=example.com ポート=80
② DNSで名前解決  IPアドレス=104.20.23.154
③ TCPで接続      24.8 ミリ秒
④ HTTPで要求     ステータスコード=200
```

IPアドレスと時間は、環境や時間によって変わります。別のURL（`http://example.com/nothing`など）でも試してみましょう。

**確認：** `check.py`で2/2になり、4つの段階の結果が表示されれば成功です。

!!! question "考えてみよう　`B01-NET-005-Q6`"

    「Webページが表示されない」と相談されました。このプログラムの①〜④のどこで失敗したかによって、原因の見当がどう変わるかを説明してください。

## Claudeと答え合わせしよう

```text
B01-NET-005-Q3
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - 第1部は「コンピュータが動き、つながる仕組み」。この上に、第2部の「プログラムを作る」が乗る
    - 分からなかった問題は、該当する章に戻って読み直そう
