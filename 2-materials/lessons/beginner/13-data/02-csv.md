---
id: B01-DATA-002
title: CSVを整えて集計しよう
level: 初級
area: データエンジニアリング
required: true
time_min: 90
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
sources:
  - title: "Python ドキュメント：csv"
    url: "https://docs.python.org/ja/3/library/csv.html"
---

# CSVを整えて集計しよう

## このページでできるようになること

- PythonでCSVを読み書きできる
- 不正なデータ（空の値、文字、マイナス、重複、余分な空白）を見つけて除ける
- 整えたデータを集計して、CSVに書き出せる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `13-data/02-csv/clean.py` | 自分で作る（`B01-DATA-002-H1`） |
| `13-data/02-csv/load_db.py` | 自分で作る（`B01-DATA-002-H2`） |
| `13-data/02-csv/data/` | 演習で使うデータ |

!!! mydiagram "今回の構成図"

    13章の最初に描いた自分の構成図（`13-data/01-pipeline/architecture.drawio`）を開いて、横に置こう。

    - 今回作るのは、図のTransformとLoad（sales.csvを整えて、集計して書き出す）です
    - 図に、このレッスンのファイル（sales.csv → summary.csv）を書きこもう

## まずイメージをつかもう

2つのお店から集めた売上のCSVがあります。人が手で入力したので、ところどころおかしなデータが混ざっています。

```text
date,store,product,category,quantity,price
2026-12-01,東京店,りんご,果物,3,150
2026-12-01,大阪店,お茶,飲み物,,120
2026-12-02,東京店,みかん, 果物 ,10,80
2026-12-02,大阪店,牛乳,飲み物,abc,200
…
```

このまま集計すると、エラーになったり、間違った結果になったりします。**整えてから（Transform）、集計します。**

```mermaid
flowchart LR
  R["sales.csv<br>12行"] -- "read_rows<br>Extract" --> C["clean_rows<br>Transform<br>不正なデータを除く"]
  C -- "8行" --> S["summarize<br>カテゴリーごとに合計"]
  S -- "write_summary<br>Load" --> O["summary.csv"]
```

## 仕組みを知ろう

### PythonでCSVを読む

```python title="一般形"
with open(パス, encoding="utf-8", newline="") as f:
    行のリスト = list(csv.DictReader(f))   # 1行目を列の名前にして、各行を辞書にする
```

```python
import csv

with open("sales.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

rows[0]   # {'date': '2026-12-01', 'store': '東京店', ..., 'quantity': '3', 'price': '150'}
```

`csv.DictReader`は、1行目を列の名前にして、各行を辞書（PROG-003）にします。値は、数字でもすべて**文字列**として読まれます。

### データ品質のチェック

| 問題 | 例 | どうするか |
|---|---|---|
| 値が空 | `quantity`が`""` | 除く（または、決めたルールで補う） |
| 型が違う | `quantity`が`"abc"` | 除く |
| ありえない値 | `quantity`が`-4` | 除く |
| 重複 | 同じ行が2回 | 1つにする |
| 表記ゆれ | `" 果物 "`（前後に空白） | 空白を取る（`strip()`） |

除いた行は、なぜ除いたのかを記録しておくと、あとで元のデータの問題を直せます。

## コードを読もう

`13-data/02-csv/data/sales.csv`を、VS Codeで開いて全体を見ます。

!!! question "読んで説明しよう　`B01-DATA-002-Q1`"

    `sales.csv`の12行の中から、そのまま集計に使うと問題がある行をすべて見つけ、それぞれ何が問題か説明してください。

## 自分で書いてみよう　`B01-DATA-002-H1`

`clean_rows`は、売上のCSVの行を1つずつ調べて、使えない行を除きます。

```mermaid
flowchart TD
  R["1行"] --> A{"quantity は<br>整数にできる？"}
  A -->|"いいえ<br>例：空、abc"| X1["除く"]
  A -->|"はい"| B{"1以上？"}
  B -->|"いいえ<br>例：-4"| X2["除く"]
  B -->|"はい"| C{"同じ内容の行が<br>前にあった？"}
  C -->|"はい<br>例：2回目のお茶"| X3["除く"]
  C -->|"いいえ"| K["残す<br>category の空白を取り<br>quantity と price を int に"]
```

### 設計で使う書き方を小さく試そう

**これから何をするか：** このあと`clean.py`で、売上のCSV（`sales.csv`）を読み、不正なデータを除いてから、カテゴリーごとに売上を集計して、結果を`summary.csv`に書き出します。

- `read_rows`（完成済み）：CSVを読み、1行ずつ辞書にしたリストを返す
- `clean_rows(rows)`：自分で書く。数量が数でない行・1未満の行・まったく同じ行の2回目以降を除き、数量と単価を整数にする
- `summarize`・`write_summary`（完成済み）：カテゴリーごとに合計し、CSVに書き出す

`clean_rows`は、`try`・`continue`・集合（04章03）を使えば書けます。新しいのは、完成済みの`read_rows`と`write_summary`が使っている、CSVを読む・書く書き方です。`clean_rows`の受け取る行がどんな形なのかも、ここで確かめます。対話モードで試しておきます。

| 順 | 試すこと | 設計のどこで使うか |
|---|---|---|
| 1 | CSVを読んで、1行ずつ辞書にする | 完成済みの`read_rows`。`clean_rows`は、この辞書のリストを受け取る |
| 2 | 同じ行が2回目に出てきたら、飛ばす | `clean_rows`で、重なった行を除く |
| 3 | CSVに書き出す | 完成済みの`write_summary`で、集計結果を書き出す |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

#### 1. CSVを読んで、1行ずつ辞書にする

**目的：** `clean_rows`は、`read_rows`が返す「1行が1つの辞書」のリストを受け取ります。上の「PythonでCSVを読む」を本物のデータで試して、受け取る行がどんな形か、特に数字がどう読まれるかを確かめます。

```python title="一般形"
with open(パス, encoding="utf-8", newline="") as f:   # newline="" は、CSVを開くときはいつも付ける
    行のリスト = list(csv.DictReader(f))              # 1行目を列の名前にして、1行ずつ辞書にする
```

```pycon
>>> import csv
>>> with open("13-data/02-csv/data/sales.csv", encoding="utf-8", newline="") as f:
...     rows = list(csv.DictReader(f))
...
>>> len(rows)
12
>>> rows[0]
{'date': '2026-12-01', 'store': '東京店', 'product': 'りんご', 'category': '果物', 'quantity': '3', 'price': '150'}
>>> rows[0]["quantity"]
'3'
```

| 行 | すること |
|---|---|
| `open(…, newline="")` | CSVを開く。`newline=""`は、CSVの改行を`csv`モジュールに任せるための指定 |
| `list(csv.DictReader(f))` | 1行目の`date,store,…`を列の名前にして、2行目から1行ずつ辞書にし、リストにする |
| `len(rows)` | 12行あった（不正なデータも入っている） |
| `rows[0]["quantity"]` | 数量が`'3'`という**文字列**で読まれている。`clean_rows`で`int`にする必要がある |

#### 2. 同じ行が2回目に出てきたら、飛ばす

**目的：** `sales.csv`には、まったく同じ内容の行が2回入っています。`clean_rows`は、すでに見た行の中身を集合`seen`に覚えておき、2回目に出てきたら飛ばします。辞書は集合に入れられないので、行の中身をタプルにして覚えます。

```pycon
>>> seen = set()
>>> for key in [("東京店", "りんご"), ("大阪店", "みかん"), ("東京店", "りんご")]:
...     if key in seen:
...         print("飛ばす：", key)
...         continue
...     seen.add(key)
...     print("残す：", key)
...
残す： ('東京店', 'りんご')
残す： ('大阪店', 'みかん')
飛ばす： ('東京店', 'りんご')
```

| 行 | すること |
|---|---|
| `seen = set()` | すでに見た行を覚える、空の集合 |
| `if key in seen:` | 前に見た中身なら、飛ばす（`continue`で次の行へ） |
| `seen.add(key)` | 初めて見た中身なら、覚えておく |

3つ目の`("東京店", "りんご")`だけが飛ばされました。`clean_rows`では、`key`を`(row["date"], row["store"], …)`の6つの組にします。

#### 3. CSVに書き出す

**目的：** 完成済みの`write_summary`は、集計結果を`summary.csv`に書き出します。そこで使っている書き方を試します。

```python title="一般形"
with open(パス, "w", encoding="utf-8", newline="") as f:   # "w" は、書き込み用に開く（あれば中身を消して書く）
    ライター = csv.writer(f)                               # CSVのライターを作る
    ライター.writerow(リスト)                               # 1行を書く
```

```pycon
>>> with open("try.csv", "w", encoding="utf-8", newline="") as f:
...     writer = csv.writer(f)
...     writer.writerow(["category", "sales"])
...     writer.writerow(["果物", 450])
...
16
8
>>> with open("try.csv", encoding="utf-8") as f:
...     print(f.read())
...
category,sales
果物,450
```

| 行 | すること |
|---|---|
| `open("try.csv", "w", …)` | 練習用のファイルを、書き込み用に開く |
| `writer.writerow(["category", "sales"])` | 見出しの行を書く。返ってくる`16`は、書いた文字数 |
| `writer.writerow(["果物", 450])` | データの行を書く。数も、`,`で区切って書いてくれる |
| `print(f.read())` | 開き直して読むと、CSVの形になっている |

試し終わったら、`exit()`で対話モードを終わり、`rm try.csv`で練習用のファイルを消しておきます。

### 書いてみよう

**作るファイル：** `13-data/02-csv/clean.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 13-data/02-csv
touch 13-data/02-csv/clean.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:13-data/02-csv/clean.py -->
**`13-data/02-csv/clean.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="13-data/02-csv/clean.py（ファイル全体の形）"
"""売上のCSVを整えて（不正なデータを除き）、カテゴリーごとに集計するプログラム。"""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE / "data" / "sales.csv"
OUTPUT = HERE / "summary.csv"


def read_rows(path=INPUT):
    """CSVを読み、1行ずつ辞書にしたリストを返す。"""
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def clean_rows(rows):
    """不正なデータを除き、整えた行のリストを返す。"""
    ...  # 自分で書く


def summarize(rows):
    """カテゴリーごとの売上金額（quantity × price）の合計を辞書で返す。"""
    totals = {}
    for row in rows:
        amount = row["quantity"] * row["price"]
        totals[row["category"]] = totals.get(row["category"], 0) + amount
    return totals


def write_summary(totals, path=OUTPUT):
    """集計結果を CSV に書き出す。"""
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["category", "sales"])
        for category, sales in sorted(totals.items()):
            writer.writerow([category, sales])


if __name__ == "__main__":
    rows = read_rows()
    cleaned = clean_rows(rows)
    print(f"読み込んだ行: {len(rows)} 行 → 整えた後: {len(cleaned)} 行")
    totals = summarize(cleaned)
    write_summary(totals)
    for category, sales in sorted(totals.items()):
        print(f"{category}: {sales} 円")
    print(f"{OUTPUT.name} に書き出しました")
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""売上のCSVを整えて（不正なデータを除き）、カテゴリーごとに集計するプログラム。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. 下準備の関数`read_rows`は、形のとおりに打ち込みます。

5. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `clean_rows(rows)` | 不正なデータを除き、整えた行のリストを返す。<br>・`category` の前後の空白を取り除く<br>・`quantity` が整数でない行・1未満の行は除く<br>・まったく同じ内容の行が2回以上あれば、2回目以降は除く<br>・`quantity` と `price` は整数（`int`）にする |

6. 下準備の関数`summarize`・`write_summary`は、形のとおりに打ち込みます。

7. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `clean_rows`：空のリスト `cleaned` と、すでに見た行を覚える空の集合 `seen`（`set()`）を用意し、行を1つずつ見る。`category` は `row["category"].strip()` で前後の空白を取る
- `clean_rows`：`quantity` が整数に変換できない行は、飛ばす（`try` で `int(row["quantity"])` を試し、`ValueError` なら `continue`）
- `clean_rows`：`quantity` が1未満の行は、飛ばす
- `clean_rows`：その行の中身の組 `key` を作る。中身は `(row["date"], row["store"], row["product"], category, quantity, row["price"])`。`key` がすでに `seen` にあれば飛ばし、なければ `seen` に追加する
- `clean_rows`：残った行は、整えた `category` と `quantity`、`int` にした `price` で辞書を作る。その辞書を `cleaned` に追加する
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-DATA-002-H1
```

## 結果を確認しよう

```text
✅ 1 不正な個数の行を除く
✅ 2 重複を除く
✅ 3 カテゴリーの空白を取る
✅ 4 集計と書き出し

合格：4/4。Claudeと答え合わせをしてみよう。
```

合格したら、実際に実行して、集計結果を書き出します。

```bash
python 13-data/02-csv/clean.py
cat 13-data/02-csv/summary.csv
```

```text
読み込んだ行: 12 行 → 整えた後: 8 行
果物: 2200 円
飲み物: 800 円
summary.csv に書き出しました
category,sales
果物,2200
飲み物,800
```

!!! question "考えてみよう　`B01-DATA-002-Q2`"

    もし、`category`の空白を取らずに集計していたら、結果はどうなっていたでしょうか。

    また、今回は不正な行を「除く」ことにしましたが、除くと困る場面はあるでしょうか。（ヒント：売上の合計を会社に報告するとき）

## データベースに読み込もう　`B01-DATA-002-H2`

ETLの最後の**Load**を、CSVではなくデータベースに書き込む形でやってみます。H1で作った`clean.py`の関数で整えた行を、SQLiteのテーブルに入れ、07章のSQLで集計します。

`load_db.py`は、同じフォルダの`clean.py`から関数を読み込んで（`import`して）使います。先にH1を終わらせておきましょう。

H1とH2をつなげると、ETLの3つの段階が、次のようにそろいます。

```mermaid
flowchart TD
  E["Extract<br>sales.csv を読む"] --> T["Transform<br>clean_rows で整える"]
  T --> L["Load<br>load で sales テーブルへ"]
  L --> Q["sales_by_store<br>SQL で店ごとに集計"]
```

`load_db.py`では、H1で作った`clean.py`の関数を、`from clean import clean_rows, read_rows`で読み込んで使います。同じフォルダにある自分のファイルは、`.py`を除いた名前で読み込めます（09章04・10章02と同じです）。データベースに入れる書き方（`executemany`と`?`）は、07章03で試しました。

**作るファイル：** `13-data/02-csv/load_db.py`（作業フォルダ`1-workspace`の中）

空のファイルを作ります。フォルダ`13-data/02-csv`は、このページの上のほうで作りました。まだない人（前の演習を飛ばした人など）は、先に`mkdir -p 13-data/02-csv`でフォルダを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
touch 13-data/02-csv/load_db.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:13-data/02-csv/load_db.py -->
**`13-data/02-csv/load_db.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="13-data/02-csv/load_db.py（ファイル全体の形）"
"""整えた売上データを、データベース（SQLite）に読み込み（Load）、SQL で集計するプログラム。"""
import sqlite3

from clean import clean_rows, read_rows   # H1 で作った関数を使う（同じフォルダにある clean.py）

DB_PATH = "13-data/02-csv/sales.db"


def load(rows, conn):
    """整えた行を sales テーブルに入れ、入れた行数を返す。"""
    ...  # 自分で書く


def sales_by_store(conn):
    """店ごとの売上（数量×単価の合計）を、多い順に [(店, 売上), ...] で返す。"""
    ...  # 自分で書く


if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)
    print(f"{load(clean_rows(read_rows()), conn)}行を {DB_PATH} に入れました")
    for store, total in sales_by_store(conn):
        print(f"  {store}：{total:,}円")
    conn.close()
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""整えた売上データを、データベース（SQLite）に読み込み（Load）、SQL で集計するプログラム。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `load(rows, conn)` | 整えた行を `sales` テーブルに入れ、入れた行数を返す。 |
    | `sales_by_store(conn)` | 店ごとの売上（数量×単価の合計）を、多い順に `[(店, 売上), ...]` で返す。 |

5. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `load`：まず `DROP TABLE IF EXISTS sales` で古い表を消す。次に、表を作り直す。列は `date TEXT, store TEXT, product TEXT, category TEXT, quantity INTEGER, price INTEGER` の6つ
- `load`：`values` は、行ごとに組を作ったリスト。組は `(r["date"], r["store"], r["product"], r["category"], r["quantity"], r["price"])`
- `load`：`executemany` と ? のプレースホルダー6つで、`values` をまとめて INSERT する。最後に `conn.commit()` し、入れた行の数を返す
- `sales_by_store`：`GROUP BY store`、`SUM(quantity * price)`、ORDER BY を使う SQL を書く
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-DATA-002-H2
python 13-data/02-csv/load_db.py
```

```text
8行を 13-data/02-csv/sales.db に入れました
  東京店：2,110円
  大阪店：890円
```

元のCSVは12行ですが、H1の整え方で不正な行と重なった行を除いたので、8行になっています。何度実行しても、テーブルを作り直す（`DROP TABLE IF EXISTS`）ので、データが2倍になりません。

**確認：** `check.py`で2/2になれば成功です。

!!! question "考えてみよう　`B01-DATA-002-Q3`"

    `load`の最初で`DROP TABLE IF EXISTS sales`をしないと、2回実行したときに何が起きるでしょうか。毎日新しいデータが届く場合は、テーブルを毎回作り直す以外に、どんなやり方が考えられるでしょうか。

## Claudeと答え合わせしよう

```text
B01-DATA-002-Q2
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - CSVを読むと、値はすべて文字列。数として使うなら型を変える
    - 集計の前に、空・型違い・ありえない値・重複・表記ゆれを整える
    - 除いたデータは、理由を記録して、元のデータの問題を直すことにつなげる

## 片付け

H1の`summary.csv`と、H2の`sales.db`は、Gitで記録しない設定になっています。消してもかまいません。

```bash
cd ~/ultimate-it-hands-on/1-workspace
rm 13-data/02-csv/summary.csv 13-data/02-csv/sales.db
```

!!! next "次のレベル"

    中級では、pandasなどのライブラリで、大きなデータをすばやく整える方法を学びます。
