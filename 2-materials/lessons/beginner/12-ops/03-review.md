---
id: B01-OPS-003
title: 第4部 確認問題
level: 初級
area: 運用・監視・SRE
required: true
time_min: 45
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

## 小さな監視ツールを作ろう　`B01-OPS-003-H1`

第4部のまとめとして、Webサーバーを2秒ごとに確かめる、小さな監視ツールを作ります。06章のHTTP、02章のプロセス、12章の監視とアラートをつなげます。

1回失敗しただけで知らせると、たまたまの失敗で夜中に何度も起こされてしまいます。そこで、「**3回続けて**失敗したら知らせる（ALERT）」「直ったら知らせる（RECOVERED）」とします。

**作るファイル：** `12-ops/03-review/monitor.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 12-ops/03-review
touch 12-ops/03-review/monitor.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`や「ここを自分で書く」の部分は、説明を読んで自分で考えて書きます。

```python title="12-ops/03-review/monitor.py"
"""Webサーバーを定期的に確かめ、続けて失敗したら知らせる、小さな監視ツール（第4部のまとめ）。

1回の失敗ですぐ知らせると、たまたまの失敗で何度も起こされてしまいます。
「3回続けて失敗したら知らせる」「直ったら知らせる」とするのが、よくある工夫です。
"""
import sys
import time
import urllib.request


def check(url, timeout=2):
    """URL にアクセスし、(成功したか, かかったミリ秒) を返す。200番台なら成功。"""
    start = time.perf_counter()
    try:
        # TODO 1: urllib.request.urlopen(url, timeout=timeout) で開き、ステータス（status）が 200〜299 なら ok を True にしよう
        ...
    except OSError:          # つながらない・時間切れ・404 や 500（HTTPError）など
        ok = False
    return ok, round((time.perf_counter() - start) * 1000)


class Alerter:
    """結果を順に受け取り、知らせるべきときに文字列を返す。"""

    def __init__(self, threshold=3):
        self.threshold = threshold
        self.failures = 0        # 続けて失敗した回数
        self.alerting = False    # 今、異常を知らせている最中か

    def record(self, ok):
        # TODO 2: 成功したら、知らせている最中なら "RECOVERED" を返して状態を戻す。
        #         失敗したら回数を1増やし、threshold 回になったときに1回だけ "ALERT" を返す。
        #         それ以外は None を返す
        ...


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8011/"
    alerter = Alerter()
    print(f"{url} を2秒ごとに確かめます。Ctrl+C で終わります。")
    try:
        while True:
            ok, ms = check(url)
            event = alerter.record(ok)
            print(f"{time.strftime('%H:%M:%S')} {'OK ' if ok else 'NG '} {ms}ms {event or ''}")
            time.sleep(2)
    except KeyboardInterrupt:
        print("\n終わります")
```

骨組みの`...`の部分を、自分で書きます。

- TODO 1：`urllib.request.urlopen`でURLを開き、ステータスが200番台なら成功にする
- TODO 2：続けて失敗した回数を数え、ちょうど3回で1回だけ`ALERT`、成功したら`RECOVERED`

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

1問ずつ、自分の考えを`progress/notes.md`に書いてから、Claudeと答え合わせしましょう。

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
