---
id: B01-PROG-004
title: 関数とエラー、仮想環境
level: 初級
area: プログラミング・CS
required: true
time_min: 60
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
sources:
  - title: "Python チュートリアル：エラーと例外"
    url: "https://docs.python.org/ja/3/tutorial/errors.html"
  - title: "Python チュートリアル：仮想環境とパッケージ"
    url: "https://docs.python.org/ja/3/tutorial/venv.html"
---

# 関数とエラー、仮想環境

## このページでできるようになること

- 関数を作り、引数と戻り値を使える
- `raise`でエラーを起こし、`try`でエラーを受け止められる
- 仮想環境とパッケージが何のためにあるか説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `04-prog/04-function/sample.py` | 自分で作る（動かしてみよう） |
| `04-prog/04-function/task.py` | 自分で作る（`B01-PROG-004-H1`） |
| `04-prog/04-function/broken/` | 不具合を調べる演習で使うプログラム |

## まずイメージをつかもう

**関数**は、自動販売機に似ています。お金とボタン（**引数**）を入れると、飲み物（**戻り値**）が出てきます。中の仕組みを知らなくても、使い方さえ分かれば何度でも使えます。

```mermaid
flowchart LR
  I["引数<br>360"] --> F["関数<br>price_with_tax"] --> O["戻り値<br>396"]
```

## 仕組みを知ろう

### 関数

```python
def greet(name):
    return "こんにちは、" + name + "さん"

message = greet("山田")
```

| 部分 | 意味 |
|---|---|
| `def` | 関数を作る（define）合図 |
| `name` | **引数**。呼び出すときに渡す値を受け取る |
| `return` | **戻り値**。関数の結果を呼び出した側に返す |

同じ処理を何度も書かずに済み、名前で「何をするか」が分かるようになります。

### エラーを起こす・受け止める

```python title="一般形"
raise エラーの名前("説明の文")   # エラーを起こす
raise ValueError("説明の文")     # 値がおかしいことを知らせるエラー

try:
    エラーが起きるかもしれない処理
except エラーの名前 as 変数:     # 変数に、起きたエラーが入る
    受け止めたときの処理
```

おかしな値を渡されたとき、関数は`raise`でエラー（**例外**）を起こして知らせます。

```python
if price < 0:
    raise ValueError("価格はマイナスにできません")
```

呼び出す側は、`try`と`except`でエラーを受け止めて、プログラムを止めずに対応できます。

```python
try:
    price_with_tax(-100)
except ValueError as error:
    print("エラー:", error)
```

エラーは、起きた場所から呼び出した側へ戻っていきます。`except`で受け止めれば、プログラムは止まりません。

```mermaid
flowchart TD
  C["try の中で<br>price_with_tax(-100) を呼ぶ"] --> F{"price ＜ 0 ？"}
  F -->|"はい"| R["raise ValueError"]
  F -->|"いいえ"| OK["税込み価格を return"]
  R -->|"呼び出した側へ戻る"| E["except ValueError で受け止める<br>エラー: 価格はマイナスにできません"]
  E --> N["プログラムは続く"]
  OK --> N
```

対話モードで、エラーを起こして受け止めてみましょう（`python`で開き、終わったら`exit()`）。

```pycon
>>> def ticket_price(age):
...     if age < 0:
...         raise ValueError("年齢はマイナスにできません")
...     return 500 if age < 12 else 1000
...
>>> ticket_price(8)
500
>>> ticket_price(-1)
Traceback (most recent call last):
  ...
ValueError: 年齢はマイナスにできません
>>> try:
...     ticket_price(-1)
... except ValueError as error:
...     print("エラー:", error)
...
エラー: 年齢はマイナスにできません
```

`raise`で起こしたエラーは、受け止めなければ`Traceback`を表示してプログラムを止めます。`except ValueError as error:`と書くと、受け止めたエラーを`error`という名前で受け取れます。

エラーにはいくつも種類があり、よく使うものは次のとおりです。

| エラーの名前 | 起きるとき |
|---|---|
| `ValueError` | 値がおかしい（型は合っているが、中身がだめ） |
| `TypeError` | 型が違う（数のはずが文字列、など） |
| `KeyError` | 辞書にそのキーがない |
| `FileNotFoundError` | ファイルが見つからない |

`isinstance(値, 型)`は、値がその型かどうかを`True`か`False`で返します。受け取った値の型を確かめ、違っていたらエラーを起こすときなどに使います。

```pycon
>>> isinstance(100, int)
True
>>> isinstance("100", int)
False
>>> isinstance("100", str)
True
```

### 関数を値として渡す（lambda）

関数も、値と同じように、ほかの関数に渡せます。`sorted(リスト, key=関数)`と書くと、`sorted`は、要素ごとにその関数を呼んだ結果の順に並べます。

```pycon
>>> words = ["banana", "fig", "apple"]
>>> sorted(words)
['apple', 'banana', 'fig']
>>> sorted(words, key=len)
['fig', 'apple', 'banana']
```

`key=len`は、「`len(要素)`、つまり文字数の順に並べる」です。

```python title="一般形"
lambda 引数: 式   # 引数を受け取って、式の値を返す、名前のない関数
```

並べる基準が短い式のときは、`def`で関数を作る代わりに、`lambda 引数: 式`で、その場で名前のない小さな関数を作れます。`lambda x: x[1]`は、`def f(x): return x[1]`と同じ意味です。

```pycon
>>> counts = [("apple", 3), ("fig", 5), ("banana", 1)]
>>> sorted(counts, key=lambda pair: pair[1])
[('banana', 1), ('apple', 3), ('fig', 5)]
>>> sorted(counts, key=lambda pair: pair[1], reverse=True)
[('fig', 5), ('apple', 3), ('banana', 1)]
```

`reverse=True`を付けると、大きい順（逆の順）になります。

### 仮想環境とパッケージ

ほかの人が作った便利な関数のまとまりを**ライブラリ**や**パッケージ**と呼び、`pip`でインストールします。

プロジェクトごとに必要なパッケージやそのバージョンは違います。**仮想環境**（venv）は、プロジェクトごとに専用のPython置き場を作る仕組みです。この教材の`.venv`も仮想環境です。教材のフォルダにあるので、作業フォルダからは`source ../.venv/bin/activate`（`..`は1つ上のフォルダ）で有効にしていました。

```bash
python -m venv .venv               # 仮想環境を作る
source .venv/bin/activate          # 有効にする
pip install -r requirements.txt    # 必要なパッケージをまとめて入れる
```

`python -m モジュール名`は、Pythonのモジュールを、プログラムとして動かす書き方です。`python -m venv .venv`は、`venv`モジュールで、`.venv`という名前の仮想環境を作ります。

`requirements.txt`には、必要なパッケージとバージョンの一覧が書かれています。

```mermaid
flowchart TD
  P["パソコンの Python"] --> A["プロジェクトA の .venv<br>パッケージX 1.0"]
  P --> B["プロジェクトB の .venv<br>パッケージX 2.0"]
  RA["A の requirements.txt"] -.->|"pip install -r"| A
  RB["B の requirements.txt"] -.->|"pip install -r"| B
```

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>関数（Function） | 処理に名前を付けて、何度でも使えるようにしたもの |
| <span class="term-star">★</span>引数 / 戻り値 | 関数に渡す値 / 関数が返す結果 |
| <span class="term-star">★</span>ライブラリ（Library） | 他の人が作った、便利な関数などのまとまり |
| <span class="term-star">★</span>仮想環境（venv） | プロジェクトごとの専用のPython置き場 |
| ☆パッケージ（Package） | インストールできる形にまとめたライブラリ |
| ☆lambda（ラムダ） | `lambda 引数: 式`で作る、名前のない小さな関数 |

## コードを読もう

```python
# 04-prog/04-function/sample.py
def greet(name):
    return "こんにちは、" + name + "さん"


print(greet("山田"))
print(greet("佐藤"))
```

!!! question "読んで説明しよう　`B01-PROG-004-Q1`"

    - 表示される2行を予想してください。
    - `return`を`print`に変えると、関数の使い方の何が変わるでしょうか。（ヒント：戻り値を変数に入れて、あとで使いたいとき）

## 動かしてみよう

まず、「コードを読もう」のコードを、自分でファイルに打ち込みます。

**作るファイル：** `04-prog/04-function/sample.py`（作業フォルダ`1-workspace`の中）

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 04-prog/04-function
touch 04-prog/04-function/sample.py
```

VS Codeで`sample.py`を開き、上のコードを打ち込んで保存します。

打ち込んだら、実行します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 04-prog/04-function/sample.py
```

**確認：**

```text
こんにちは、山田さん
こんにちは、佐藤さん
```

```bash title="一般形"
which コマンド名   # そのコマンドとして動くファイルの場所を表示する
pip list           # 入っているライブラリを一覧表示する
```

続けて、仮想環境の中にいることを確かめます。

```bash
which python
pip list
```

**確認：** `which python`の結果が`…/ultimate-it-hands-on/.venv/bin/python`で終われば成功です。`pip list`には、`zensical`や`pytest`が表示されます。

## 自分で書いてみよう　`B01-PROG-004-H1`

作る関数`price_with_tax`の中の流れは、次のとおりです。

```mermaid
flowchart TD
  I["引数 price"] --> Q{"price ＜ 0 ？"}
  Q -->|"はい"| R["raise ValueError"]
  Q -->|"いいえ"| C["price ＋ price // 10"]
  C --> O["return で返す<br>例：360 → 396"]
```

**作るファイル：** `04-prog/04-function/task.py`（作業フォルダ`1-workspace`の中）

空のファイルを作ります。フォルダ`04-prog/04-function`は、このページの上のほうで作りました。まだない人（前の演習を飛ばした人など）は、先に`mkdir -p 04-prog/04-function`でフォルダを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
touch 04-prog/04-function/task.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="04-prog/04-function/task.py"
# 税込み価格を計算する関数を作ろう


def price_with_tax(price):
    """税抜き価格 price を受け取り、10%の消費税を足した金額（整数）を返す。

    price がマイナスのときは ValueError を起こす。
    """
    # TODO 1: price がマイナスなら、ValueError を起こそう
    # ヒント：raise ValueError("価格はマイナスにできません")
    ...

    # TODO 2: 税込み価格を計算して返そう（1円未満は切り捨て）
    # ヒント：price + price // 10
    ...


if __name__ == "__main__":
    print(price_with_tax(360), "円")
    print(price_with_tax(1000), "円")
```

税込み価格を返す関数`price_with_tax`を完成させます。

骨組みの`...`の部分を、自分で書きます。

- マイナスの価格なら`ValueError`を起こす
- それ以外は、10%の税を足した金額（1円未満は切り捨て）を`return`で返す

```bash
python check.py B01-PROG-004-H1
```

## 結果を確認しよう

```text
✅ 1 ファイルを読み込める
✅ 2 税込み価格を返す
✅ 3 切り捨てと0円
✅ 4 マイナスはエラーになる

合格：4/4。Claudeと答え合わせをしてみよう。
```

## エラーを読んでみよう　`B01-PROG-004-R1`

`broken/bug.py`は、年齢を入力すると10年後の年齢を表示するプログラムです。実行して、`20`と入力してみましょう。

```bash
python 04-prog/04-function/broken/bug.py
```

```text
年齢を入力してください: 20
Traceback (most recent call last):
  File ".../broken/bug.py", line 3, in <module>
    print("10年後は", age + 10, "歳です")
                      ~~~~^~~~
TypeError: can only concatenate str (not "int") to str
```

!!! question "調べてみよう　`B01-PROG-004-R1`"

    1. 最後の行は、どんな意味でしょうか。前のレッスンの「型」を使って説明してください。
    2. `input()`が返す値の型を、対話モードで`type(input())`を使って調べてください。
    3. どう直せばよいでしょうか。直して確かめましょう。（ヒント：`int()`）

## Claudeと答え合わせしよう

```text
B01-PROG-004-R1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - 関数は、引数を受け取り、`return`で戻り値を返す
    - おかしな値には`raise`でエラーを起こし、呼び出し側は`try`で受け止められる
    - 仮想環境で、プロジェクトごとにパッケージを分けて管理する

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| 戻り値が`None`になる | `return`を書き忘れていないか |
| `ModuleNotFoundError` | 仮想環境を有効にしたか。`pip install -r requirements.txt`をしたか |

!!! next "次のレベル"

    中級では、自分でパッケージを作る方法や、型ヒントでコードを分かりやすくする方法を学びます。
