---
id: B01-PROG-001
title: はじめてのプログラムを読もう
level: 初級
area: プログラミング・CS
required: true
time_min: 25
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
sources:
  - title: "Python チュートリアル：形式ばらない Python の紹介"
    url: "https://docs.python.org/ja/3/tutorial/introduction.html"
---

# はじめてのプログラムを読もう

## このページでできるようになること

- プログラムが「上から順に1行ずつ実行される」ことを説明できる
- 変数を使って、値に名前を付けられる
- エラーメッセージから、間違っている行を見つけられる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `04-prog/01-first-program/sample.py` | 自分で作る（動かしてみよう） |
| `04-prog/01-first-program/sample.py` | 自分で作る（`B01-PROG-001-H1`） |
| `04-prog/01-first-program/task.py` | 自分で作る（`B01-PROG-001-H1`） |
| `04-prog/01-first-program/broken/` | 不具合を調べる演習で使うプログラム |

## まずイメージをつかもう

**プログラム**は、コンピュータへの作業の手順書です。料理のレシピに似ています。

レシピは上から順番に読みます。「卵を割る」の次に「混ぜる」。順番を飛ばしたり、入れ替えたりはしません。プログラムも同じで、**上の行から順に1行ずつ**実行されます。

```mermaid
flowchart TD
  A["1行目を実行"] --> B["2行目を実行"] --> C["3行目を実行"] --> D["…最後の行まで"]
```

## 仕組みを知ろう

### 変数

**変数**は、値に付ける名前です。名前を書いたラベル付きの箱をイメージしてください。

```python
price = 120
```

これは「`price`という箱に`120`を入れる」という意味です。数学の「等しい」ではありません。`=`の右側を計算して、左側の名前を付けて覚えておきます。

一度覚えた値は、名前で呼び出して何度でも使えます。

変数を使った計算は、次のように進みます。右側を計算してから、左側の名前の箱に入れます。

```mermaid
flowchart LR
  P["price<br>120"] --> X["price * count<br>を計算 → 360"]
  C["count<br>3"] --> X
  X -->|"= で入れる"| T["total<br>360"]
```

### 計算と表示

| 書き方 | 意味 | 例 | 結果 |
|---|---|---|---|
| `+` `-` | 足し算・引き算 | `5 + 3` | `8` |
| `*` | 掛け算 | `5 * 3` | `15` |
| `//` | 割り算（小数を切り捨て） | `7 // 2` | `3` |
| `print(...)` | 画面に表示する | `print("こんにちは")` | `こんにちは` |

`print`に`,`で区切って複数の値を渡すと、間にスペースを入れて並べて表示します。

### プログラムが実行されるまで

人間が書いた**ソースコード**は、そのままではCPU（01章）が理解できません。CPUが実行できる形に変える方法には、大きく2つあります。

| 方法 | しくみ | 主な言語 |
|---|---|---|
| **インタプリタ** | 実行するときに、ソースコードを読みながら少しずつ実行する | Python、JavaScript |
| **コンパイラ** | 実行する前に、ソースコード全体をCPUが実行できる形にまとめて変換しておく | C、Go、Rust |

```mermaid
flowchart LR
  subgraph I["インタプリタ（Python）"]
    S1["ソースコード"] --> R1["読みながら<br>1行ずつ実行"]
  end
  subgraph C["コンパイラ（C、Go など）"]
    S2["ソースコード"] --> B2["先にまとめて変換<br>実行できるファイル"] --> R2["実行"]
  end
```

このあと実行する`python 04-prog/01-first-program/sample.py`の、最初の`python`がPythonのインタプリタです。実際の仕組みはもう少し複雑ですが、初級ではこの違いが分かれば十分です。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>プログラム（Program） | コンピュータへの作業の手順書 |
| <span class="term-star">★</span>ソースコード（Source code） | 人間がプログラミング言語で書いたプログラムの文章 |
| <span class="term-star">★</span>変数（Variable） | 値に付ける名前。名前付きの箱 |
| <span class="term-star">★</span>インタプリタ（Interpreter） | ソースコードを読みながら、少しずつ実行する仕組み |
| <span class="term-star">★</span>コンパイラ（Compiler） | 実行する前に、ソースコードをCPUが実行できる形に変換する仕組み |
| <span class="term-star">★</span>例外・エラー（Exception / Error） | プログラムを実行できなくなったときに出る知らせ |

## コードを読もう

まだ実行しないでください。まず読んで、何をするか考えます。

```python
# 04-prog/01-first-program/sample.py
# 買い物の合計金額を計算するプログラム
price = 120
count = 3
total = price * count
print("合計:", total, "円")
```

!!! info "補足"

    `#`から行の終わりまでは**コメント**です。人間向けのメモで、コンピュータは無視します。

!!! question "読んで説明しよう　`B01-PROG-001-Q1`"

    - このプログラムは、何をするものだと思いますか。
    - 4行目の`total`には、どんな値が入りますか。
    - 実行すると、画面にどう表示されると思いますか。

    予想をこの章のノート（`progress/note_04.md`）に書いてから、次へ進みましょう。正解でなくて大丈夫です。

## 動かしてみよう

### STEP 1：実行する

教材のフォルダで、仮想環境を有効にしてから実行します。

まず、「コードを読もう」のコードを、自分でファイルに打ち込みます。

**作るファイル：** `04-prog/01-first-program/sample.py`（作業フォルダ`1-workspace`の中）

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 04-prog/01-first-program
touch 04-prog/01-first-program/sample.py
```

| コマンド | 意味 |
|---|---|
| `mkdir -p フォルダ` | フォルダを作る（`-p`：途中のフォルダもまとめて作る。もうあってもエラーにならない） |
| `touch ファイル` | 空のファイルを作る |

VS Codeの左側のエクスプローラーに、作ったフォルダとファイルが表示されます。`sample.py`をクリックして開き、上のコードを1行目のコメントも含めて打ち込み、保存します（`Ctrl+S`、Macは`Cmd+S`）。コピーして貼り付けずに、自分の手で打つことが大事です。

打ち込んだら、実行します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 04-prog/01-first-program/sample.py
```

**確認：** 次のように表示されれば成功です。

```text
合計: 360 円
```

最初の予想と同じでしたか。違った場合は、どこで考えがズレたかをメモしておきましょう。

### STEP 2：少し変えて予想する

VS Codeで`sample.py`を開き、`count = 3`を`count = 5`に変えて保存します。

!!! question "考えてみよう　`B01-PROG-001-Q2`"

    `count`を5に変えました。実行する前に、表示がどう変わるか予想してください。

    また、変えたのは`count`の行だけなのに、なぜ`total`の値も変わるのでしょうか。

予想を書いたら、もう一度実行して確かめます。確かめたら、`count = 3`に戻しておきましょう。

## 自分で書いてみよう　`B01-PROG-001-H1`

作るプログラムでは、値が次の順に計算されていきます。

```mermaid
flowchart TD
  T["total<br>120 × 3 = 360"] -->|"// 10"| X["tax<br>36"]
  T --> W["total_with_tax<br>360 ＋ 36 = 396"]
  X --> W
  W --> P["print で表示"]
```

**作るファイル：** `04-prog/01-first-program/task.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 04-prog/01-first-program
touch 04-prog/01-first-program/task.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="04-prog/01-first-program/task.py"
# 税込み合計を計算するプログラム
# 消費税は10%とし、1円未満は切り捨てる
price = 120
count = 3
total = price * count

# TODO 1: 消費税の金額を計算して、変数 tax に入れよう
#         ヒント：total を 10 で割る。小数を出さない割り算は「//」
tax = ...

# TODO 2: 税込み合計を計算して、変数 total_with_tax に入れよう
total_with_tax = ...

print("税込み合計:", total_with_tax, "円")
```

税込みの合計を計算するプログラムです。

骨組みの`...`の部分を、自分で書きます。

書けたら、動作確認スクリプトを実行します。

```bash
python check.py B01-PROG-001-H1
```

## 結果を確認しよう

すべてのチェックに合格すると、次のように表示されます。

```text
✅ 1 エラーなく動く
✅ 2 税込み合計が正しい
✅ 3 値段を変えても正しく計算できる

合格：3/3。Claudeと答え合わせをしてみよう。
```

❌が出たら、その下のメッセージを読んで直し、もう一度実行します。

!!! warning "答えの数字を直接書かない"

    `print("税込み合計: 396 円")`と書けば、表示は同じになります。でも、値段が変わったら正しく計算できません。チェック3は、それを確かめています。

## エラーを読んでみよう　`B01-PROG-001-R1`

`04-prog/01-first-program/broken/bug.py`は、どこかが壊れています。実行してみましょう。

```bash
python 04-prog/01-first-program/broken/bug.py
```

次のように表示されます。

```text
Traceback (most recent call last):
  File ".../broken/bug.py", line 5, in <module>
    print("合計:", total, "円")
                   ^^^^^
NameError: name 'total' is not defined. Did you mean: 'totl'?
```

エラーは、**下から読む**のがコツです。

1. 最後の行：何が起きたか（エラーの種類と説明）
2. `line 5`：どの行で起きたか
3. `^^^^^`：その行のどこか

!!! question "調べてみよう　`B01-PROG-001-R1`"

    1. 最後の行は、日本語にするとどんな意味でしょうか。
    2. なぜ、このエラーが起きたのでしょうか。
    3. どう直せばよいでしょうか。直して、実行して確かめましょう。

## Claudeと答え合わせしよう

Claude Codeに、問題IDと自分の考えを伝えます。

```text
B01-PROG-001-Q2
私の考え：
（ここに自分の予想と、実行してみて気づいたことを書く）
```

`Q1`・`Q2`・`H1`・`R1`のどれでも答え合わせできます。

!!! essential "ここが大事"

    - プログラムは、上の行から順に1行ずつ実行される
    - 変数は値に付ける名前。`=`は「右側を計算して、左側の名前で覚える」という意味
    - エラーは下から読む。最後の行で「何が」、`line`で「どこで」起きたかが分かる

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `No such file or directory` | 教材のフォルダ（`~/ultimate-it-hands-on`）にいるか。`pwd`で確かめる |
| `python: command not found` | 仮想環境を有効にしたか（`source .venv/bin/activate`） |
| 日本語が文字化けする | ファイルをUTF-8で保存したか（VS Codeの右下で確認できる） |

## 片付け

`sample.py`の`count`を3に戻していれば、片付けは不要です。

??? history "背景"

    Pythonは、1991年にグイド・ヴァン・ロッサムが公開したプログラミング言語です。読みやすさを大切にして作られていて、現在はWeb、データ分析、AIなど、幅広い分野で使われています。

!!! next "次のレベル"

    中級では、変数の「型」の仕組みや、メモリの中で値がどう扱われるかを学びます。
