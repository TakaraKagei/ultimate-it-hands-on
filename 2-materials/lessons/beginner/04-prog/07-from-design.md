---
id: B01-PROG-007
title: 設計からプログラムを書こう
level: 初級
area: プログラミング・CS
required: true
time_min: 50
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
sources:
  - title: "Python ドキュメント：組み込み関数 sorted"
    url: "https://docs.python.org/ja/3/library/functions.html#sorted"
  - title: "Python ドキュメント：ソート HOW TO"
    url: "https://docs.python.org/ja/3/howto/sorting.html"
---

# 設計からプログラムを書こう

## このページでできるようになること

- 「設計」（作る関数と、それぞれがすること）を読んで、何を書けばよいか分かる
- 小さく書いて、すぐ動かして確かめながら、プログラムを一から作れる
- 詰まったときに、ヒント・エラー文・Claudeを使って、自分の力で進められる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `04-prog/07-from-design/word_stats.py` | 自分で作る（`B01-PROG-007-H1`） |

## まずイメージをつかもう

ここまでのレッスンでは、骨組みを打ち込み、`...`の部分を書いてきました。5章からは、骨組みはありません。かわりに、**設計**が書いてあります。

設計は、家を建てるときの設計図のようなものです。「どんな部屋（関数）を作り、それぞれの部屋で何をするか」は決まっています。でも、どうやって建てるか（中身のコード）は、あなたが考えます。

```mermaid
flowchart LR
  A["設計を読む<br>関数と、すること"] --> B["1つの関数を<br>小さく書く"] --> C["すぐ動かして<br>確かめる"] --> D{"合っている？"}
  D -- "はい" --> E["次の関数へ"]
  D -- "いいえ" --> F["エラー文・ヒントを<br>読んで直す"] --> C
```

## 仕組みを知ろう

### 設計の読み方

5章からのレッスンには、次のような設計があります。

| 関数 | すること |
|---|---|
| `count_words(words)` | 単語のリストから、{単語: 出てきた回数} の辞書を作る。 |

この1行から、次の3つを読み取ります。

| 読み取ること | この例では |
|---|---|
| 関数の名前 | `count_words` |
| 受け取るもの（引数） | `words`：単語のリスト |
| 返すもの（`return`） | `{単語: 出てきた回数}`の辞書 |

関数の名前と引数は、設計のとおりに書きます。`check.py`は、その名前で関数を呼び出して確かめるからです。

### 書く順番

設計の番号の順に、上から書いていきます。

1. ファイルの最初の説明（docstring）と、`import`
2. 決まった値（定数）
3. 関数を**1つずつ**。1つ書いたら、すぐに動かして確かめる
4. 最後に、動かして確かめる部分（`if __name__ == "__main__":`）

### 小さく書いて、すぐ動かす

関数を1つ書いたら、`python -i`で確かめます。`-i`を付けると、ファイルを実行したあと、そのまま対話モードになり、関数を自分で呼び出せます。

```text
$ python -i 04-prog/07-from-design/word_stats.py
>>> split_words("The cat, the DOG!")
['the', 'cat', 'the', 'dog']
>>> count_words(["a", "b", "a"])
{'a': 2, 'b': 1}
>>> exit()
```

いくつか例を考えて呼び出し、思ったとおりの結果になるか確かめます。空のリスト`[]`や空の文字列`""`のような**境目**も、必ず試します（PROG-006）。

### 詰まったとき

| 順番 | すること |
|---|---|
| 1 | エラー文を、いちばん下の行から読む（PROG-004） |
| 2 | 途中の値を`print`で表示して、どこで思ったとおりでなくなるかを探す |
| 3 | 設計の下の「書き方のヒント」を読む |
| 4 | `python check.py 問題ID`の❌のメッセージを読む |
| 5 | Claudeに**ヒントだけ**を頼む（下の例） |

```text
B01-PROG-007-H1 の count_words で詰まっています。
答えのコードは書かずに、考え方のヒントだけをください。
私のコード：
（ここに貼る）
```

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| ☆設計（design） | 作るものの形（関数の名前・受け取るもの・返すもの・すること）を、書く前に決めたもの |
| ☆docstring | 関数やファイルの最初に書く、何をするかの説明の文字列（`"""…"""`） |

!!! question "考えてみよう　`B01-PROG-007-Q1`"

    下の`word_stats.py`を書くとき、`split_words`・`count_words`・`top_words`の3つを全部書いてから、まとめて動かしたとします。エラーが出たとき、1つずつ書いて確かめる場合と比べて、何が困るでしょうか。

## 設計からプログラムを書こう　`B01-PROG-007-H1`

英語の文章で、よく出てくる単語を数えるプログラムを、設計だけを見て一から書きます。

3つの関数は、前の関数の結果を受け取って、次の形に変えていきます。

```mermaid
flowchart TD
  T["TEXT<br>The cat sat on the mat. …"] -->|"split_words"| W["単語のリスト<br>the, cat, sat, on, the, …"]
  W -->|"count_words"| C["{the: 6, cat: 3, on: 3, …}"]
  C -->|"top_words(…, 3)"| R["(the, 6) (cat, 3) (on, 3)"]
```

**作るファイル：** `04-prog/07-from-design/word_stats.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 04-prog/07-from-design
touch 04-prog/07-from-design/word_stats.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます。

<!-- design:04-prog/07-from-design/word_stats.py -->
**`04-prog/07-from-design/word_stats.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="04-prog/07-from-design/word_stats.py（ファイル全体の形）"
"""英語の文章で、よく出てくる単語を数えるプログラム。"""

TEXT = """
The cat sat on the mat. The dog sat on the log.
A cat and a dog met on the road, and the cat ran!
"""


def split_words(text):
    """文章を、小文字の単語のリストにする。「.」「,」「!」「?」は取り除く。"""
    ...  # 自分で書く


def count_words(words):
    """単語のリストから、{単語: 出てきた回数} の辞書を作る。"""
    ...  # 自分で書く


def top_words(counts, n):
    """回数の多い順に n 個の (単語, 回数) を返す。回数が同じなら、単語のアルファベット順。"""
    ...  # 自分で書く


if __name__ == "__main__":
    words = split_words(TEXT)
    print("単語の数：", len(words))
    for word, count in top_words(count_words(words), 3):
        print(f"{word:<5} {count}回")
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""英語の文章で、よく出てくる単語を数えるプログラム。"""`
2. 決まった値を、形のとおりに書きます。

3. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `split_words(text)` | 文章を、小文字の単語のリストにする。「`.`」「,」「!」「?」は取り除く。 |
    | `count_words(words)` | 単語のリストから、{単語: 出てきた回数} の辞書を作る。 |
    | `top_words(counts, n)` | 回数の多い順に `n` 個の (単語, 回数) を返す。回数が同じなら、単語のアルファベット順。 |

4. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `split_words`：`text.lower()` で小文字にし、記号を空白に置き換えてから、`split()` で分ける
- `count_words`：空の辞書から始め、単語ごとに回数を1ずつ増やす（PROG-003 と同じ考え方）
- `top_words`：`sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))` と書く。すると、「回数の多い順、同じならアルファベット順」になる。`counts.items()`は`(単語, 回数)`の組を順に取り出す。`lambda pair: …`は、その場で作る名前のない小さな関数で、組を受け取って`(-回数, 単語)`を返す。`sorted`はこの値の小さい順に並べるので、回数にマイナスを付けると多い順になる
<!-- /design -->

書けたら、動作確認をします。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-PROG-007-H1
python 04-prog/07-from-design/word_stats.py
```

```text
単語の数： 25
the   6回
cat   3回
on    3回
```

**確認：** `check.py`で3/3になり、上と同じ結果が表示されれば成功です。`cat`と`on`は同じ3回なので、アルファベット順に並んでいます。

## Claudeと答え合わせしよう

```text
B01-PROG-007-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - 設計から、関数の名前・受け取るもの・返すものを読み取る
    - 関数を1つ書いたら、すぐに動かして確かめる。境目の値も試す
    - 詰まったら、エラー文 → `print` → ヒント → Claudeの順に頼る。Claudeには答えではなくヒントを頼む

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `check.py`で`AttributeError: module 'word_stats' has no attribute …` | 関数の名前が、設計と1文字も違わないか |
| `TypeError: … takes 1 positional argument but 2 were given` | 引数の数が、設計と同じか |
| 何も表示されない | 最後の`if __name__ == "__main__":`の部分を書いたか |

!!! next "次のレベル"

    中級では、設計そのものを自分で考えます。「どんな関数に分けると、テストしやすく、直しやすいか」を学びます。
