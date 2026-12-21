---
id: B01-DATA-002
title: CSVを整えて集計しよう
level: 初級
area: データエンジニアリング
required: true
time_min: 40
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
| `13-data/02-csv/data/` | 演習で使うデータ |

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

**作るファイル：** `13-data/02-csv/clean.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 13-data/02-csv
touch 13-data/02-csv/clean.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="13-data/02-csv/clean.py"
"""売上のCSVを整えて（不正なデータを除き）、カテゴリーごとに集計するプログラム。

ETL の流れ：
    Extract（取り出す）  : read_rows で CSV を読む
    Transform（変える）  : clean_rows で不正なデータを除き、形を整える
    Load（書き出す）     : write_summary で集計結果を CSV に書く
"""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE.parent / "data" / "sales.csv"
OUTPUT = HERE / "summary.csv"


def read_rows(path=INPUT):
    """CSVを読み、1行ずつ辞書にしたリストを返す。"""
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def clean_rows(rows):
    """不正なデータを除き、整えた行のリストを返す。

    - category の前後の空白を取り除く
    - quantity が整数でない行・1未満の行は除く
    - まったく同じ内容の行が2回以上あれば、2回目以降は除く
    - quantity と price は整数（int）にする
    """
    cleaned = []
    seen = set()  # すでに見た行を覚えておく
    for row in rows:
        category = row["category"].strip()

        # TODO 1: quantity が整数に変換できない行は、飛ばそう（continue）
        # ヒント：
        #   try:
        #       quantity = int(row["quantity"])
        #   except ValueError:
        #       continue
        ...

        # TODO 2: quantity が1未満の行は、飛ばそう
        ...

        key = (row["date"], row["store"], row["product"], category, quantity, row["price"])
        # TODO 3: key がすでに seen にあれば飛ばし、なければ seen に追加しよう
        ...

        cleaned.append({
            "date": row["date"],
            "store": row["store"],
            "product": row["product"],
            "category": category,
            "quantity": quantity,
            "price": int(row["price"]),
        })
    return cleaned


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

`13-data/02-csv/clean.py`の`clean_rows`の`...`を自分で書きます。

- TODO 1：`quantity`が整数に変換できない行を飛ばす
- TODO 2：`quantity`が1未満の行を飛ばす
- TODO 3：まったく同じ内容の行の、2回目以降を飛ばす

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

`summary.csv`はGitで記録しない設定になっています。消してもかまいません。

!!! next "次のレベル"

    中級では、pandasなどのライブラリで、大きなデータをすばやく整える方法を学びます。
