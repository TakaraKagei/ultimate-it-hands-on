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

`exercises/beginner/data/002/data/sales.csv`を、VS Codeで開いて全体を見ます。

!!! question "読んで説明しよう　`B01-DATA-002-Q1`"

    `sales.csv`の12行の中から、そのまま集計に使うと問題がある行をすべて見つけ、それぞれ何が問題か説明してください。

## 自分で書いてみよう　`B01-DATA-002-H1`

`exercises/beginner/data/002/starter/clean.py`の`clean_rows`の`____`を書き換えます。

- TODO 1：`quantity`が整数に変換できない行を飛ばす
- TODO 2：`quantity`が1未満の行を飛ばす
- TODO 3：まったく同じ内容の行の、2回目以降を飛ばす

```bash
cd ~/ultimate-it-hands-on
source .venv/bin/activate
python exercises/beginner/data/002/check.py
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
python exercises/beginner/data/002/starter/clean.py
cat exercises/beginner/data/002/starter/summary.csv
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
