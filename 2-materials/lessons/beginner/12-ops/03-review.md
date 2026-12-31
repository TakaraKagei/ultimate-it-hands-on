---
id: B01-OPS-003
title: 第4部 確認問題
level: 初級
area: 運用・監視・SRE
required: true
time_min: 65
cost: 無料
env: [ブラウザ]
checked: 2026-12-21
---

# 第4部 確認問題

第4部「守る・支える」（11 セキュリティ・12 運用・監視）のまとめです。

## ここまでで、できるようになったこと

- 認証・認可・最小権限・ハッシュなど、セキュリティの基本を説明できる
- 安全でないコードを見つけて、直し方を説明できる
- ITに関わる法律・ライセンスの基本を説明できる
- ログを集計し、ヘルスチェックとログから障害の原因を調べられる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `12-ops/03-review/monitor.py` | 自分で作る（`B01-OPS-003-H1`） |

!!! mydiagram "今回の構成図"

    12章の最初に描いた自分の構成図（`12-ops/01-monitoring/architecture.drawio`）を開いて、横に置こう。

    - この確認問題は、図の全体（ログ・メトリクス・アラート・調査）を使います
    - 解き終わったら、図に足りなかったものを描き足そう

## 小さな監視ツールを作ろう　`B01-OPS-003-H1`

第4部のまとめとして、Webサーバーを2秒ごとに確かめる、小さな監視ツールを作ります。06章のHTTP、02章のプロセス、12章の監視とアラートをつなげます。

1回失敗しただけで知らせると、たまたまの失敗で夜中に何度も起こされてしまいます。そこで、「**3回続けて**失敗したら知らせる（ALERT）」「直ったら知らせる（RECOVERED）」とします。

`Alerter`は、続けて失敗した回数を覚えておき、次のように状態を変えます（`threshold`が3のとき）。

```mermaid
stateDiagram-v2
  [*] --> 正常
  正常 --> 失敗が続いている: 失敗
  失敗が続いている --> 正常: 成功
  失敗が続いている --> 知らせている: 3回続いたら ALERT
  知らせている --> 正常: 成功したら RECOVERED
```

### 設計で使う書き方を小さく試そう

**これから何をするか：** この演習では、`monitor.py`に、Webサーバーを2秒ごとに確かめて、続けて失敗したら知らせる「監視」のプログラムを作ります。自分で書くのは、次の2つです。

- `check(url, timeout=2)`：URLにアクセスして、成功したか（200番台か）と、かかったミリ秒を返す
- `Alerter.record(ok)`：1回分の結果を受け取り、続けて`threshold`回失敗したら`"ALERT"`、直ったら`"RECOVERED"`を返す

かかった時間は、03章05で試した`time.perf_counter()`を使えば測れます。`Alerter`は、クラスと`if`で書けます。新しいのは、`check`でURLにアクセスする書き方と、最後の部分の時刻の表示です。対話モードで試しておきます。

| 順 | 試すこと | 設計のどこで使うか |
|---|---|---|
| 1 | URLにアクセスして、ステータスコードを受け取る・失敗を受け止める | `check`で、成功か失敗かを決める |
| 2 | 今の時刻を「時:分:秒」の文字列にする | 最後の部分で、結果の行の先頭に時刻を付ける |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

#### 1. URLにアクセスして、ステータスコードを受け取る・失敗を受け止める

**目的：** `check`は、URLにGETのリクエストを送って、ステータスコードが200番台なら成功とします。サーバーが止まっているとき（つながらない）・時間切れ・404や500が返ったときは、エラーが起きます。監視のプログラムがそこで止まっては困るので、エラーを受け止めて「失敗」として扱います。03章04では、GETのリクエストを自分で組み立てました。その仕事を代わりにしてくれる道具を使います。

```python title="一般形"
import urllib.request
try:
    with urllib.request.urlopen(URL, timeout=秒) as response:   # URL に GET を送る
        response.status                                         # ステータスコード
except OSError:     # つながらない・時間切れ・404 や 500 は、どれも OSError の仲間
    失敗したときの処理
```

誰も待ち受けていないポートで試して、失敗したときに何が起きるかを見ます。

```pycon
>>> import urllib.request
>>> try:
...     with urllib.request.urlopen("http://127.0.0.1:9/", timeout=2) as response:
...         print(response.status)
... except OSError as error:
...     print("失敗：", error)
...
失敗： <urlopen error [Errno 61] Connection refused>
```

| 行 | すること |
|---|---|
| `urllib.request.urlopen("http://127.0.0.1:9/", timeout=2)` | 9番ポートにGETを送る。2秒たっても答えがなければ、時間切れにする |
| `print(response.status)` | うまくいけば、ステータスコード（`200`など）を表示する。ここでは、つながらないので実行されない |
| `except OSError as error:` | つながらないエラーを受け止めて、内容を表示する。`check`では、ここで`ok`を`False`にする |

Linux・WSL2では`[Errno 111]`と表示されます。

#### 2. 今の時刻を「時:分:秒」の文字列にする

**目的：** 監視の結果は、`10:15:02 OK  3ms`のように、いつの結果かが分かる形で1行ずつ表示します。そのために、今の時刻を文字列にします。

```python title="一般形"
time.strftime("形")   # 今の時刻を、形の文字列にする（%H は時、%M は分、%S は秒）
```

```pycon
>>> import time
>>> time.strftime("%H:%M:%S")
'01:32:13'
```

表示は、実行した時刻になります。設計では、`f"…"`の中に`{time.strftime('%H:%M:%S')}`と書いています（外側が`"`なので、中は`'`で囲みます）。

試し終わったら、`exit()`で対話モードを終わります。

### 書いてみよう

**作るファイル：** `12-ops/03-review/monitor.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 12-ops/03-review
touch 12-ops/03-review/monitor.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:12-ops/03-review/monitor.py -->
**`12-ops/03-review/monitor.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="12-ops/03-review/monitor.py（ファイル全体の形）"
"""Webサーバーを定期的に確かめ、続けて失敗したら知らせる、小さな監視ツール（第4部のまとめ）。"""
import sys
import time
import urllib.request


def check(url, timeout=2):
    """URL にアクセスし、(成功したか, かかったミリ秒) を返す。200番台なら成功。"""
    ...  # 自分で書く


class Alerter:
    """結果を順に受け取り、知らせるべきときに文字列を返す。"""

    def __init__(self, threshold=3):
        ...  # 自分で書く

    def record(self, ok):
        """1回分の結果（成功なら True）を受け取り、"ALERT"・"RECOVERED"・None のどれかを返す。"""
        ...  # 自分で書く


if __name__ == "__main__":
    url = "http://localhost:8011/"
    if len(sys.argv) > 1:              # 確かめる URL を指定されたら、そこにする
        url = sys.argv[1]
    alerter = Alerter()
    print(f"{url} を2秒ごとに確かめます。Ctrl+C で終わります。")
    try:
        while True:
            ok, ms = check(url)
            event = alerter.record(ok)
            mark = "NG "
            if ok:
                mark = "OK "
            if event is None:
                event = ""
            print(f"{time.strftime('%H:%M:%S')} {mark} {ms}ms {event}")
            time.sleep(2)
    except KeyboardInterrupt:
        print("\n終わります")
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""Webサーバーを定期的に確かめ、続けて失敗したら知らせる、小さな監視ツール（第4部のまとめ）。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `check(url, timeout=2)` | URL にアクセスし、(成功したか, かかったミリ秒) を返す。200番台なら成功。 |

4. クラス`Alerter`を作ります（1行目は`class Alerter:`）。結果を順に受け取り、知らせるべきときに文字列を返す。

    `Alerter(threshold=3)`で作ったときに、`__init__`で次の属性を用意します。

    | 属性 | 最初の値 | 意味 |
    |---|---|---|
    | `self.threshold` | `threshold` | 引数をそのまま覚える |
    | `self.failures` | `0` | 続けて失敗した回数 |
    | `self.alerting` | `False` | 今、異常を知らせている最中か |

    次のメソッドを、**中身を自分で考えて**書きます。

    | メソッド | すること |
    |---|---|
    | `Alerter.record(ok)` | 1回分の結果（成功なら True）を受け取り、`"ALERT"`・`"RECOVERED"`・None のどれかを返す。 |

5. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `check`：最初に `start = time.perf_counter()` で時刻を測っておく。最後に `round((time.perf_counter() - start) * 1000)` で、かかったミリ秒を求める
- `check`：`urllib.request.urlopen(url, timeout=timeout)` で開き、ステータス（`status`）が 200〜299 なら `ok` を True にする。つながらない・時間切れ・404 などのときは `OSError` が起きるので、`try` / `except OSError` で受け止めて `ok` を False にする
- `Alerter.record`：成功したとき：知らせている最中なら `"RECOVERED"` を返し、状態を戻す。失敗したとき：回数を1増やし、`threshold` 回目で1回だけ `"ALERT"` を返す。それ以外は None を返す
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-OPS-003-H1
```

合格したら、ターミナルを2つ使って、本当に監視してみます。

```bash
# ターミナル1：監視される、Webサーバー（02-os のフォルダの中身を返す）
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python -m http.server 8011 --bind 127.0.0.1 --directory 02-os
```

`--bind 127.0.0.1`は、自分のパソコンの中からだけつなげるようにする指定です。

```bash
# ターミナル2：監視ツール
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 12-ops/03-review/monitor.py
```

監視が動き出したら、ターミナル1で`Ctrl`＋`C`を押してサーバーを止めます。しばらくしてから、同じコマンドでサーバーをもう一度起動します。

```text
http://localhost:8011/ を2秒ごとに確かめます。Ctrl+C で終わります。
15:13:13 OK  15ms
15:13:15 OK  3ms
15:13:17 NG  3ms
15:13:19 NG  3ms
15:13:21 NG  2ms ALERT
15:13:23 NG  3ms
15:13:25 OK  6ms RECOVERED
15:13:27 OK  3ms
```

**確認：** `check.py`で3/3になり、サーバーを止めてから3回目で`ALERT`、起動し直すと`RECOVERED`が表示されれば成功です。終わったら、両方のターミナルで`Ctrl`＋`C`を押します。

!!! question "`B01-OPS-003-Q6`"

    この監視ツールを、監視されるサーバーと同じパソコンで動かしています。このパソコンそのものが止まったら、何が起きるでしょうか。本物の監視の仕組みでは、どう工夫するとよいでしょうか。

## 問題

1問ずつ、自分の考えをこの章のノート（`progress/note_12.md`）に書いてから、Claudeと答え合わせしましょう。

!!! question "`B01-OPS-003-Q1`"

    ネットショップで、パスワードの保存、権限の設定、秘密情報の管理の3つについて、それぞれ「やってはいけないこと」と「正しいやり方」を説明してください。

!!! question "`B01-OPS-003-Q2`"

    バックアップは、セキュリティ（11章）と運用（12章）の両方に出てきました。それぞれの章では、どんな問題からデータを守るために使われていたでしょうか。

!!! question "`B01-OPS-003-Q3`"

    「サイトが遅い」という問い合わせが来ました。この部で学んだことを使って、調べる手順を考えてください。

!!! question "`B01-OPS-003-Q4`"

    ログには、障害の調査に役立つ情報をたくさん書きたいです。一方で、ログに書いてはいけない情報もあります。それはどんな情報で、なぜでしょうか。

!!! question "`B01-OPS-003-Q5`"

    オープンソースのライブラリを使ってアプリを作り、公開します。セキュリティと法律の両方の観点から、気をつけることを挙げてください。

## Claudeと答え合わせしよう

```text
B01-OPS-003-Q3
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - 第4部は「守る・支える」。第5部では、データとAIを学ぶ
    - 分からなかった問題は、該当する章に戻って読み直そう
