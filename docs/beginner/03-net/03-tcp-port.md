---
id: B01-NET-003
title: TCP・UDPとポート
level: 初級
area: ネットワーク
required: true
time_min: 45
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
---

# TCP・UDPとポート

## このページでできるようになること

- ポート番号が何のためにあるか説明できる
- TCPとUDPの違いを、使われる場面と合わせて説明できる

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

## TCPでつながるプログラムを書こう　`B01-NET-003-H2`

ブラウザもWebサーバーも、OSの**ソケット**という仕組みを使って、TCPでつながっています。送った文字に「echo: 」を付けて返すサーバー（**エコーサーバー**）と、そのクライアントを書きます。

`exercises/beginner/net/003/starter/echo.py`の`____`を書き換えます。

- TODO 1：`handle`（サーバー側）　受け取ったデータの前に「echo: 」を付けて送り返す
- TODO 2：`send`（クライアント側）　つながって、送って、返事を受け取る

```bash
cd ~/ultimate-it-hands-on
source .venv/bin/activate
python exercises/beginner/net/003/check.py
```

合格したら、ターミナルを2つ開いて、本当につないでみます。1つ目でサーバーを起動します。

```bash
cd ~/ultimate-it-hands-on
source .venv/bin/activate
python exercises/beginner/net/003/starter/echo.py server
```

2つ目のターミナルから、自分のクライアントと`nc`の両方で送ってみます。

```bash
cd ~/ultimate-it-hands-on
source .venv/bin/activate
python exercises/beginner/net/003/starter/echo.py client こんにちは
echo "from nc" | nc -w 2 127.0.0.1 8007
```

```text
echo: こんにちは
echo: from nc
```

1つ目のターミナルには「`('127.0.0.1', 54321)` からつながりました」のように表示されます。この`54321`は、クライアント側のポート番号です。OSが空いている番号を自動で選ぶので、毎回変わります。終わったら、1つ目のターミナルで`Ctrl+C`を押してサーバーを止めます。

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
