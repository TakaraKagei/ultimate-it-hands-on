---
id: B01-OPS-002
title: 障害を調べよう
level: 初級
area: 運用・監視・SRE
required: true
time_min: 50
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
sources:
  - title: "Python ドキュメント：logging"
    url: "https://docs.python.org/ja/3/library/logging.html"
---

# 障害を調べよう

## このページでできるようになること

- アクセスログを集計して、エラー率や応答時間を求められる
- ログから、障害がいつ始まり、いつ終わったかを調べられる
- ヘルスチェックとログを使って、障害の原因を見つけられる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `12-ops/02-incident/analyze.py` | 自分で作る（`B01-OPS-002-H1`） |
| `12-ops/02-incident/logs/` | 調べるログ |
| `12-ops/02-incident/service/` | 調べる対象のサービス |

!!! mydiagram "今回の構成図"

    12章の最初に描いた自分の構成図（`12-ops/01-monitoring/architecture.drawio`）を開いて、横に置こう。

    - 今回調べるのは、図の「ログ」です。ログから、エラー率と応答時間と、最初のエラーの時刻を数えます
    - 図のログから担当者への道に「集計する（Python）」と書きこもう

## まずイメージをつかもう

ある日の10時30分、「10時過ぎに、アプリがとても遅かった」「エラーが出た」という問い合わせが来ました。手元には、10時から10時30分までのアクセスログがあります。

ログを1行ずつ目で読むのは大変です。プログラムで集計して、全体の様子をつかみます。

```mermaid
flowchart LR
  L["アクセスログ<br>144行"] --> P["集計する<br>Python"]
  P --> R1["エラー率"]
  P --> R2["平均応答時間"]
  P --> R3["最初のエラーの時刻"]
```

## 仕組みを知ろう

### アクセスログ

`12-ops/02-incident/logs/access.log`は、1行が1つのリクエストです。

```text
2026-12-21T10:00:08 GET /api/items 200 51ms
```

| 部分 | 意味 |
|---|---|
| `2026-12-21T10:00:08` | 時刻 |
| `GET /api/items` | メソッドとパス |
| `200` | ステータスコード（03章） |
| `51ms` | 応答時間（レイテンシ） |

500番台は、サーバー側のエラーです。404（見つからない）は、利用者がない場所にアクセスしただけなので、サーバーの障害とは分けて考えます。

### ヘルスチェック

**ヘルスチェック**は、「サーバーが正しく動ける状態か」を答えるための入口（例：`/health`）です。監視の仕組みが定期的にアクセスし、異常（503など）が返ったらアラートを出します。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| ☆ヘルスチェック | サーバーが正しく動ける状態かを確かめる仕組み |
| ☆スループット | 一定時間に処理できるリクエストの数 |

## コードを読もう

このあと作る`12-ops/02-incident/analyze.py`に、そのまま打ち込む`parse`関数です。先に読んでおきます。

```python
def parse(line):
    """ログの1行を、辞書にして返す。"""
    time, method, path, status, ms = line.split()
    return {
        "time": time,
        "method": method,
        "path": path,
        "status": int(status),
        "ms": int(ms.removesuffix("ms")),
    }
```

`time, method, path, status, ms = line.split()`は、分けた5つを、5つの変数に順に入れます（01章02）。`ms.removesuffix("ms")`は、`51ms`の後ろの`ms`を取り除いて`51`にします（12章01で試しました）。

!!! question "読んで説明しよう　`B01-OPS-002-Q1`"

    - `line.split()`は、何を区切りにして、行を分けているでしょうか。
    - `int(status)`のように、ステータスコードを整数にしているのはなぜでしょうか。（ヒント：`status >= 500`）

## 自分で書いてみよう　`B01-OPS-002-H1`

3つの関数は、同じ記録のリストから、それぞれ別の数字を取り出します。

```mermaid
flowchart LR
  R["records<br>時刻・ステータス・ms の辞書のリスト"] -->|"error_rate"| E["500以上の割合 %"]
  R -->|"average_ms"| A["応答時間の平均"]
  R -->|"first_error_time"| F["最初に500以上が<br>出た時刻"]
```

**作るファイル：** `12-ops/02-incident/analyze.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 12-ops/02-incident
touch 12-ops/02-incident/analyze.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:12-ops/02-incident/analyze.py -->
**`12-ops/02-incident/analyze.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="12-ops/02-incident/analyze.py（ファイル全体の形）"
"""アクセスログを集計して、障害の様子を調べるプログラム。"""

from pathlib import Path

LOG = Path(__file__).resolve().parent / "logs" / "access.log"


def parse(line):
    """ログの1行を、辞書にして返す。"""
    time, method, path, status, ms = line.split()
    return {
        "time": time,
        "method": method,
        "path": path,
        "status": int(status),
        "ms": int(ms.removesuffix("ms")),
    }


def load(path=LOG):
    """ログファイルを読み、1行ずつ辞書にしたリストを返す。"""
    lines = path.read_text(encoding="utf-8").splitlines()
    return [parse(line) for line in lines if line.strip()]


def error_rate(records):
    """ステータスコードが500以上のリクエストの割合（%）を返す。小数第1位まで（round）。"""
    ...  # 自分で書く


def average_ms(records):
    """応答時間の平均（ミリ秒）を、整数（round）で返す。"""
    ...  # 自分で書く


def first_error_time(records):
    """最初に500以上のエラーが起きた時刻を返す。エラーがなければ None を返す。"""
    ...  # 自分で書く


if __name__ == "__main__":
    records = load()
    print("リクエスト数:", len(records))
    print("エラー率:", error_rate(records), "%")
    print("平均応答時間:", average_ms(records), "ms")
    print("最初のエラー:", first_error_time(records))
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""アクセスログを集計して、障害の様子を調べるプログラム。"""`
2. 使うモジュールを読み込みます：`from pathlib import Path`
3. 決まった値を、形のとおりに書きます。

4. 下準備の関数`parse`・`load`は、形のとおりに打ち込みます。

5. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `error_rate(records)` | ステータスコードが500以上のリクエストの割合（%）を返す。小数第1位まで（`round`）。 |
    | `average_ms(records)` | 応答時間の平均（ミリ秒）を、整数（`round`）で返す。 |
    | `first_error_time(records)` | 最初に500以上のエラーが起きた時刻を返す。エラーがなければ None を返す。 |

6. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `error_rate`：500以上のリクエストを数えて、全体に対する割合（%）を返す
- `average_ms`：応答時間（`ms`）の平均を返す
- `first_error_time`：先頭から順に見て、最初にステータスコードが500以上になった行の `time` を返す
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-OPS-002-H1
```

## 結果を確認しよう

```text
✅ 1 エラー率
✅ 2 平均応答時間
✅ 3 最初のエラー

合格：3/3。Claudeと答え合わせをしてみよう。
```

合格したら、実際のログを集計してみます。

```bash
python 12-ops/02-incident/analyze.py
```

```text
リクエスト数: 144
エラー率: 13.2 %
平均応答時間: 721 ms
最初のエラー: 2026-12-21T10:12:34
```

!!! question "考えてみよう　`B01-OPS-002-Q2`"

    `grep`（02章）を使って、ログをもう少し詳しく見てみます。

    ```bash title="一般形"
    コマンド | tail -n 行数   # 出力の最後の何行かだけを表示する
    ```

    ```bash
    grep " 500 " 12-ops/02-incident/logs/access.log | tail -n 1
    grep "T10:1[12]:" 12-ops/02-incident/logs/access.log
    ```

    1. エラーが最後に起きたのは何時ですか。障害は何分くらい続いたでしょうか。
    2. 最初のエラー（10:12:34）より前に、応答時間に変化はありましたか。それは監視にとって、どんな意味があるでしょうか。
    3. 平均応答時間の721msは、ふだんの速さを表していると言えるでしょうか。

## 障害の原因を調べよう　`B01-OPS-002-R1`

別のサービスで、「ヘルスチェックが失敗している」というアラートが出ました。

### STEP 1：サービスを起動して、ヘルスチェックを確かめる

```bash
python 12-ops/02-incident/service/app.py
```

別のターミナルで、ヘルスチェックにアクセスします。

```bash
curl -i http://127.0.0.1:8004/health
```

**確認：** ステータスコード`503`（Service Unavailable：サービスが使えない）と、`{"status": "ng", ...}`が返ってきます。

### STEP 2：ログを読む

サービスを起動したターミナルには、次のようなログが出ています。

```text
2026-12-21 11:00:39,238 INFO 起動します（設定：db_path=data/servcie.db）
2026-12-21 11:00:39,241 INFO http://127.0.0.1:8004 で待ち受けています
2026-12-21 11:00:40,215 ERROR ヘルスチェック失敗: データベースのファイルが見つかりません: data/servcie.db
2026-12-21 11:00:40,215 INFO 127.0.0.1 "GET /health HTTP/1.1" 503 -
```

!!! question "調べてみよう　`B01-OPS-002-R1`"

    1. ヘルスチェックが失敗した直接の原因は、何でしょうか。
    2. `12-ops/02-incident/service/`の中のファイル（`config.json`と`data/`）を調べて、根本の原因を見つけてください。
    3. 直して、サービスを起動し直し、ヘルスチェックが`200`と`{"status": "ok"}`になることを確かめましょう。
    4. このような障害を、本番に出す前に防ぐには、どんな工夫ができるでしょうか。

## Claudeと答え合わせしよう

```text
B01-OPS-002-R1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - ログは集計すると、障害の始まり・終わり・影響の大きさが分かる
    - 平均だけでなく、時間ごとの変化を見る。遅くなるのはエラーの前ぶれのことがある
    - ヘルスチェックで異常に気づき、ログで原因を探す

## 片付け

起動したサービスを`Ctrl`＋`C`で止めます。`config.json`を直した場合は、次のコマンドで元に戻せます（ほかの人と同じ状態から練習できるように）。

```bash
git restore 12-ops/02-incident/service/config.json
```

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `curl: (7) Failed to connect` | サービスを起動したか。ポート番号（8004）が合っているか |
| 直したのに503のまま | サービスを止めて、起動し直したか（設定は起動したときに読み込まれる） |

!!! next "次のレベル"

    中級では、ログを集めて検索する仕組みや、メトリクスのグラフからアラートを作る方法を学びます。
