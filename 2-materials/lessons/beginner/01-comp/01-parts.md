---
id: B01-COMP-001
title: コンピュータの部品と役割
level: 初級
area: コンピュータ基礎
required: true
time_min: 80
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
---

# コンピュータの部品と役割

## このページでできるようになること

- コンピュータが「入力 → 処理 → 出力」で動くことを説明できる
- CPU・メモリ・ストレージ・GPUの役割の違いを説明できる
- 自分のパソコンのCPU・メモリ・ストレージを確認できる
- Pythonの対話モードで、変数・リスト・if・関数・whileを小さく試せる
- 命令を取り出して実行するCPUの動きを、Pythonで再現できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `01-comp/01-parts/cpu.py` | 自分で作る（`B01-COMP-001-H2`） |

## まずイメージをつかもう

コンピュータは、レストランの厨房に似ています。

| 厨房 | コンピュータ | 役割 |
|---|---|---|
| 料理人 | **CPU** | 計算や判断をする |
| 調理台 | **メモリ（RAM）** | 今使っている材料を広げておく |
| 冷蔵庫・倉庫 | **ストレージ（SSD/HDD）** | 材料をしまっておく |
| 盛り付け専門の大人数チーム | **GPU** | 同じ作業を大量に、同時にこなす |

```mermaid
flowchart LR
  I["入力<br>キーボード・マウス"] --> C["処理<br>CPU ⇄ メモリ"]
  S[("ストレージ<br>SSD")] <--> C
  C --> O["出力<br>画面・スピーカー"]
```

## 仕組みを知ろう

### CPUとコア

**CPU**は、プログラムの命令を1つずつ実行する部品です。コンピュータの頭脳にあたります。

最近のCPUには、**コア**という「計算をする部分」が複数入っています。料理人が複数いる厨房と同じで、コアが多いと、たくさんの作業を同時に進められます。

### メモリとストレージ

**メモリ**（RAM）は、CPUが今使っているデータを置く場所です。とても速く読み書きできますが、**電源を切ると中身が消えます**。

**ストレージ**（SSD・HDD）は、データを長く保存する場所です。メモリより遅いですが、**電源を切っても中身が残ります**。SSDは電子的に記録するので速く、HDDは円盤を回して記録するので安く大容量です。

アプリを開くと、ストレージにあるプログラムやデータがメモリに読み込まれ、CPUが処理します。

### GPU

**GPU**は、画面の描画のように「同じ計算を大量に、同時に」こなすのが得意な部品です。この得意技はAIの計算にも向いているため、AIの分野でも広く使われています。

### OS

これらの部品を管理し、アプリが使えるようにする基本ソフトが**OS**（macOS、Windows、Linuxなど）です。OSは02章で詳しく学びます。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>CPU | 命令を実行する、コンピュータの頭脳 |
| <span class="term-star">★</span>コア（Core） | CPUの中で計算をする部分。多いほど同時に作業できる |
| <span class="term-star">★</span>メモリ（RAM） | 作業中のデータを置く場所。速いが電源を切ると消える |
| <span class="term-star">★</span>ストレージ（SSD/HDD） | データを長く保存する場所。電源を切っても残る |
| <span class="term-star">★</span>GPU | 同じ計算を大量に同時にこなす部品。画像処理やAIで使う |
| <span class="term-star">★</span>OS | 部品を管理し、アプリが使えるようにする基本ソフト |

!!! question "考えてみよう　`B01-COMP-001-Q1`"

    文章を書いている途中で、保存せずにパソコンの電源が切れると、書いた内容が消えてしまいます。

    なぜ消えてしまうのでしょうか。「メモリ」と「ストレージ」という言葉を使って説明してください。

## やってみよう　`B01-COMP-001-H1`

自分のパソコンの部品を、ターミナルで確認します。

=== "macOS"

    ```bash
    sysctl -n machdep.cpu.brand_string
    sysctl -n hw.ncpu
    sysctl -n hw.memsize
    df -h /
    ```

    | コマンド | 分かること |
    |---|---|
    | `sysctl -n machdep.cpu.brand_string` | CPUの名前 |
    | `sysctl -n hw.ncpu` | CPUのコアの数 |
    | `sysctl -n hw.memsize` | メモリの大きさ（バイト単位） |
    | `df -h /` | ストレージの大きさと空き容量 |

=== "Linux / WSL2"

    ```bash
    lscpu | head -20
    nproc
    free -h
    df -h /
    ```

    | コマンド | 分かること |
    |---|---|
    | `lscpu` | CPUの情報（`head -20`で最初の20行だけ表示） |
    | `nproc` | 使えるコアの数 |
    | `free -h` | メモリの大きさと使用量 |
    | `df -h /` | ストレージの大きさと空き容量 |

**確認：** CPUの名前、コアの数、メモリとストレージの大きさが表示されれば成功です。表示される数字はパソコンによって違います。

macOSでの表示例：

```text
Apple M5
10
17179869184
Filesystem        Size    Used   Avail Capacity ...  Mounted on
/dev/disk3s1s1   926Gi    12Gi   771Gi     2%  ...   /
```

!!! question "考えてみよう　`B01-COMP-001-Q2`"

    あなたのパソコンでは、メモリとストレージのどちらが大きかったですか。

    なぜ、そのような大きさの関係になっているのでしょうか。値段や速さの違いから考えてみてください。

## Pythonを小さく試そう

このあと、Pythonで小さなCPUを作ります。Pythonを書くのは、ここが初めてです。いきなりプログラム全体を書くのではなく、使う書き方を1つずつ、**対話モード**で小さく試してから進みます。

### 対話モードを開く

対話モードは、Pythonに1行ずつ話しかけて、すぐに答えをもらえる画面です。ターミナルで、次のように打ちます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

`source ../.venv/bin/activate`は、00章で作った教材専用のPythonの環境（仮想環境）を使い始めるコマンドです。ターミナルを開いてPythonを使うときは、最初にこの2行を実行します。仮想環境のくわしい仕組みは04章で学びます。

`>>>`が表示されたら、対話モードに入れています。このページの例は、次の形で書いてあります。

- `>>>`で始まる行：あなたが打つ行（`>>>`は打たない）
- `...`で始まる行：続きの行。`if`や`def`のように、下に字下げした行が続くときに出る
- 何も付いていない行：Pythonの答え

対話モードを終わるときは`exit()`と打ちます。

### 計算と変数

数を打つと、計算した答えが返ってきます。

```pycon
>>> 2 + 3
5
>>> 10 - 4
6
```

**変数**は、値に付ける名前です。`=`は「右の値を、左の名前の箱に入れる」という意味で、数学の「等しい」ではありません。名前だけを打つと、箱の中身が表示されます。

```pycon
>>> acc = 0
>>> acc = acc + 5
>>> acc
5
```

`acc = acc + 5`は「今の`acc`に5を足して、`acc`に入れ直す」です。これは`acc += 5`とも書けます。数えるときによく使います。

```pycon
>>> steps = 0
>>> steps += 1
>>> steps += 1
>>> steps
2
```

### 文字と表示

`"`で囲んだものは**文字列**（文字の並び）です。`print(...)`は、かっこの中を画面に表示します。プログラムをファイルに書いて動かすときは、`print`を使わないと何も表示されません。

```pycon
>>> op = "ADD"
>>> print(op)
ADD
>>> print("命令は", op)
命令は ADD
```

文字列の前に`f`を付けて`{}`の中に変数を書くと、変数の中身を文字列に埋め込めます。これを**f文字列**といいます。

```pycon
>>> acc = 5
>>> print(f"acc={acc}")
acc=5
```

### リスト：番号の付いた箱の並び

`[]`で値を`,`区切りに並べると、**リスト**になります。リストに入っている1つ1つの値を**要素**といいます。要素には、前から順に`0, 1, 2, ...`の**番号**（インデックス）が付いています。番号は**0から**始まります。

`リスト[番号]`で要素を取り出し、`リスト[番号] = 値`で、その要素を書きかえます。これはメモリの「番地」と同じ考え方です。

```pycon
>>> memory = [5, 0, 1]
>>> memory[0]
5
>>> memory[2]
1
>>> memory[1] = 9
>>> memory
[5, 9, 1]
```

### タプルと、分けて入れる書き方

`()`で値を並べたものは**タプル**です。リストと同じように番号で取り出せますが、あとから書きかえられません。「命令の名前と、その引数」のように、決まった組をまとめるのに使います。

`None`は「何もない」ことを表す特別な値です。

タプルの要素は、`a, b = タプル`の形で、別々の変数に分けて入れられます。

```pycon
>>> inst = ("ADD", 0)
>>> inst[0]
'ADD'
>>> op, arg = inst
>>> op
'ADD'
>>> arg
0
>>> halt = ("HALT", None)
>>> halt[1]
```

対話モードは、文字列を`'`で囲んで表示します（`'ADD'`）。最後の`halt[1]`は`None`なので、対話モードでは何も表示されません。

リストの要素をタプルにすると、命令の列を作れます。

```pycon
>>> program = [("LOAD", 1), ("ADD", 0), ("HALT", None)]
>>> program[1]
('ADD', 0)
>>> op, arg = program[1]
>>> op
'ADD'
```

### if：条件で分ける

`if 条件:`の下の、字下げ（スペース4つ）した行は、条件が成り立つときだけ実行されます。`==`は「等しいか」を調べる記号です（`=`1つは「入れる」なので、まちがえないようにしよう）。

`elif 条件:`は「そうでなく、もし〜なら」、`else:`は「どれでもなければ」です。上から順に調べて、最初に成り立ったところだけを実行します。

対話モードで`if`の行を打つと、次の行から`...`になります。字下げしてから続きを打ち、最後に何も打たずにEnterを押すと実行されます。

```pycon
>>> op = "ADD"
>>> if op == "LOAD":
...     print("読み込む")
... elif op == "ADD":
...     print("足す")
... else:
...     print("知らない命令")
...
足す
```

`op = "HALT"`にして、もう一度試してみよう。`知らない命令`と表示されるはずです。

`if`の後ろには、`True`（成り立つ）か`False`（成り立たない）になるものを書きます。`True`や`False`が入った変数をそのまま書いてもかまいません。`acc == 0`のような比べる式も、`True`か`False`になります。

```pycon
>>> trace = True
>>> if trace:
...     print("表示する")
...
表示する
>>> acc = 0
>>> acc == 0
True
>>> acc == 5
False
```

### 関数：手順に名前を付ける

`def 名前(引数):`で、**関数**（手順のまとまり）を作れます。字下げした行が関数の中身です。`return 値`で、関数の答え（戻り値）を返して、関数を終わります。作った関数は`名前(値)`で呼び出します。

```pycon
>>> def add(a, b):
...     return a + b
...
>>> add(2, 3)
5
>>> add(10, 4)
14
```

引数に`名前=値`と書いておくと、呼び出すときに省略できます（省略したら、その値になる）。これを**引数の初期値**といいます。呼び出すときに`名前=値`の形で渡すこともできます。

```pycon
>>> def greet(name, polite=False):
...     if polite:
...         return name + "さま"
...     return name + "さん"
...
>>> greet("佐藤")
'佐藤さん'
>>> greet("佐藤", polite=True)
'佐藤さま'
```

### while：くり返す

`while 条件:`の下の字下げした行は、条件が成り立つあいだ、何度もくり返されます。`while True:`と書くと、ずっとくり返します。止めるには、関数の中なら`return`で関数ごと終わらせます。

```pycon
>>> def count_to(limit):
...     n = 0
...     while True:
...         n += 1
...         print(n)
...         if n == limit:
...             return n
...
>>> count_to(3)
1
2
3
3
```

`1, 2, 3`と表示したあと、`n`が`limit`と等しくなったところで`return`が実行され、くり返しが終わります。最後の`3`は、関数が返した値です。

### ファイルで動かすときの決まり

プログラムをファイルに書いて`python ファイル名`で動かすと、特別な変数`__name__`が`"__main__"`になります。`if __name__ == "__main__":`の下に書いた行は、**ファイルを直接動かしたときだけ**実行されます。動作確認（`check.py`）がファイルを読み込むときは実行されないので、表示用の行はここに書きます。

対話モードも「直接動かしている」ので、`__name__`は`"__main__"`です。

```pycon
>>> __name__
'__main__'
>>> if __name__ == "__main__":
...     print("直接動かしたときだけ表示")
...
直接動かしたときだけ表示
```

ここまで試したら、`exit()`で対話モードを終わります。

## 小さなCPUを作ろう　`B01-COMP-001-H2`

CPUがしていることは、「命令を取り出す → 何の命令か調べる → 実行する」のくり返しです。これを**フェッチ・デコード・実行**と呼びます。上で試した書き方だけを使って、Pythonで小さなCPUを作り、その動きを1つずつ見てみます。

作るプログラムの`run`は、次の3つをくり返します。

```mermaid
flowchart TD
  F["① フェッチ<br>program[pc] を取り出す<br>pc を1進める"] --> D["② デコード<br>op が何の命令か調べる"]
  D --> E["③ 実行<br>acc や memory を変える"]
  E -->|"次の命令へ"| F
  E -->|"HALT"| S["止まる"]
```

| 名前 | 本物のCPUでいうと |
|---|---|
| `memory` | メモリ。番地（0, 1, 2…）の付いた箱が並んでいる。リストで表す |
| `acc` | CPUの中の、計算用の小さな箱（レジスタ） |
| `pc` | 次に実行する命令の番号（プログラムカウンタ） |
| `program` | メモリに置かれた命令の列（機械語）。`("ADD", 0)`のようなタプルのリストで表す |

一度に全部は書きません。4つのSTEPに分けて、STEPごとに動かして確かめます。

**作るファイル：** `01-comp/01-parts/cpu.py`（作業フォルダ`1-workspace`の中）

### STEP 1：ファイルを作って、命令の列を書く

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 01-comp/01-parts
touch 01-comp/01-parts/cpu.py
```

| コマンド | 意味 |
|---|---|
| `mkdir -p フォルダ` | フォルダを作る（`-p`：途中のフォルダもまとめて作る。もうあってもエラーにならない） |
| `touch ファイル` | 空のファイルを作る |

VS Codeのエクスプローラーで`cpu.py`を開き、次のコードを打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`#`から行の終わりまでは**コメント**で、人間向けのメモです。Pythonは無視します。

```python title="01-comp/01-parts/cpu.py（STEP 1）"
# とても小さなCPUのシミュレーター

# 1から5までを足すプログラム。memory[0]=数える数, memory[1]=合計, memory[2]=1（引く用）
SUM_PROGRAM = [
    ("LOAD", 1),    # 0: 合計を acc に
    ("ADD", 0),     # 1: 数える数を足す
    ("STORE", 1),   # 2: 合計に書き戻す
    ("LOAD", 0),    # 3: 数える数を acc に
    ("SUB", 2),     # 4: 1を引く
    ("STORE", 0),   # 5: 数える数に書き戻す
    ("JZ", 8),      # 6: 0になったら8番（HALT）へ
    ("JUMP", 0),    # 7: 0番に戻ってくり返す
    ("HALT", None), # 8: 止まる
]

if __name__ == "__main__":
    print(SUM_PROGRAM[0])
    print(SUM_PROGRAM[8])
```

リストは、`[`と`]`のあいだなら、要素ごとに改行して書けます。保存して（`Ctrl+S`、Macは`Cmd+S`）、ファイルを動かします。`python ファイル名`で、ファイルに書いたプログラムを上から順に実行します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 01-comp/01-parts/cpu.py
```

```text
('LOAD', 1)
('HALT', None)
```

0番と8番の命令が表示されれば、STEP 1は完成です。

### STEP 2：命令を取り出すだけのCPU

次に、命令を取り出して止まるところまでを作ります。`SUM_PROGRAM`の上に`run`関数を書き足し、下の`if __name__ == "__main__":`の中身を書きかえます。ファイル全体は次のとおりです。`...`のところ（TODO 1）は、上の説明を読んで自分で考えて書きます。

```python title="01-comp/01-parts/cpu.py（STEP 2）"
# とても小さなCPUのシミュレーター


def run(program, memory, trace=False):
    # program の命令を順に実行し、実行した命令の数を返す
    pc = 0       # 次に実行する命令の番号
    acc = 0      # 計算用の箱
    steps = 0    # 実行した命令の数
    while True:
        # TODO 1: 命令を取り出そう（フェッチ）。
        #         program[pc] は ("ADD", 0) のような組。op と arg に分けて受け取り、pc を1増やす
        ...
        steps += 1

        if op == "HALT":      # 止まる
            return steps

        if trace:
            print(f"{steps}回目 {op} {arg} → acc={acc} memory={memory}")


# 1から5までを足すプログラム。memory[0]=数える数, memory[1]=合計, memory[2]=1（引く用）
SUM_PROGRAM = [
    # （STEP 1 で書いた9つの命令。消さずにそのまま残す）
]

if __name__ == "__main__":
    memory = [5, 0, 1]
    steps = run([("LOAD", 1), ("ADD", 0), ("HALT", None)], memory, trace=True)
    print(f"実行した命令：{steps}個")
```

TODO 1のヒント：

- 「分けて入れる」書き方（`op, arg = ...`）で、`program[pc]`の命令を取り出す
- `pc`を1増やす（`+=`）

```bash
python 01-comp/01-parts/cpu.py
```

```text
1回目 LOAD 1 → acc=0 memory=[5, 0, 1]
2回目 ADD 0 → acc=0 memory=[5, 0, 1]
実行した命令：3個
```

命令を3つ取り出して、`HALT`で止まりました。まだ`LOAD`や`ADD`の中身を作っていないので、`acc`は0のままです。

### STEP 3：計算とメモリへの書き込み

`if op == "HALT":`の前に、`LOAD`・`ADD`・`SUB`・`STORE`を書き足します。`elif`でつなぐので、最初の`if`を`LOAD`にし、`HALT`は最後の`elif`に変えます。`run`関数は次のとおりです（ファイルのほかの部分は、STEP 2のまま）。

```python title="01-comp/01-parts/cpu.py の run（STEP 3）"
def run(program, memory, trace=False):
    # program の命令を順に実行し、実行した命令の数を返す
    pc = 0       # 次に実行する命令の番号
    acc = 0      # 計算用の箱
    steps = 0    # 実行した命令の数
    while True:
        # TODO 1（STEP 2で書いた2行）
        ...
        steps += 1

        if op == "LOAD":      # メモリの arg 番地の数を acc に入れる
            acc = memory[arg]
        elif op == "ADD":     # acc に、メモリの arg 番地の数を足す
            # TODO 2: acc に memory[arg] を足そう
            acc = ...
        elif op == "SUB":     # acc から、メモリの arg 番地の数を引く
            acc = acc - memory[arg]
        elif op == "STORE":   # acc の数を、メモリの arg 番地に書き込む
            # TODO 3: acc の数を memory の arg 番地に書き込もう
            memory[arg] = ...
        elif op == "HALT":    # 止まる
            return steps

        if trace:
            print(f"{steps}回目 {op} {arg} → acc={acc} memory={memory}")
```

`if __name__ == "__main__":`の中で動かすプログラムを、「0番地と1番地を足して、2番地に書く」に変えて試します。

```python title="01-comp/01-parts/cpu.py の最後（STEP 3）"
if __name__ == "__main__":
    memory = [2, 3, 0]
    steps = run([("LOAD", 0), ("ADD", 1), ("STORE", 2), ("HALT", None)], memory, trace=True)
    print(f"実行した命令：{steps}個")
```

```text
1回目 LOAD 0 → acc=2 memory=[2, 3, 0]
2回目 ADD 1 → acc=5 memory=[2, 3, 0]
3回目 STORE 2 → acc=5 memory=[2, 3, 5]
実行した命令：4個
```

最後に`memory`の2番地が`5`になれば、STEP 3は完成です。

### STEP 4：命令を飛ばして、くり返す

最後に、次に実行する命令を変える`JUMP`と`JZ`を、`elif op == "HALT":`の前に書き足します。完成した`run`関数は次のとおりです。`pc`を書きかえると、次に取り出す命令が変わります。

```python title="01-comp/01-parts/cpu.py の run（STEP 4・完成）"
def run(program, memory, trace=False):
    # program の命令を順に実行し、実行した命令の数を返す
    pc = 0       # 次に実行する命令の番号
    acc = 0      # 計算用の箱
    steps = 0    # 実行した命令の数
    while True:
        # TODO 1（STEP 2で書いた2行）
        ...
        steps += 1

        if op == "LOAD":      # メモリの arg 番地の数を acc に入れる
            acc = memory[arg]
        elif op == "ADD":     # acc に、メモリの arg 番地の数を足す
            acc = ...         # TODO 2（STEP 3で書いた）
        elif op == "SUB":     # acc から、メモリの arg 番地の数を引く
            acc = acc - memory[arg]
        elif op == "STORE":   # acc の数を、メモリの arg 番地に書き込む
            memory[arg] = ... # TODO 3（STEP 3で書いた）
        elif op == "JUMP":    # 次に実行する命令を arg 番にする
            pc = arg
        elif op == "JZ":      # acc が 0 のときだけ、次に実行する命令を arg 番にする
            # TODO 4: acc が 0 なら、pc を arg にしよう
            ...
        elif op == "HALT":    # 止まる
            return steps

        if trace:
            print(f"{steps}回目 {op} {arg} → acc={acc} memory={memory}")
```

TODO 4は、`elif`の中にもう1つ`if`を書きます。`if`の中の行は、さらにスペース4つ字下げします。

`if __name__ == "__main__":`の中を、1から5までを足す`SUM_PROGRAM`を動かす形に変えます。

```python title="01-comp/01-parts/cpu.py の最後（STEP 4）"
if __name__ == "__main__":
    memory = [5, 0, 1]
    steps = run(SUM_PROGRAM, memory, trace=True)
    print(f"合計：{memory[1]}（実行した命令：{steps}個）")
```

`SUM_PROGRAM`の命令の流れを図にすると、次のようになります。`JZ`と`JUMP`で、くり返しを作っています。

```mermaid
flowchart TD
  A["0〜2番：合計 ＋＝ 数える数"] --> B["3〜5番：数える数 －＝ 1"]
  B --> C{"6番 JZ<br>acc が 0？"}
  C -->|"いいえ"| D["7番 JUMP 0"] --> A
  C -->|"はい"| E["8番 HALT"]
```

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-COMP-001-H2
python 01-comp/01-parts/cpu.py
```

```text
1回目 LOAD 1 → acc=0 memory=[5, 0, 1]
2回目 ADD 0 → acc=5 memory=[5, 0, 1]
3回目 STORE 1 → acc=5 memory=[5, 5, 1]
4回目 LOAD 0 → acc=5 memory=[5, 5, 1]
5回目 SUB 2 → acc=4 memory=[5, 5, 1]
6回目 STORE 0 → acc=4 memory=[4, 5, 1]
7回目 JZ 8 → acc=4 memory=[4, 5, 1]
8回目 JUMP 0 → acc=4 memory=[4, 5, 1]
9回目 LOAD 1 → acc=5 memory=[4, 5, 1]
…
39回目 JZ 8 → acc=0 memory=[0, 15, 1]

合計：15（実行した命令：40個）
```

`1+2+3+4+5`という計算も、CPUから見ると「読む・足す・書く・比べる・飛ぶ」という単純な命令を40回くり返しているだけです。Pythonの`while`や`if`も、最後はこのような命令の列になって実行されます。

**確認：** `check.py`で3/3になり、合計が15と表示されれば成功です。

## Claudeと答え合わせしよう

```text
B01-COMP-001-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - コンピュータは「入力 → 処理 → 出力」で動く
    - CPUは計算する頭脳、メモリは作業台（速いが電源を切ると消える）、ストレージは倉庫（遅いが残る）
    - GPUは同じ計算を大量に同時にこなすのが得意で、AIでも使われる

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `command not found` | macOSとLinuxでコマンドが違う。自分のOSのタブを選んだか |
| メモリの数字が大きすぎて読めない | バイト単位。1GB＝約10億バイト。`17179869184`は16GB |

??? info "補足：起動のとき最初に動くBIOS/UEFI"

    電源を入れると、OSより先に**BIOS**や**UEFI**というプログラムが動きます。部品をチェックして、ストレージからOSを読み込む役目です。

!!! next "次のレベル"

    中級では、CPUのキャッシュや、メモリが足りないときにOSがストレージを代わりに使う仕組みを学びます。
