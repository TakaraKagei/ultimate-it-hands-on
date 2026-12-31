---
id: B01-AIML-003
title: LLMの仕組みを体験しよう
level: 初級
area: AI・機械学習
required: true
time_min: 50
cost: 無料（Claudeの有料プランを使用）
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
sources:
  - title: "Claude Docs：用語集"
    url: "https://platform.claude.com/docs/ja/about-claude/glossary"
  - title: "Claude Docs：ハルシネーションを減らす"
    url: "https://platform.claude.com/docs/ja/test-and-evaluate/strengthen-guardrails/reduce-hallucinations"
  - title: "Python ドキュメント：組み込み関数 round"
    url: "https://docs.python.org/ja/3/builtins/functions.html"
---

# LLMの仕組みを体験しよう

## このページでできるようになること

- 「次に来やすいトークンを選んで文章を作る」仕組みを、自分の書いたコードを使って説明できる
- トークン・コンテキストの意味を説明できる
- ハルシネーションが起きる理由を説明し、LLMの答えを検証できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `14-aiml/03-llm/next_char.py` | 自分で作る（`B01-AIML-003-H1`） |
| `14-aiml/03-llm/data/` | 演習で使うデータ |

!!! mydiagram "今回の構成図"

    14章の最初に描いた自分の構成図（`14-aiml/01-ml/architecture.drawio`）を開いて、横に置こう。

    - 今回学ぶのは、図のLLMの中身（次に来やすい文字を当て続ける仕組み）です
    - 図のLLMに「次に来やすい文字を当てる」と書きこもう

## まずイメージをつかもう

スマホの文字入力で「おはよう」と打つと、次に「ございます」が候補に出ます。たくさんの文章から、「この次には、この言葉が来やすい」と学んでいるからです。

**LLM**（大規模言語モデル）は、この仕組みをとても大きくしたものです。ぼう大な文章から学習し、「これまでの文章の続きとして、次に来やすい**トークン**」を1つずつ選んで、文章を作ります。文章や画像などを新しく作るAIを、まとめて**生成AI**と呼びます。

```mermaid
flowchart LR
  P["機械学習は"] --> L["モデル<br>次に来やすいのは？"]
  L --> N["デ"]
  N --> L2["機械学習はデ<br>次は？"]
  L2 --> N2["ー"]
  N2 --> E["…くり返す"]
```

このページでは、短い文章から「次に来やすい文字」を学ぶ、とても小さな言語モデルを自分で作ります。

## 仕組みを知ろう

| 用語 | 意味 | この演習では |
|---|---|---|
| **トークン** | LLMが文章を扱う単位。単語や単語の一部など。料金や上限はトークンの数で数えることが多い | 1文字＝1トークン |
| **プロンプト** | LLMへの指示や質問 | 書き始めの1文字 |
| **コンテキスト** | LLMが次を予測するときに考えに入れる情報（会話の履歴、渡した資料など）。上限がある | 直前の1文字だけ |

本物のLLMは、何万トークンもの長いコンテキストを見て次を予測します。この演習のモデルは直前の1文字しか見ないので、その違いにも注目しましょう。

### 次の文字を数える

`14-aiml/03-llm/data/corpus.txt`は、ITについての短い文章12行です。

```text
データベースはデータを整理して保存する仕組みです。
…
```

「デ」の次に来た文字を数えると、「ー」が8回、「ル」が1回です（「データ」「モデル」）。だから、「デ」の次に来やすいのは「ー」です。これをくり返すと、文章ができます。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>生成AI | 文章や画像などを新しく作るAI |
| <span class="term-star">★</span>LLM | ぼう大な文章から学習した、文章を作るモデル |
| <span class="term-star">★</span>トークン（Token） | LLMが文章を扱う単位 |
| <span class="term-star">★</span>プロンプト（Prompt） | LLMへの指示や質問 |
| <span class="term-star">★</span>コンテキスト（Context） | LLMが次を予測するときに考えに入れる情報 |
| <span class="term-star">★</span>ハルシネーション | 事実と違うことを、それらしく答えること |
| ☆ファインチューニング | 学習済みのモデルを、追加のデータでさらに学習させること |

## 自分で書いてみよう　`B01-AIML-003-H1`

`count_next("あいあう")`は、となり合う2文字を1組ずつ数えます。

```mermaid
flowchart LR
  T["あいあう"] --> P1["あ → い"]
  T --> P2["い → あ"]
  T --> P3["あ → う"]
  P1 --> C["counts<br>あ の次：い 1回、う 1回<br>い の次：あ 1回"]
  P2 --> C
  P3 --> C
```

`generate`は、「いちばん来やすい次の文字」を足すことを、くり返します。

```mermaid
flowchart TD
  S["text ＝ start の1文字"] --> M["most_likely_next<br>最後の1文字の次に<br>いちばん多く来た文字"]
  M --> Q{"None？"}
  Q -->|"はい"| E["そこで止めて返す"]
  Q -->|"いいえ"| A["text の後ろに足す"]
  A --> R{"length 回<br>くり返した？"}
  R -->|"いいえ"| M
  R -->|"はい"| E
```

### 設計で使う書き方を小さく試そう

**これから何をするか：** このあと`next_char.py`で、LLMの「次に来る言葉を予測する」仕組みを、ごく小さくまねます。文章の中で「ある文字の次に、どの文字が何回来たか」を数え、いちばん来やすい文字を次々つなげて、文章を作ります。自分で書くのは、次の3つです。

- `count_next(text)`：文字ごとに、その次に来た文字の回数を数える（`"あいあう"`なら、`あ`の次は`い`と`う`を1回ずつ）
- `most_likely_next(counts, char)`：`char`の次に、いちばん多く来た文字を返す
- `generate(counts, start, length)`：最初の1文字から、いちばん来やすい文字を次々つなげる

完成済みの`generate_random`は、いちばん多い文字だけでなく、回数に合わせてくじ引きで選びます。これらで使う書き方を、対話モードで試しておきます。

| 順 | 試すこと | 設計のどこで使うか |
|---|---|---|
| 1 | 回数を数える辞書（`Counter`）と、多い順の取り出し | `count_next`で次の文字を数え、`most_likely_next`でいちばん多い文字を取り出す |
| 2 | 「今の文字と次の文字」の組を順に取り出し、数える | `count_next`の中身 |
| 3 | 回数に合わせたくじ引き | 完成済みの`generate_random` |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

#### 1. 回数を数える辞書（`Counter`）と、多い順の取り出し

**目的：** `count_next`は、「`ビ`の次に`ー`が何回、`ル`が何回」のように、次の文字の回数を数えます。`most_likely_next`は、その中からいちばん多い文字を取り出します。数えるのに便利な、`collections`モジュールの`Counter`を使います。

```python title="一般形"
from collections import Counter
カウンター = Counter()        # 回数を数える辞書
カウンター[キー] += 1         # まだないキーも 0 として扱うので、そのまま足せる
カウンター.most_common(n)     # 多い順に n 個を、(キー, 回数) のタプルのリストで返す
```

```pycon
>>> from collections import Counter
>>> c = Counter()
>>> c["ー"] += 1
>>> c["ー"] += 1
>>> c["ル"] += 1
>>> c
Counter({'ー': 2, 'ル': 1})
>>> c["ン"]
0
>>> c.most_common(1)
[('ー', 2)]
>>> c.most_common(1)[0][0]
'ー'
```

| 行 | すること |
|---|---|
| `c["ー"] += 1`（2回）・`c["ル"] += 1` | `ー`を2回、`ル`を1回数える。ふつうの辞書と違い、まだないキーでもエラーにならない |
| `c["ン"]` | 一度も数えていないキーは`0` |
| `c.most_common(1)` | いちばん多い1つを、`[('ー', 2)]`の形で返す |
| `c.most_common(1)[0][0]` | 「1番目のタプルの、1つ目（キー）」で、いちばん多い文字`ー`だけを取り出す。`most_likely_next`は、これを返す |

#### 2. 「今の文字と次の文字」の組を順に取り出し、数える

**目的：** `count_next`は、文章の中の「今の文字と次の文字」の組を、前から順に全部見て数えます。組の作り方と、文字ごとのカウンターに数える書き方を試します。

```python title="一般形"
zip(文字列, 文字列[1:])                    # 「今の文字と次の文字」の組を、順に取り出す
辞書.setdefault(キー, 最初の値)             # キーがなければ最初の値を入れてから、その値を返す（04章03）
```

```pycon
>>> text = "あいあう"
>>> list(zip(text, text[1:]))
[('あ', 'い'), ('い', 'あ'), ('あ', 'う')]
>>> counts = {}
>>> counts.setdefault("あ", Counter())["い"] += 1
>>> counts
{'あ': Counter({'い': 1})}
```

| 行 | すること |
|---|---|
| `zip(text, text[1:])` | `"あいあう"`と、1文字ずらした`"いあう"`を組にする。「今の文字と次の文字」の組が3つできる |
| `counts.setdefault("あ", Counter())` | `counts`に`あ`のカウンターがなければ、空の`Counter()`を入れて、それを返す |
| `…["い"] += 1` | 返ってきた`あ`のカウンターの中の`い`を、1増やす |

`count_next`では、`zip`で取り出した組ごとに、この`setdefault`の行を実行します。

#### 3. 回数に合わせたくじ引き

**目的：** いちばん多い文字だけを選ぶと、同じ文章のくり返しになりがちです。完成済みの`generate_random`は、回数が多い文字ほど選ばれやすいくじ引きで、次の文字を選びます。そこで使っている書き方を試します。

```python title="一般形"
道具 = random.Random(数)                    # 自分専用のくじ引きの道具（同じ数から作れば、毎回同じ順で選ぶ）
道具.choices(リスト, weights=重みのリスト)   # 重みが大きいものほど選ばれやすく、1つを選んだリストを返す
```

```pycon
>>> import random
>>> rng = random.Random(1)
>>> rng.choices(["ー", "ル"], weights=[8, 1])
['ー']
>>> rng.choices(["ー", "ル"], weights=[8, 1])[0]
'ー'
```

| 行 | すること |
|---|---|
| `rng = random.Random(1)` | 1から、くじ引きの道具を作る。同じ結果を何度でも確かめられる |
| `rng.choices(["ー", "ル"], weights=[8, 1])` | `ー`が8、`ル`が1の重みでくじを引く。`ー`のほうが8倍選ばれやすい。結果はリストで返る |
| `…[0]` | リストから、選ばれた1文字を取り出す |

試し終わったら、`exit()`で対話モードを終わります。

### 書いてみよう

**作るファイル：** `14-aiml/03-llm/next_char.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 14-aiml/03-llm
touch 14-aiml/03-llm/next_char.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:14-aiml/03-llm/next_char.py -->
**`14-aiml/03-llm/next_char.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="14-aiml/03-llm/next_char.py（ファイル全体の形）"
"""「次に来やすい文字」を予測して文章を作る、とても小さな言語モデル。"""

import random
from collections import Counter
from pathlib import Path

CORPUS = Path(__file__).resolve().parent / "data" / "corpus.txt"


def count_next(text):
    """文字ごとに、その次に来た文字の回数を数えて返す。"""
    ...  # 自分で書く


def most_likely_next(counts, char):
    """char の次に、いちばん多く来た文字を返す。char が一度も出てこなかったら None。"""
    ...  # 自分で書く


def generate(counts, start, length):
    """start の1文字から始めて、いちばん来やすい文字を length 文字つなげた文章を返す。"""
    ...  # 自分で書く


def generate_random(counts, start, length, seed=None):
    """回数に応じた確率で、次の文字をくじ引きのように選んで文章を作る（完成済み）。"""
    rng = random.Random(seed)
    text = start
    for _ in range(length):
        options = counts.get(text[-1])
        if not options:
            break
        text += rng.choices(list(options), weights=list(options.values()))[0]
    return text


if __name__ == "__main__":
    text = CORPUS.read_text(encoding="utf-8")
    counts = count_next(text)
    print(f"学習した文章: {len(text)} 文字、出てきた文字の種類: {len(counts)} 種類")
    print("「デ」の次に来た文字:", counts["デ"].most_common(3))
    print()
    print("【いちばん来やすい文字をつなげる】")
    for start in ["デ", "プ", "機"]:
        print(" ", generate(counts, start, 20).replace("\n", "／"))
    print()
    print("【確率でくじ引きして選ぶ】")
    for seed in [1, 2, 3]:
        print(" ", generate_random(counts, "デ", 30, seed=seed).replace("\n", "／"))
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""「次に来やすい文字」を予測して文章を作る、とても小さな言語モデル。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `count_next(text)` | 文字ごとに、その次に来た文字の回数を数えて返す。 例：`"あいあう"` → `{"あ": Counter({"い": 1, "う": 1}), "い": Counter({"あ": 1})}` |
    | `most_likely_next(counts, char)` | `char` の次に、いちばん多く来た文字を返す。`char` が一度も出てこなかったら None。 |
    | `generate(counts, start, length)` | `start` の1文字から始めて、いちばん来やすい文字を `length` 文字つなげた文章を返す。 |

5. 下準備の関数`generate_random`は、形のとおりに打ち込みます。

6. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `count_next`：`text` の `i` 文字目と `i+1` 文字目の組を順番に見て、`counts[今の文字]` の Counter に、次の文字を1回分足す。ヒント：`counts.setdefault(今の文字, Counter())[次の文字] += 1`
- `most_likely_next`：`counts` に `char` がなければ None を返し、あれば Counter の `most_common(1)` で、いちばん多い文字を返す
- `generate`：`length` 回くり返し、最後の1文字の次に来やすい文字を `most_likely_next` で求めて、`text` の後ろにつなげる。None が返ったら、そこで止める
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-AIML-003-H1
```

## 結果を確認しよう

```text
✅ 1 次の文字を数える
✅ 2 いちばん来やすい文字
✅ 3 文章を作る
✅ 4 本物の文章で試す

合格：4/4。Claudeと答え合わせをしてみよう。
```

合格したら、実行します。

```bash
python 14-aiml/03-llm/next_char.py
```

```text
学習した文章: 323 文字、出てきた文字の種類: 114 種類
「デ」の次に来た文字: [('ー', 8), ('ル', 1)]

【いちばん来やすい文字をつなげる】
  データを受け取って保存す。／データを受け取
  プログラムはデータを受け取って保存す。／デ
  機械学習はデータを受け取って保存す。／デー

【確率でくじ引きして選ぶ】
  デーはリクエスポンと呼びまする仕組みを借りる作業の手順書です。
…
```

「くじ引き」は、回数が多い文字ほど選ばれやすい選び方です（完成済みの`generate_random`）。本物のLLMも、毎回同じ答えにならないように、このような選び方をすることがあります。

!!! question "考えてみよう　`B01-AIML-003-Q1`"

    「機械学習はデータを受け取って保存す。」は、日本語としてはそれらしいのに、内容は正しくありません（corpus.txtには「機械学習はデータから規則を学ぶ方法です。」と書いてあります）。

    1. なぜ、このモデルはまちがった文を作ったのでしょうか。モデルが「何を見て」次の文字を選んでいるかから説明してください。
    2. 本物のLLMは、ずっと長いコンテキストを見ます。それでも、事実と違うことを答えること（ハルシネーション）があるのはなぜでしょうか。

## LLMの答えを検証しよう　`B01-AIML-003-H2`

LLMは「正しいこと」ではなく「それらしい続き」を作ります。だから、答えは**公式の情報や実行結果で検証**します。

Claude Codeに、次の質問をしてみましょう。

```text
Pythonで round(2.5) と round(3.5) を実行すると、それぞれ何が返りますか？理由も教えてください。
```

答えを読んだら、自分で確かめます。

```bash
python -c "print(round(2.5), round(3.5))"
```

さらに、[Pythonの公式ドキュメントの`round`の説明](https://docs.python.org/ja/3/builtins/functions.html)を読みます。

**確認：** 実行結果（`2 4`）と公式ドキュメントの説明（ちょうど真ん中のときは偶数の方へ丸める）を見て、Claudeの答えが正しかったか判断できれば成功です。

!!! question "考えてみよう　`B01-AIML-003-Q2`"

    LLMの答えを検証するとき、「別のAIにも同じことを聞いて、答えが同じなら正しい」と考えてよいでしょうか。より確かな検証の方法を2つ挙げてください。

## Claudeと答え合わせしよう

```text
B01-AIML-003-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - LLMは、コンテキストを見て、次に来やすいトークンを1つずつ選んで文章を作る
    - それらしい文章でも、正しいとは限らない（ハルシネーション）
    - LLMの答えは、公式の情報や実行結果で検証する

!!! next "次のレベル"

    中級では、Claude APIを使ってプログラムからLLMを呼び出し、トークンの数や料金を確かめながら使う方法を学びます。
