---
id: B01-PROG-003
title: リストと辞書
level: 初級
area: プログラミング・CS
required: true
time_min: 40
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
sources:
  - title: "Python チュートリアル：データ構造"
    url: "https://docs.python.org/ja/3/tutorial/datastructures.html"
---

# リストと辞書

## このページでできるようになること

- リストで、複数の値を順番に並べて扱える
- 辞書で、名前（キー）と値を組にして扱える
- 「型」によって、できることが違うことを説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `04-prog/03-list-dict/sample.py` | 自分で作る（動かしてみよう） |
| `04-prog/03-list-dict/sample.py` | 自分で作る（`B01-PROG-003-H1`） |
| `04-prog/03-list-dict/task.py` | 自分で作る（`B01-PROG-003-H1`） |

## まずイメージをつかもう

| データの形 | たとえ | 例 |
|---|---|---|
| **リスト** | 番号付きのロッカー（0番、1番、2番…） | 買い物かごの中身 |
| **辞書** | 見出し語から意味を引く国語辞典 | 品物の名前から値段を引く値段表 |

```mermaid
flowchart LR
  subgraph L["リスト cart"]
    L0["0: りんご"] --- L1["1: みかん"] --- L2["2: みかん"]
  end
  subgraph D["辞書 prices"]
    D1["りんご → 150"]
    D2["バナナ → 100"]
    D3["みかん → 80"]
  end
```

## 仕組みを知ろう

### リスト

```python
cart = ["りんご", "みかん", "みかん"]
cart[0]          # 最初の値 → "りんご"（番号は0から数える）
len(cart)        # 中身の数 → 3
cart.append("バナナ")   # 最後に追加
```

### 辞書

```python
prices = {"りんご": 150, "バナナ": 100}
prices["りんご"]         # キー「りんご」の値 → 150
prices["みかん"] = 80     # 新しい組を追加
"バナナ" in prices        # キーがあるか → True
```

### 型

値には**型**（種類）があります。型によって、できることが違います。

| 型 | 例 | できること |
|---|---|---|
| 整数（int） | `150` | 計算 |
| 文字列（str） | `"りんご"` | つなげる、文字を数える |
| リスト（list） | `["りんご", "みかん"]` | 番号で取り出す、追加する |
| 辞書（dict） | `{"りんご": 150}` | キーで値を引く |

`type(値)`で、型を調べられます。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>型（Type） | 値の種類。整数・文字列・リストなど |
| <span class="term-star">★</span>リスト（List） | 複数の値を順番に並べたもの |
| <span class="term-star">★</span>辞書（Dictionary） | キーと値を組にしたもの |
| ☆データ構造 | データを扱いやすく並べる形。リストや辞書もその1つ |

## コードを読もう

```python
# 04-prog/03-list-dict/sample.py
# 果物の値段表（辞書）と、買い物かご（リスト）
prices = {"りんご": 150, "バナナ": 100, "みかん": 80}
cart = ["りんご", "みかん", "みかん"]

print("りんごの値段:", prices["りんご"], "円")
print("かごの中身:", len(cart), "個")
print("最初に入れたもの:", cart[0])
```

!!! question "読んで説明しよう　`B01-PROG-003-Q1`"

    - 3行の表示を予想してください。
    - `cart[0]`が「みかん」ではなく「りんご」になるのはなぜでしょうか。
    - 値段表に、リストではなく辞書を使っているのはなぜだと思いますか。

## 動かしてみよう

まず、「コードを読もう」のコードを、自分でファイルに打ち込みます。

**作るファイル：** `04-prog/03-list-dict/sample.py`（作業フォルダ`1-workspace`の中）

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 04-prog/03-list-dict
touch 04-prog/03-list-dict/sample.py
```

VS Codeで`sample.py`を開き、上のコードを打ち込んで保存します。

打ち込んだら、実行します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 04-prog/03-list-dict/sample.py
```

**確認：**

```text
りんごの値段: 150 円
かごの中身: 3 個
最初に入れたもの: りんご
```

続けて、`python`で対話モードに入り、次を試してみましょう。

```python
prices = {"りんご": 150}
prices["ぶどう"]
```

!!! question "考えてみよう　`B01-PROG-003-Q2`"

    `prices["ぶどう"]`で、どんなエラーが出ましたか。エラーの最後の行から、何が起きたかを説明してください。

    キーがあるかどうかを、エラーにならずに確かめるには、どう書けばよいでしょうか。

## 自分で書いてみよう　`B01-PROG-003-H1`

**作るファイル：** `04-prog/03-list-dict/task.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 04-prog/03-list-dict
touch 04-prog/03-list-dict/task.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="04-prog/03-list-dict/task.py"
# 買い物かごの合計金額と、品物ごとの個数を表示するプログラム
prices = {"りんご": 150, "バナナ": 100, "みかん": 80}
cart = ["りんご", "みかん", "バナナ", "みかん"]

# TODO 1: かごの中の品物の値段を合計して、total に入れよう
# ヒント：for でかごの品物を1つずつ取り出し、prices[品物] で値段を調べる
total = 0
...

print("合計:", total, "円")

# TODO 2: 品物ごとの個数を数えて、辞書 counts に入れよう
#         例：{"りんご": 1, "みかん": 2, "バナナ": 1}
# ヒント：まだ counts に入っていない品物は 0 から数える
counts = {}
...

for item in counts:
    print(item, "×", counts[item])
```

骨組みの`...`の部分を、自分で書きます。

- TODO 1：かごの品物の合計金額を計算する
- TODO 2：品物ごとの個数を辞書に数える

```bash
python check.py B01-PROG-003-H1
```

## 結果を確認しよう

```text
✅ 1 エラーなく動く
✅ 2 合計が正しい
✅ 3 個数が正しい
✅ 4 かごの中身を変えても正しく動く

合格：4/4。Claudeと答え合わせをしてみよう。
```

## Claudeと答え合わせしよう

```text
B01-PROG-003-Q2
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - リストは番号（0から）で、辞書はキーで値を取り出す
    - 順番に並べたいならリスト、名前で引きたいなら辞書
    - 値には型があり、型によってできることが違う

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `IndexError: list index out of range` | 番号が大きすぎないか。3個のリストの最後は`[2]` |
| `KeyError` | そのキーが辞書にあるか。`in`で確かめる |

!!! next "次のレベル"

    中級では、タプルや集合（set）など、ほかのデータ構造と使い分けを学びます。
