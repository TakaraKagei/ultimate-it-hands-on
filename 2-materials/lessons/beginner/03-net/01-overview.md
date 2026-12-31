---
id: B01-NET-001
title: ネットワークの全体像
level: 初級
area: ネットワーク
required: true
time_min: 95
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
---

# ネットワークの全体像

## このページでできるようになること

- 仕組みを構成図に描き、AIのレビューを手がかりに直せる
- クライアントとサーバーの関係を説明できる
- LANとWANの違いを説明できる
- データがパケットに分けられ、プロトコルに従って届くことを説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `03-net/01-overview/packets.py` | 自分で作る（`B01-NET-001-H3`） |
| `03-net/01-overview/architecture.drawio` | 自分で描く（`B01-NET-001-D1`） |

## まずイメージをつかもう

ネットワークは、郵便の仕組みに似ています。

手紙を出すとき、宛先の住所を書き、決められたルールで郵便局に預けます。郵便局から郵便局へとリレーされて、相手に届きます。コンピュータどうしの通信も、宛先（住所）とルールを決めて、機器から機器へリレーして届けます。

```mermaid
flowchart LR
  PC["あなたのPC<br>クライアント"] --> RT["家のルーター"]
  RT --> ISP["インターネット<br>たくさんのルーター"]
  ISP --> SV["Webサーバー"]
  subgraph LAN["LAN（家の中のネットワーク）"]
    PC
    RT
  end
```

## まず想像で構成図を描こう　`B01-NET-001-D1`

この章の仕組みをくわしく学ぶ前に、頭の中にあるイメージを、図にしてみます。まちがえてかまいません。描いた図はClaudeにレビューしてもらって直し、**この章の構成図**として、章の最後まで使います。

**作るファイル：** `03-net/01-overview/architecture.drawio`

### 道具：draw.io

| 項目 | やり方 |
|---|---|
| 開く | ブラウザで`app.diagrams.net`を開く。登録しなくても使える。公式のデスクトップ版もある |
| 図形 | 左の図形の一覧から、四角（部品）と円柱（データベース）を使う。人やサービスも、四角に名前を書くだけでよい |
| 名前 | 図形をダブルクリックして、役割の分かる名前を書く（例：「Webサーバー」） |
| 矢印 | 矢印の両端を、図形が青く光るところで離して、図形につなぐ |
| 囲み | 「家のLAN」「クラウド」のような範囲は、大きな四角で囲んで名前を書く |
| 保存 | 「ファイル」→「名前を付けて保存」。フォーマットは`.drawio`。保存したファイルを、上のフォルダに移す（フォルダがなければ作る） |

!!! info "AIは、構成図をどう読んでいるか"

    `.drawio`のファイルの中身は、文字（XML）です。図形の名前と、矢印が「どこから、どこへ」つながっているかが書かれています。このファイルを渡すと、Claudeはこの文字を読んでレビューします。

    - 矢印の端を図形につないでいないと、見た目はつながっていても、AIには何と何の矢印か分かりません
    - 名前のない図形は、何の部品なのかが伝わりません

    AIに見えている形は、次のコマンドで確かめられます。

    ```bash
    cd ~/ultimate-it-hands-on/1-workspace
    source ../.venv/bin/activate
    python diagram.py 03-net/01-overview/architecture.drawio
    ```

### 描くもの

あなたがブラウザで`https://example.com`を開いてから、ページが表示されるまでに、通信が通る道を図にします。

描き方は2つから選べます。何も見ずに描きたい人は、1つめのタブだけを読もう。

=== "流れから描く"

    次の流れが、図から読み取れるようにします。

    - あなたのPCから、家のLANを通って、インターネットに出るまで
    - 名前（example.com）から、IPアドレスを調べるところ
    - Webサーバーに届いて、ページが返ってくるまで

=== "文章を図に直す"

    次の文章を、図に直そう。太字が図形、「〜に」「〜から」が矢印です。

    1. **あなたのPC**（ブラウザ）は、Wi-Fiで**家のルーター**につながっている。PCとルーターが、家の中のネットワーク（LAN）
    2. PCは、まず**DNSサーバー**に「example.comのIPアドレスは？」と聞く。聞きに行く道も、ルーターを通る
    3. ルーターから先は、**インターネット**（たくさんのルーター）を通る
    4. 届いた先の**Webサーバー**は、443番のポート（サーバーの中の窓口の番号。03章03で学ぶ）で待っていて、HTTPSでページを返す

### 確かめる

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-NET-001-D1
```

チェックが見るのは、骨組み（だれが、何を通って、どこにつながるか）だけです。足りない部品や、もっと良い置き方は、Claudeに見てもらいます。

### Claudeにレビューしてもらう

```text
B01-NET-001-D1
architecture.drawio をレビューしてください。「描くもの」の流れに合わないところや、足りない部品を教えてください。答えは言わずに、ヒントからお願いします。
```

言われたことは、すぐに直さないで、どの流れに関係するかを確かめてから直そう。

!!! mydiagram "これが、この章の構成図"

    レビューで直した図を、この章のあいだ使います。このあとのレッスンでは、最初にこの図を開き、「今回学ぶのは図のどこか」を確かめてから進めます。

    このレッスンを読み終えたら、もう一度図を見直そう。分かったことを書きこんだり、まちがいに気づいたところを直したりしてかまいません。

## 仕組みを知ろう

### クライアントとサーバー

サービスをお願いする側を**クライアント**、サービスを提供する側を**サーバー**と呼びます。ブラウザ（クライアント）がWebサーバーに「このページをください」と頼み、サーバーがページを返します。

### LANとWAN

家や学校の中など、狭い範囲のネットワークを**LAN**、離れた場所どうしをつなぐ広い範囲のネットワークを**WAN**と呼びます。世界中のネットワークをつないだ、最も大きなネットワークが**インターネット**です。

### パケット

大きなデータは、そのまま送らず、小さな**パケット**に分けて送ります。パケットには、宛先などの情報が付いています。受け取った側で、元のデータに組み立て直します。

分けて送ると、途中で一部が壊れても、その部分だけ送り直せます。

### プロトコル

通信のための決まりごとを**プロトコル**と呼びます。言葉が通じる相手としか話せないように、同じプロトコルを使う機器どうしだから通信できます。インターネットでは、**TCP/IP**という一連のプロトコルが使われています。

### ルーター

ネットワークとネットワークの間で、パケットを宛先の方向へリレーする機器が**ルーター**です。家のルーターは、家のLANとインターネットをつないでいます。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>クライアント / サーバー | サービスを頼む側 / 提供する側 |
| <span class="term-star">★</span>LAN / WAN | 狭い範囲のネットワーク / 広い範囲のネットワーク |
| <span class="term-star">★</span>パケット（Packet） | 送るために小さく分けたデータ |
| <span class="term-star">★</span>プロトコル（Protocol） | 通信の決まりごと |
| <span class="term-star">★</span>TCP/IP | インターネットで使われる一連のプロトコル |
| <span class="term-star">★</span>ルーター（Router） | ネットワークの間でパケットをリレーする機器 |

!!! question "考えてみよう　`B01-NET-001-Q1`"

    スマホで動画を見るとき、スマホとYouTubeのコンピュータは、それぞれクライアントとサーバーのどちらでしょうか。

    また、動画のデータを1つの大きなかたまりではなく、パケットに分けて送るのはなぜでしょうか。

## やってみよう　`B01-NET-001-H1`

自分の家（または学校）のネットワークを図にしてみます。紙かVS Codeのメモに、次を書き込みましょう。

1. 自分のPCやスマホ
2. ルーター（Wi-Fiの機械）
3. インターネット
4. よく見るWebサービス（例：検索サイト）

それぞれを線でつなぎ、「LANの範囲」を丸で囲みます。

**確認：** PCからWebサービスまで、ルーターを通って線がつながっていれば成功です。

## 確かめてみよう　`B01-NET-001-H2`

描いた図のとおりに通信が進んでいるか、`traceroute`で確かめます。`traceroute`は、相手に届くまでに通る機械（ルーター）を、近い順に表示するコマンドです。

```bash title="一般形"
traceroute -m 最大の数 -q 1 ホスト名   # 相手に届くまでに通るルーターを、近い順に表示する（-m は調べる数の上限、-q 1 は1回ずつ）
```

=== "macOS"

    ```bash
    traceroute -m 5 -q 1 example.com
    ```

=== "Linux・WSL2"

    ```bash
    sudo apt install -y traceroute    # 入っていない場合だけ
    traceroute -m 5 -q 1 example.com
    ```

| オプション | 意味 |
|---|---|
| `-m 5` | 5か所目までで止める（全部は表示しない） |
| `-q 1` | 1か所につき1回だけ調べる |

表示の例です（IPアドレスや名前は、家や会社のネットワークによって変わります）。

```text
traceroute to example.com (…), 5 hops max, 40 byte packets
 1  192.168.1.1 (192.168.1.1)  4.012 ms
 2  xxxxx.example-isp.ne.jp (…)  6.240 ms
 3  yyyyy.example-isp.ne.jp (…)  7.402 ms
 4  …
```

- 1行目は、たいてい自分の家の**ルーター**です（`192.168.`などで始まるプライベートIPアドレス）
- 2行目からは、契約しているインターネット接続の会社（ISP）の機械です
- 途中が`*`だけの行は、その機械が返事をしない設定になっているだけで、故障ではありません

**確認：** 1行目のルーターと、その先にISPの機械が並んでいることを確かめ、自分の図に書き足せたら成功です。

!!! info "制作時の確認"

    macOSで実行して確かめました。Linux・WSL2の手順は、制作時には確かめていません（未検証）。WSL2では、1行目にWindowsとWSL2の間の仮想的なネットワークの機械（`172.`で始まるアドレスなど）が出ることがあります。

??? info "補足：OSI参照モデル"

    通信の仕組みを、役割ごとに7つの層に分けて整理した考え方を**OSI参照モデル**と呼びます。「ケーブルや電波」「隣の機器まで届ける」「宛先まで届ける」「アプリどうしのやり取り」のように、下から順に役割を分けます。実際のインターネットはTCP/IPで動いていますが、問題の場所を話し合うときの共通の言葉として使われます。

## H3で使う書き方を小さく試そう

H3では、メッセージを決まった文字数ずつに切り分けたり、ばらばらの順番を並べ直したりします。使う書き方を、先に対話モードで試します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

### 決まった文字数ずつ切り出す

02章03で試した`range(始まり, 終わり, 間隔)`と、スライス`[a:b]`を組み合わせると、文字列を決まった文字数ずつに切り分けられます。最後の切れ端が短くても、スライスはエラーになりません。

```pycon
>>> message = "abcdefghijkl"
>>> len(message)
12
>>> list(range(0, len(message), 5))
[0, 5, 10]
>>> message[0:5]
'abcde'
>>> message[10:15]
'kl'
```

`range`に数を1つだけ書くと、`0`からその数の手前までになります。

```pycon
>>> list(range(4))
[0, 1, 2, 3]
```

### タプルのリストを並べかえる

`sorted`でタプルのリストを並べかえると、タプルの最初の要素の順に並びます。パケットの「番号」を最初に入れておけば、番号の順に並べ直せます。

```pycon
>>> packets = [(2, "c"), (0, "a"), (1, "b")]
>>> sorted(packets)
[(0, 'a'), (1, 'b'), (2, 'c')]
>>> for number, data in sorted(packets):
...     print(number, data)
...
0 a
1 b
2 c
```

### リストのスライスとコピー

リストにもスライスが使えます。`[:3]`のように始まりを省くと「最初から」、`[:]`のように両方を省くと「全部」です。`リスト[:]`は、同じ中身の**別のリスト**（コピー）を作ります。コピーを変えても、元のリストは変わりません。

`pop(番号)`のように番号を書くと、最後ではなく、その番号の要素を取り除きます。

```pycon
>>> nums = [0, 1, 2, 3, 4]
>>> nums[:3]
[0, 1, 2]
>>> copy = nums[:]
>>> copy.pop(2)
2
>>> copy
[0, 1, 3, 4]
>>> nums
[0, 1, 2, 3, 4]
```

### not in

`値 not in 並び`は、`in`の逆で、「並びの中にその値がないか」を調べます。

```pycon
>>> received = [0, 1, 3]
>>> 2 in received
False
>>> 2 not in received
True
```

### ばらばらに並べかえる

`random`モジュールは、でたらめな数（乱数）を扱います。`random.shuffle(リスト)`は、リストの要素をばらばらの順番に並べかえます。`random.seed(数)`で始まりの数を決めておくと、何回動かしても同じ並べ方になります（結果を確かめやすくするため）。

```pycon
>>> import random
>>> random.seed(1)
>>> cards = [0, 1, 2, 3, 4, 5]
>>> random.shuffle(cards)
>>> cards
[2, 3, 5, 0, 4, 1]
```

試し終わったら、`exit()`で対話モードを終わります。

## パケットに分けて送ろう　`B01-NET-001-H3`

インターネットでは、データを小さな**パケット**に分けて送ります。パケットは別々の道を通ることがあるので、届く順番が入れ替わったり、途中でなくなったりします。それでも元のデータに戻せるのは、パケットに番号が付いているからです。これをコードで再現します。

作るプログラムでは、メッセージが次のように旅をします。

```mermaid
flowchart TD
  M["メッセージ"] -->|"split_message<br>5文字ずつ・番号付き"| P["0番 1番 2番 3番 …"]
  P -->|"届く順番が<br>ばらばらになる"| A["3番 0番 2番 1番 …"]
  A -->|"reassemble<br>番号の順に並べる"| R["元のメッセージ"]
  A -->|"find_missing<br>ない番号を探す"| X["届いていない番号"]
```

**作るファイル：** `03-net/01-overview/packets.py`（作業フォルダ`1-workspace`の中）

関数を1つ書くたびに動かして確かめます。3つのSTEPに分けて進めます。

### STEP 1：パケットに分ける（split_message）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 03-net/01-overview
touch 03-net/01-overview/packets.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分（TODO 1）は、上で試した書き方を思い出して、自分で書きます。

```python title="03-net/01-overview/packets.py（STEP 1）"
"""メッセージをパケットに分けて送り、受け取った側で組み立て直すプログラム。

インターネットでは、データは小さなパケットに分けて送られます。
パケットは別々の道を通ることがあり、届く順番がばらばらになったり、途中でなくなったりします。
そこで、それぞれのパケットに「番号」を付けておきます。
"""
import random


def split_message(message, size):
    """message を size 文字ずつに分け、(番号, 中身) のリストにする。番号は0から。"""
    packets = []
    number = 0
    for start in range(0, len(message), size):
        # TODO 1: message の start 文字目から size 文字を切り出し、(number, 中身) の組にして packets に足そう。
        #         そのあと number を1増やす
        ...
    return packets


if __name__ == "__main__":
    message = "インターネットでは、データを小さなパケットに分けて送ります。"
    packets = split_message(message, 5)
    print(f"{len(packets)}個のパケットに分けました：{packets[:3]} …")
```

TODO 1のヒント：

- 切り出すのは`message[start:start + size]`
- `(number, 切り出した中身)`のタプルを、`packets.append(...)`で足す。かっこが二重になる
- そのあと`number += 1`

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 03-net/01-overview/packets.py
```

```text
6個のパケットに分けました：[(0, 'インターネ'), (1, 'ットでは、'), (2, 'データを小')] …
```

`packets[:3]`で、最初の3つだけを表示しています。同じになれば、STEP 1は完成です。

### STEP 2：組み立て直す（reassemble）

`split_message`の下に`reassemble`を書き足し、`if __name__ == "__main__":`の中に、届く順番をばらばらにして組み立て直す行を書き足します。ファイルの後半は次のとおりです。

```python title="03-net/01-overview/packets.py（STEP 2・後半）"
def split_message(message, size):
    # （STEP 1で書いたまま）


def reassemble(packets):
    """届いたパケット（順番はばらばら）を、番号の順に並べて、元のメッセージに戻す。"""
    message = ""
    for number, data in sorted(packets):
        # TODO 2: data を message の後ろにつなげよう
        ...
    return message


if __name__ == "__main__":
    message = "インターネットでは、データを小さなパケットに分けて送ります。"
    packets = split_message(message, 5)
    print(f"{len(packets)}個のパケットに分けました：{packets[:3]} …")

    random.seed(1)
    arrived = packets[:]
    random.shuffle(arrived)                       # 届く順番がばらばらになる
    order = []
    for number, data in arrived:
        order.append(number)
    print(f"届いた順番：{order}")
    print(f"組み立て直した結果：{reassemble(arrived)}")
```

`arrived = packets[:]`で、パケットのコピーを作ってから、`random.shuffle`でばらばらにしています。`order`は、届いた順番の番号だけを集めたリストです。

TODO 2のヒント：`message += data`の1行です。`sorted(packets)`で番号の順に並んでいるので、前から順につなげれば元に戻ります。

```bash
python 03-net/01-overview/packets.py
```

```text
6個のパケットに分けました：[(0, 'インターネ'), (1, 'ットでは、'), (2, 'データを小')] …
届いた順番：[2, 3, 5, 0, 4, 1]
組み立て直した結果：インターネットでは、データを小さなパケットに分けて送ります。
```

### STEP 3：届いていない番号を探す（find_missing）

最後に、`reassemble`の下に`find_missing`を書き足し、`if __name__ == "__main__":`の最後に、パケットを1つなくして試す行を書き足します。

```python title="03-net/01-overview/packets.py（STEP 3・後半）"
def reassemble(packets):
    # （STEP 2で書いたまま）


def find_missing(packets, total):
    """全部で total 個のはずのパケットのうち、届いていない番号をリストで返す。"""
    received = []
    for number, data in packets:
        received.append(number)
    missing = []
    for n in range(total):
        # TODO 3: n が received の中になければ、missing に足そう
        ...
    return missing


if __name__ == "__main__":
    message = "インターネットでは、データを小さなパケットに分けて送ります。"
    packets = split_message(message, 5)
    print(f"{len(packets)}個のパケットに分けました：{packets[:3]} …")

    random.seed(1)
    arrived = packets[:]
    random.shuffle(arrived)                       # 届く順番がばらばらになる
    order = []
    for number, data in arrived:
        order.append(number)
    print(f"届いた順番：{order}")
    print(f"組み立て直した結果：{reassemble(arrived)}")

    lost = arrived[:]
    lost.pop(2)                                   # 途中で1つなくなる
    print()
    print(f"1つなくなった場合、届いていない番号：{find_missing(lost, len(packets))}")
```

`find_missing`は、まず届いた番号だけを`received`に集めます。そのあと、0から`total - 1`までの番号を1つずつ調べます。

TODO 3のヒント：`if n not in received:`の中で、`missing.append(n)`します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-NET-001-H3
python 03-net/01-overview/packets.py
```

```text
6個のパケットに分けました：[(0, 'インターネ'), (1, 'ットでは、'), (2, 'データを小')] …
届いた順番：[2, 3, 5, 0, 4, 1]
組み立て直した結果：インターネットでは、データを小さなパケットに分けて送ります。

1つなくなった場合、届いていない番号：[5]
```

順番がばらばらに届いても、番号で並べ直せば元に戻ります。なくなった番号が分かれば、「5番をもう一度送って」と頼めます。この「番号で並べ直す・足りない分を送り直してもらう」は、2つ先のレッスン（`B01-NET-003`）で学ぶTCPがしていることです。

**確認：** `check.py`で3/3になれば成功です。

## Claudeと答え合わせしよう

```text
B01-NET-001-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - サービスを頼む側がクライアント、提供する側がサーバー
    - データはパケットに分けて、プロトコル（決まりごと）に従って送る
    - ルーターがネットワークの間でパケットをリレーする

!!! next "次のレベル"

    中級では、OSI参照モデルの各層の詳しい役割や、スイッチによるLANの構築を学びます。
