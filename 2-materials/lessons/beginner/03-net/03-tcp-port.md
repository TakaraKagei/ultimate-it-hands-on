---
id: B01-NET-003
title: TCP・UDPとポート
level: 初級
area: ネットワーク
required: true
time_min: 65
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
---

# TCP・UDPとポート

## このページでできるようになること

- ポート番号が何のためにあるか説明できる
- TCPとUDPの違いを、使われる場面と合わせて説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `03-net/03-tcp-port/echo.py` | 自分で作る（`B01-NET-003-H2`） |

!!! mydiagram "今回の構成図"

    03章の最初に描いた自分の構成図（`03-net/01-overview/architecture.drawio`）を開いて、横に置こう。

    - 今回学ぶのは、図のWebサーバーの中の「ポート」です
    - 図のWebサーバーに、ほかのポート（22番のSSH、25番のメール）も書きこんでみよう

## まずイメージをつかもう

IPアドレスは、マンションの住所です。でも、マンションにはたくさんの部屋があります。郵便を正しく届けるには、部屋番号も必要です。

1台のサーバーでも、Webサーバー、メールサーバーなど、たくさんのアプリが動いています。どのアプリ宛てかを区別する番号が**ポート番号**です。

```mermaid
flowchart LR
  P["パケット<br>宛先：104.20.23.154<br>ポート：443"] --> S
  subgraph S["サーバー 104.20.23.154"]
    W["ポート443<br>Webサーバー（HTTPS）"]
    M["ポート25<br>メールサーバー"]
    D["ポート22<br>SSH（遠隔操作）"]
  end
```

## 仕組みを知ろう

### よく使うポート番号

| ポート | 使われ方 |
|---|---|
| 22 | SSH（サーバーを遠隔操作する） |
| 53 | DNS |
| 80 | HTTP（Web） |
| 443 | HTTPS（暗号化されたWeb） |

### TCPとUDP

データの送り方には、大きく2種類あります。

| | TCP | UDP |
|---|---|---|
| たとえ | 書留郵便（届いたか確認する） | 普通のチラシ配り（確認しない） |
| 特徴 | 届いたか確認し、届かなければ送り直す。順番もそろえる | 確認しないぶん、速くて軽い |
| 向いている場面 | Webページ、メール、ファイル | 動画通話、オンラインゲーム、DNS |

動画通話では、少し前のデータを送り直してもらっても、もう話は進んでいます。多少欠けても、速さを優先するUDPが向いています。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>ポート（Port） | サーバーの中のどのアプリ宛てかを区別する番号 |
| <span class="term-star">★</span>TCP | 届いたか確認する、確実な送り方 |
| <span class="term-star">★</span>UDP | 確認しない、速くて軽い送り方 |

!!! question "考えてみよう　`B01-NET-003-Q1`"

    次の3つは、TCPとUDPのどちらが向いているでしょうか。理由も考えてください。

    1. 銀行の振り込み
    2. スポーツのライブ配信
    3. メールの送信

## やってみよう　`B01-NET-003-H1`

```bash title="一般形"
nc -z -v ホスト名 ポート番号   # そのポートにTCPでつながるかだけを確かめる（-z：データを送らない、-v：結果を表示する）
```

`example.com`の443番ポートに、TCPでつながるか確かめます。

```bash
nc -z -v example.com 443
```

`nc`（netcat）は、指定したポートにつないでみるコマンドです。`-z`はつながるか確かめるだけ、`-v`は結果を詳しく表示するオプションです。

**確認：** `succeeded`や`open`と表示されれば、443番ポートでWebサーバーが待ち受けています。

```text
Connection to example.com port 443 [tcp/https] succeeded!
```

次に、自分のパソコン（`localhost`）の、何も動いていないポートを試してみましょう。`localhost`は「自分自身」を表す特別な名前です。

```bash
nc -z -v localhost 12345
```

**確認：** 次のように`Connection refused`（接続を断られた）と表示されれば、そのポートでは何も待ち受けていないということです（表示は環境によって少し違います）。

```text
nc: connectx to localhost port 12345 (tcp) failed: Connection refused
```

## H2で使う書き方を小さく試そう

**これから何をするか：** H2では、`echo.py`に、TCPでつながる2つのプログラムを書きます。サーバーは、受け取った文字の前に`echo: `を付けて送り返します。クライアントは、文字を送って、その返事を受け取ります。書く関数は、次のとおりです。

- `handle(conn)`：サーバーが、つながった相手からデータを受け取り、`echo: `を付けて送り返す（TODO 1）
- `serve(server_socket)`：サーバーが、接続を待っては`handle`を呼ぶことをくり返す
- `send(message)`：クライアントが、サーバーにつないで送り、返事を受け取って返す（TODO 2）

最後の部分では、`python echo.py server`か`python echo.py client こんにちは`のように、打った引数でどちらとして動くかを決めます。プログラムを書く前に、対話モードで、つないで・送って・受け取る流れを1行ずつ手で動かしてみます。

| 試すこと | 設計のどこで使うか |
|---|---|
| バイト列 | 送る文字をバイト列にし、受け取ったバイト列を文字に戻す。`echo: `を前に付ける |
| サーバーとクライアントをつなぐ | `serve`・`handle`・`send`で、待つ・つなぐ・送る・受け取る・閉じる |
| with で、使い終わったら閉じる | 3つの関数で、ソケットを使い終わったら自動で閉じる |
| エラーを受け止めて、中身を表示する | `serve`で、1つの接続でエラーが起きても、サーバーを止めない |
| コマンドの引数を受け取る | 最後の部分で、`server`か`client`か、送る文字は何かを受け取る |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

### バイト列

**目的：** ネットワークで送れるのはバイト列です。`send`は文字列をバイト列にして送り、返事のバイト列を文字列に戻します。`handle`は、受け取ったバイト列の前に`b"echo: "`を付けて返します。そのための書き方を試します。

ネットワークで送れるのは、文字ではなく**バイト列**（0〜255の数の並び）です。01章03で試したように、文字列は`encode("utf-8")`でバイト列に、バイト列は`decode("utf-8")`で文字列に戻せます。

```python title="一般形"
b"英数字"             # バイト列を直接作る
バイト列 + バイト列   # つなげる
```

英数字だけなら、`b"..."`と書いて、バイト列を直接作れます。バイト列どうしも`+`でつなげられます。

```pycon
>>> b"echo: "
b'echo: '
>>> "こんにちは".encode("utf-8")
b'\xe3\x81\x93\xe3\x82\x93\xe3\x81\xab\xe3\x81\xa1\xe3\x81\xaf'
>>> b"echo: " + "こんにちは".encode("utf-8")
b'echo: \xe3\x81\x93\xe3\x82\x93\xe3\x81\xab\xe3\x81\xa1\xe3\x81\xaf'
>>> (b"echo: " + "こんにちは".encode("utf-8")).decode("utf-8")
'echo: こんにちは'
```

### 1つのPythonの中で、サーバーとクライアントをつなぐ

**目的：** H2のサーバーとクライアントがすることを、1つの対話モードの中で、1行ずつ順に手で動かします。待つ（サーバー）→ つなぐ（クライアント）→ 受け入れる（サーバー）→ 送る・受け取る → 閉じる、の順です。どの行が、設計のどの関数の中身になるかも、表で確かめます。

`socket`モジュールの次の関数・メソッドを使います。

| 書き方 | 意味 | 設計のどこで使うか |
|---|---|---|
| `socket.create_server((IPアドレス, ポート))` | そのIPアドレスとポートで、接続を待つソケットを作る（サーバー側） | 最後の部分（サーバーとして動くとき） |
| `socket.create_connection((IPアドレス, ポート))` | そのIPアドレスとポートにつながる（クライアント側） | `send` |
| `conn, address = server.accept()` | 届いた接続を1つ受け取る。`conn`はその相手と話すためのソケット、`address`は相手の（IPアドレス, ポート） | `serve` |
| `ソケット.sendall(バイト列)` | 相手にバイト列を送る | `handle`・`send` |
| `ソケット.recv(1024)` | 相手から届いたバイト列を受け取る（一度に最大1024バイト） | `handle`・`send` |
| `ソケット.close()` | 接続を閉じる | 3つの関数（`with`で自動で閉じる） |

`(IPアドレス, ポート)`のように、IPアドレスとポートはタプルにして渡します。かっこが二重になるので、気をつけよう。

```pycon
>>> import socket
>>> server = socket.create_server(("127.0.0.1", 8007))
>>> client = socket.create_connection(("127.0.0.1", 8007))
>>> conn, address = server.accept()
>>> address
('127.0.0.1', 59663)
```

ここまでで、つながりました。`server`は待つためのソケット、`client`はクライアント側のソケット、`conn`はサーバー側で`client`と話すためのソケットです。

次に、`client`から送り、`conn`で受け取ります。そのあと、`conn`から返事を送り、`client`で受け取ります。

```pycon
>>> client.sendall("こんにちは".encode("utf-8"))
>>> data = conn.recv(1024)
>>> data
b'\xe3\x81\x93\xe3\x82\x93\xe3\x81\xab\xe3\x81\xa1\xe3\x81\xaf'
>>> conn.sendall(b"echo: " + data)
>>> client.recv(1024).decode("utf-8")
'echo: こんにちは'
```

最後に、使い終わった3つのソケットを閉じます。

```pycon
>>> client.close()
>>> conn.close()
>>> server.close()
```

`client`から送った「こんにちは」が`conn`に届き、`conn`から返した「echo: こんにちは」が`client`に届きました。H2では、これを「サーバーのプログラム」と「クライアントのプログラム」に分けて書きます。

`address`の2つ目の数は、クライアント側のポート番号です。OSが空いている番号を自動で選ぶので、毎回変わります。

### with で、使い終わったら閉じる

**目的：** ソケットは、使い終わったら閉じる必要があります。3つの関数では、閉じ忘れないように`with`を使います。

02章04では、ファイルを`with open(...) as f:`で開きました。ソケットも同じように`with ソケット as 名前:`と書けます。字下げしたところが終わると、自動で`close()`されます。

```pycon
>>> with socket.create_server(("127.0.0.1", 8007)) as server:
...     print("待っています")
...
待っています
```

### エラーを受け止めて、中身を表示する

**目的：** `serve`は、1つの接続でエラーが起きても止まらずに、エラーの中身を表示して、次の接続を待ち続けます。どんなエラーでも受け止める書き方を試します。

`except Exception as error:`と書くと、どんな種類のエラーでも受け止め、そのエラーを`error`という名前で受け取れます。サーバーは、1つの接続でエラーが起きても止まらずに、次の接続を待ち続けたいので、この書き方を使います。

```pycon
>>> try:
...     int("abc")
... except Exception as error:
...     print("エラー：", error)
...
エラー： invalid literal for int() with base 10: 'abc'
```

### コマンドの引数を受け取る

**目的：** 最後の動かす部分は、`python echo.py client こんにちは`の`client`と`こんにちは`を受け取って、クライアントとして動きます。打った引数の受け取り方を試します。

`python echo.py client こんにちは`のように実行すると、`sys`モジュールの`sys.argv`に、`["echo.py", "client", "こんにちは"]`のようなリストが入ります。0番目がファイル名、1番目から後ろが、後ろに打った引数です。

対話モードでは引数がないので、同じ形のリストを作って試します。

```pycon
>>> argv = ["echo.py", "client", "こんにちは", "世界"]
>>> argv[1]
'client'
>>> argv[2:]
['こんにちは', '世界']
>>> " ".join(argv[2:])
'こんにちは 世界'
```

`[2:]`は「2番目から最後まで」です。

試し終わったら、`exit()`で対話モードを終わります。

## TCPでつながるプログラムを書こう　`B01-NET-003-H2`

ブラウザもWebサーバーも、OSの**ソケット**という仕組みを使って、TCPでつながっています。送った文字に「echo: 」を付けて返すサーバー（**エコーサーバー**）と、そのクライアントを書きます。

サーバーとクライアントは、次の順番でやり取りします。

```mermaid
sequenceDiagram
  participant C as クライアント（send）
  participant S as サーバー（serve と handle）
  Note over S: create_server で<br>127.0.0.1:8007 を待つ
  C->>S: create_connection でつながる
  Note over S: accept() で接続を受け取る
  C->>S: sendall で「こんにちは」のバイト列を送る
  Note over S: handle：recv(1024) で受け取る
  S-->>C: sendall で「echo: こんにちは」を返す
  Note over C: recv して文字列に戻す
```

**作るファイル：** `03-net/03-tcp-port/echo.py`（作業フォルダ`1-workspace`の中）

2つのSTEPに分けて進めます。まずサーバーを作って`nc`でつなぎ、次に自分のクライアントを作ります。

### STEP 1：サーバーを作る（handle）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 03-net/03-tcp-port
touch 03-net/03-tcp-port/echo.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分（TODO 1）は、上の対話モードで`conn`に打った2行を思い出して、自分で書きます。

```python title="03-net/03-tcp-port/echo.py（STEP 1）"
"""TCPでつながって、送った文字をそのまま返す「エコーサーバー」と、そのクライアント。

使い方（ターミナルを2つ使う）:
    python 03-net/03-tcp-port/echo.py server
    python 03-net/03-tcp-port/echo.py client こんにちは
"""
import socket
import sys

HOST = "127.0.0.1"
PORT = 8007


def handle(conn):
    """1つの接続を受け持つ。届いたデータを、前に「echo: 」を付けて返す。"""
    with conn:
        # TODO 1: データを受け取り（conn.recv(1024)）、b"echo: " を前に付けて送り返そう（conn.sendall）
        ...


def serve(server_socket):
    """接続を待ち、来たら handle に渡す、をくり返す（完成済み）。"""
    while True:
        conn, address = server_socket.accept()
        print(f"{address} からつながりました")
        try:
            handle(conn)
        except Exception as error:      # handle の中でエラーが起きても、サーバーは動き続ける
            print(f"エラー：{error}")


if __name__ == "__main__":
    mode = sys.argv[1]                  # server か client
    if mode == "server":
        with socket.create_server((HOST, PORT)) as server_socket:
            print(f"{HOST}:{PORT} で待っています（Ctrl+C で止まります）")
            serve(server_socket)
```

`HOST`と`PORT`のように、全部大文字の名前は「プログラムの中で変えない値」（定数）を表す習慣です。

`serve`は完成済みです。`while True:`で、`accept()`で接続を受け取っては`handle`に渡す、をずっとくり返します。

TODO 1のヒント：`data = conn.recv(1024)`で受け取り、`conn.sendall(b"echo: " + data)`で返します。`with conn:`の中なので、スペース8つ字下げします。

ターミナルを2つ開きます。1つ目でサーバーを起動します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 03-net/03-tcp-port/echo.py server
```

2つ目のターミナルから、`nc`コマンドで送ってみます。`nc`は、TCPでつないで文字を送るコマンドです（`-w 2`は「2秒で切る」）。

```bash
echo "from nc" | nc -w 2 127.0.0.1 8007
```

```text
echo: from nc
```

1つ目のターミナルには「`('127.0.0.1', 54321)` からつながりました」のように表示されます。返事が来れば、STEP 1は完成です。サーバーは動かしたままにしておきます。

### STEP 2：クライアントを作る（send）

`serve`の下に`send`を書き足し、`if __name__ == "__main__":`の中に`else:`のところを書き足します。ファイルの後半は次のとおりです。

```python title="03-net/03-tcp-port/echo.py（STEP 2・後半）"
def serve(server_socket):
    # （STEP 1で書いたまま）


def send(message, host=HOST, port=PORT):
    """サーバーにつながり、message を送り、返事を文字列で返す。"""
    with socket.create_connection((host, port)) as s:
        # TODO 2: message を UTF-8 のバイトにして送り（s.sendall）、
        #         返事を受け取って（s.recv(1024)）文字列に戻して返そう
        ...


if __name__ == "__main__":
    mode = sys.argv[1]                  # server か client
    if mode == "server":
        with socket.create_server((HOST, PORT)) as server_socket:
            print(f"{HOST}:{PORT} で待っています（Ctrl+C で止まります）")
            serve(server_socket)
    else:
        message = " ".join(sys.argv[2:])
        print(send(message))
```

`send`の引数`host=HOST, port=PORT`は、01章01で試した「引数の初期値」です。省略すると`127.0.0.1`と`8007`になります。

TODO 2のヒント：

- `s.sendall(message.encode("utf-8"))`で送る
- `s.recv(1024)`で受け取ったバイト列を`.decode("utf-8")`で文字列に戻し、`return`する

保存したら、2つ目のターミナルで、自分のクライアントから送ってみます（1つ目のサーバーは動かしたまま）。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-NET-003-H2
python 03-net/03-tcp-port/echo.py client こんにちは
```

```text
echo: こんにちは
```

終わったら、1つ目のターミナルで`Ctrl+C`を押してサーバーを止めます。

**確認：** `check.py`で2/2になり、2つのターミナルで送受信できれば成功です。

!!! question "考えてみよう　`B01-NET-003-Q2`"

    サーバーを止めた状態で、クライアントを実行すると、どんなエラーが出るでしょうか。試して、エラーの名前から何が起きたかを説明してください。

## Claudeと答え合わせしよう

```text
B01-NET-003-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - IPアドレスが住所なら、ポート番号は部屋番号。どのアプリ宛てかを区別する
    - TCPは確認しながら確実に送る。UDPは確認せず速く送る
    - Web（HTTPS）は443番ポートとTCPを使う

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `nc: command not found`（WSL2） | `sudo apt install -y netcat-openbsd`でインストールする |
| ずっと終わらない | `Ctrl`＋`C`で止められる。相手がファイアウォールで返事をしない場合に起きる |

!!! next "次のレベル"

    中級では、TCPの接続の始め方（3ウェイハンドシェイク）や、サーバーでポートを開けたり閉じたりする方法を学びます。
