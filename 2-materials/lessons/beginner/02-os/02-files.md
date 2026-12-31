---
id: B01-OS-002
title: ファイルとパスを操作しよう
level: 初級
area: OS・Linux
required: true
time_min: 75
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
sources:
  - title: "GNU Coreutils manual"
    url: "https://www.gnu.org/software/coreutils/manual/coreutils.html"
---

# ファイルとパスを操作しよう

## このページでできるようになること

- ファイルシステムが木のような形をしていることを説明できる
- 絶対パスと相対パスの違いを説明できる
- ターミナルで移動・作成・コピー・移動・表示ができる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `02-os/02-files/paths.py` | 自分で作る（`B01-OS-002-H2`） |
| `02-os/sandbox/` | 練習用のフォルダ（ファイルやフォルダの操作に使う） |

## まずイメージをつかもう

ファイルとディレクトリは、木のように枝分かれして並んでいます。いちばん上（根っこ）は`/`です。

```mermaid
flowchart TB
  R["/"] --> U["Users または home"]
  U --> Y["あなたの名前（~）"]
  Y --> P["ultimate-it-hands-on"]
  P --> W["1-workspace"]
  W --> O["02-os"]
  O --> S["sandbox"]
  S --> SC["school"]
  SC --> A["class-a"]
  SC --> B["class-b"]
```

ファイルの場所を表す道順を**パス**と呼びます。

## 仕組みを知ろう

### 絶対パスと相対パス

| 種類 | 書き方 | 例 | たとえ |
|---|---|---|---|
| 絶対パス | `/`から始める | `/Users/yamada/notes.txt` | 住所を都道府県から書く |
| 相対パス | 今いる場所から書く | `school/class-a` | 「ここから2つ先の角」 |

相対パスで使う特別な記号があります。

| 記号 | 意味 |
|---|---|
| `.` | 今いるディレクトリ |
| `..` | 1つ上のディレクトリ |
| `~` | 自分のホームディレクトリ |

### よく使うコマンド

| 一般形 | 意味 | 例 |
|---|---|---|
| `pwd` | 今いる場所を表示 | `pwd` |
| `ls [ディレクトリ名]` | 中身を一覧表示 | `ls school` |
| `cd ディレクトリ名` | 移動する | `cd school` |
| `mkdir ディレクトリ名` | ディレクトリを作る | `mkdir class-c` |
| `touch ファイル名` | 空のファイルを作る | `touch memo.txt` |
| `cat ファイル名` | ファイルの中身を表示 | `cat README.md` |
| `cp コピー元 コピー先` | コピーする | `cp a.txt b.txt` |
| `mv 移動元 移動先` | 移動する・名前を変える（移動先が新しい名前なら、名前が変わる） | `mv b.txt c.txt` |

ディレクトリ名やファイル名の所には、パス（`class-a/members.txt`や`../class-b`）も書けます。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>ファイルシステム | ファイルを木の形で整理して保存する仕組み |
| <span class="term-star">★</span>パス（Path） | ファイルやディレクトリの場所を表す道順 |
| <span class="term-star">★</span>絶対パス / 相対パス | `/`から書く道順 / 今いる場所から書く道順 |

!!! question "考えてみよう　`B01-OS-002-Q1`"

    今、`sandbox/school/class-a`にいるとします。ここから`class-b`の`members.txt`を表示したいです。

    相対パスを使ったコマンドを考えてください。

## やってみよう　`B01-OS-002-H1`

### STEP 1：演習用の場所に移動する

```bash
cd ~/ultimate-it-hands-on/1-workspace/02-os/sandbox
pwd
ls
```

**確認：** `logs`、`school`、`scripts`の3つが表示されれば成功です。

### STEP 2：移動しながら中身を見る

```bash
cd school
ls
cat README.md
cd class-a
cat members.txt
```

**確認：** `members.txt`の中身として、`山田`・`佐藤`・`鈴木`が表示されれば成功です。

### STEP 3：Q1の答えを試す

`class-a`にいるまま、Q1で考えたコマンドを実行してみましょう。

**確認：** `田中`・`高橋`が表示されれば成功です。

### STEP 4：作る・コピーする・名前を変える

```bash
cd ..
mkdir class-c
cp class-b/members.txt class-c/members.txt
mv class-c/members.txt class-c/list.txt
ls class-c
```

**確認：** `list.txt`と表示されれば成功です。`cp`でコピーし、`mv`で名前を変えました。

## エラーを読んでみよう　`B01-OS-002-R1`

`school`にいる状態で、次を実行します。

```bash
cat members.txt
```

```text
cat: members.txt: No such file or directory
```

!!! question "調べてみよう　`B01-OS-002-R1`"

    1. このエラーは、日本語にするとどんな意味でしょうか。
    2. なぜエラーになったのでしょうか。`pwd`と`ls`を使って調べてください。
    3. `school`にいるまま、正しく表示するにはどう書けばよいでしょうか。

## H2で使う書き方を小さく試そう

**これから何をするか：** H2では、`paths.py`に次の2つの関数を書きます。

- `resolve(cwd, path)`：今いる場所`cwd`と、相対パスや絶対パス`path`から、行き先の絶対パスを計算する。パスを`/`で分け、`..`なら1つ上へ、`.`なら何もしない、ほかの名前なら下へ進む
- `find_files(folder, ext)`：フォルダの中を、下の階層まで全部探して、拡張子が`ext`のファイルを集める

そのために必要な書き方を、先に対話モードで試します。

| 試すこと | 設計のどこで使うか |
|---|---|
| 文字列の始まりと終わりを調べる | `resolve`で、`/`で始まる絶対パスかを調べる。`find_files`で、拡張子が合うかを調べる |
| 区切りの文字で分ける・つなぐ | `resolve`で、パスを名前のリストに分け、最後に`/`でつないでパスに戻す |
| リストの最後を取り除く | `resolve`で、`..`のときに1つ上へ戻る（TODO 1） |
| in と != | `resolve`で、空の名前や`.`かを調べる |
| continue | `resolve`で、空の名前や`.`を飛ばして次へ進む |
| フォルダの中を見る | `find_files`で、フォルダの中の名前を並べ、フォルダかファイルかを調べる |
| 再帰 | `find_files`で、見つけたフォルダの中も、同じ関数で探す（TODO 2） |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

### 文字列の始まりと終わりを調べる

**目的：** `resolve`は、`path`が`/`で始まれば絶対パス、そうでなければ今いる場所からの相対パスとして計算します。`find_files`は、名前が`.txt`などで終わるファイルだけを集めます。

`文字列.startswith(文字列)`は「その文字列で始まるか」、`文字列.endswith(文字列)`は「その文字列で終わるか」を、`True`か`False`で返します。

```pycon
>>> "/etc/hosts".startswith("/")
True
>>> "docs/a.txt".startswith("/")
False
>>> "members.txt".endswith(".txt")
True
>>> "app.log".endswith(".txt")
False
```

### 区切りの文字で分ける・つなぐ

**目的：** `resolve`は、`/home/taro/docs`のようなパスを`["home", "taro", "docs"]`に分けて、1つずつ処理します。最後に`/`でつないで、パスの形に戻します。

`split()`のかっこの中に文字を書くと、空白ではなく、その文字で分けます。`strip()`のかっこの中に文字を書くと、前後からその文字を取り除きます。`join`は、02章01の`split`の逆で、リストを区切りの文字でつなぎます。

```pycon
>>> "/home/taro/docs".strip("/")
'home/taro/docs'
>>> "home/taro/docs".split("/")
['home', 'taro', 'docs']
>>> "../music/./a.mp3".split("/")
['..', 'music', '.', 'a.mp3']
>>> "/" + "/".join(["home", "taro", "music"])
'/home/taro/music'
```

### リストの最後を取り除く

**目的：** `resolve`で`..`（1つ上）が来たら、名前のリストの最後を取り除きます。ほかの名前なら、最後に付け足します（TODO 1）。

`リスト.pop()`は、リストの最後の要素を取り除きます（取り除いた要素を返します）。`リスト.append(値)`の逆です。リストどうしは`+=`でつなげられます。

```pycon
>>> parts = ["home", "taro", "docs"]
>>> parts.pop()
'docs'
>>> parts
['home', 'taro']
>>> parts.append("music")
>>> parts
['home', 'taro', 'music']
>>> parts += ["a.mp3", "b.mp3"]
>>> parts
['home', 'taro', 'music', 'a.mp3', 'b.mp3']
```

空のリストは`if`の条件で「成り立たない」と扱われるので、`if parts:`は「`parts`が空でなければ」という意味です。空のリストで`pop()`するとエラーになるので、先に確かめます。

```pycon
>>> parts = []
>>> if parts:
...     parts.pop()
...
>>> parts
[]
```

### in と !=

**目的：** `resolve`は、`//`や`/./`から出てくる空の名前や`.`（今の場所）を、まとめて調べて飛ばします。その調べ方を試します。

```python title="一般形"
値 in 並び   # 並びの中に値があるか
値 != 値     # 等しくないか
```

`値 in 並び`は、「並びの中に、その値があるか」を`True`か`False`で返します。`!=`は「等しくない」です。

```pycon
>>> "." in ("", ".")
True
>>> "music" in ("", ".")
False
>>> "/" != "/"
False
>>> "/home" != "/"
True
```

`("", ".")`は、空の文字列と`"."`の2つが入ったタプルです。

### continue：このくり返しを飛ばす

**目的：** `resolve`で、空の名前や`.`のときは何もせずに、次の名前へ進みます。

```python title="一般形"
for 変数 in 並び:
    if 飛ばす条件:
        continue   # この回の残りを飛ばして、次の要素へ
    処理
```

`for`の中で`continue`が実行されると、その回の残りを飛ばして、次の要素に進みます。`break`は、くり返し全体を抜けるのでした。

```pycon
>>> for name in ["music", ".", "a.mp3"]:
...     if name == ".":
...         continue
...     print(name)
...
music
a.mp3
```

### フォルダの中を見る

**目的：** `find_files`は、フォルダの中の名前を名前順に並べ、1つずつ「フォルダか、ファイルか」を調べます。そのための`os`の関数を試します。

`os.listdir(フォルダ)`は、フォルダの中のファイルとフォルダの名前を、リストで返します。並び順は決まっていないので、`sorted(リスト)`で名前順に並べかえます。

`os.path.join(フォルダ, 名前)`は、`/`でつないでパスを作ります。`os.path.isdir(パス)`は、そのパスがフォルダなら`True`を返します。

```pycon
>>> import os
>>> sorted(["b", "c", "a"])
['a', 'b', 'c']
>>> sorted(os.listdir("02-os/sandbox"))
['logs', 'school', 'scripts']
>>> os.path.join("02-os/sandbox", "school")
'02-os/sandbox/school'
>>> os.path.isdir("02-os/sandbox/school")
True
>>> os.path.isdir("02-os/sandbox/school/README.md")
False
```

### 関数の中から、自分自身を呼ぶ（再帰）

**目的：** フォルダの中にはフォルダがあり、その中にもまたフォルダがあります。`find_files`は、見つけたフォルダの中を、自分自身を呼んで探します（TODO 2）。その「自分自身を呼ぶ」動きを、小さな例で試します。

関数の中から、その関数自身を呼ぶこともできます。これを**再帰**といいます。フォルダの中にフォルダがあり、その中にまたフォルダがある、という形をたどるのに向いています。

次の`countdown`は、`n`を表示してから、`n - 1`で自分自身を呼びます。`n`が0になったら、呼ばずに終わります。

```pycon
>>> def countdown(n):
...     if n == 0:
...         return
...     print(n)
...     countdown(n - 1)
...
>>> countdown(3)
3
2
1
```

`return`の後ろに何も書かないと、値を返さずに関数を終わります。

試し終わったら、`exit()`で対話モードを終わります。

## パスの解決を自分で書こう　`B01-OS-002-H2`

`cd ../music`と打ったとき、OSは「今いる場所」と「`..`」から、行き先の絶対パスを計算しています。この計算と、フォルダの中を下の階層まで探す`find`のような動きを、自分で書きます。

`resolve("/home/taro/docs", "../music/./a.mp3")`では、`parts`が次のように変わります。

```mermaid
flowchart TD
  S["home, taro, docs<br>（cwd から）"] -->|"..：最後を取る"| A["home, taro"]
  A -->|"music：足す"| B["home, taro, music"]
  B -->|".：何もしない"| C["home, taro, music"]
  C -->|"a.mp3：足す"| D["home, taro, music, a.mp3"]
  D --> R["/home/taro/music/a.mp3"]
```

`find_files`は、フォルダを見つけるたびに自分自身を呼んで、下の階層へ入っていきます。

```mermaid
flowchart TD
  F0["find_files(sandbox)"] --> L["logs/"]
  F0 --> SC["school/"]
  F0 --> SP["scripts/"]
  SC --> R["README.md"]
  SC --> A["class-a/"] --> AM["members.txt ✅"]
  SC --> B["class-b/"] --> BM["members.txt ✅"]
  L --> LG["app.log"]
  SP --> H["hello.sh"]
```

**作るファイル：** `02-os/02-files/paths.py`（作業フォルダ`1-workspace`の中）

関数を1つ書くたびに動かして確かめます。2つのSTEPに分けて進めます。

### STEP 1：パスを解決する（resolve）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 02-os/02-files
touch 02-os/02-files/paths.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分（TODO 1）は、上の図と説明を読んで自分で考えて書きます。

```python title="02-os/02-files/paths.py（STEP 1）"
"""パスの解決と、ファイル探しを自分で書くプログラム。"""
import os


def resolve(cwd, path):
    """今いる場所 cwd から見た path を、絶対パスにする（os.path は使わない）。

    例：resolve("/home/taro/docs", "../music/./a.mp3") → "/home/taro/music/a.mp3"
    """
    if path.startswith("/"):
        parts = []                       # 絶対パスなら、cwd は使わない
    elif cwd == "/":
        parts = []                       # cwd が一番上なら、空から始める
    else:
        parts = cwd.strip("/").split("/")
    for name in path.split("/"):
        if name in ("", "."):
            continue                     # 「//」や「.」（今の場所）は何もしない
        # TODO 1: ".." なら1つ上へ（parts の最後を取り除く。ただし parts が空なら何もしない）。
        #         それ以外の名前なら、parts の最後に付け足す
        ...
    return "/" + "/".join(parts)


if __name__ == "__main__":
    print(resolve("/home/taro/docs", "report.txt"))
    print(resolve("/home/taro/docs", "../music/./a.mp3"))
    print(resolve("/home/taro/docs", "/etc/hosts"))
    print(resolve("/", "../.."))
```

TODO 1のヒント：

- `if name == "..":`と`else:`で分ける
- `..`のときは、上で試した`if parts:`の中で`parts.pop()`する
- それ以外のときは、`parts.append(name)`

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 02-os/02-files/paths.py
```

```text
/home/taro/docs/report.txt
/home/taro/music/a.mp3
/etc/hosts
/
```

4行とも同じになれば、STEP 1は完成です。

### STEP 2：下の階層までファイルを探す（find_files）

`resolve`の下に`find_files`を書き足し、`if __name__ == "__main__":`の中に、ファイルを探す行を書き足します。ファイルの後半は次のとおりです。

```python title="02-os/02-files/paths.py（STEP 2・後半）"
def resolve(cwd, path):
    # （STEP 1で書いたまま）


def find_files(folder, ext):
    """folder の中（下の階層もすべて）から、拡張子が ext のファイルのパスを、名前順のリストで返す。"""
    found = []
    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)
        if os.path.isdir(path):
            # TODO 2: フォルダなら、その中も同じように探して、結果を found に足す（自分自身を呼ぶ）
            ...
        elif name.endswith(ext):
            found.append(path)
    return found


if __name__ == "__main__":
    print(resolve("/home/taro/docs", "report.txt"))
    print(resolve("/home/taro/docs", "../music/./a.mp3"))
    print(resolve("/home/taro/docs", "/etc/hosts"))
    print(resolve("/", "../.."))
    print()
    for p in find_files("02-os/sandbox", ".txt"):
        print(p)
```

TODO 2のヒント：`find_files(path, ext)`は、そのフォルダの中で見つかったパスのリストを返します。それを`found`に`+=`でつなげます。1行で書けます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-OS-002-H2
python 02-os/02-files/paths.py
```

```text
/home/taro/docs/report.txt
/home/taro/music/a.mp3
/etc/hosts
/

02-os/sandbox/school/class-a/members.txt
02-os/sandbox/school/class-b/members.txt
```

結果を、本物のコマンドと比べてみましょう。

```bash title="一般形"
find フォルダ -name "名前の形"   # フォルダの中を全部たどって、名前の形に合うファイルを探す（* は「何でもよい」）
```

```bash
find 02-os/sandbox -name "*.txt"
```

`find フォルダ -name "*.txt"`は、フォルダの中（下の階層もすべて）から、名前が`.txt`で終わるものを探すコマンドです。`*`は「どんな文字でも」という意味です。

**確認：** `check.py`で3/3になり、自分の`find_files`と`find`で同じファイルが見つかれば成功です。

## Claudeと答え合わせしよう

```text
B01-OS-002-R1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - ファイルシステムは`/`を根っことする木の形
    - 絶対パスは`/`から、相対パスは今いる場所から書く。`..`は1つ上
    - 「No such file or directory」が出たら、`pwd`と`ls`で今いる場所を確かめる

## 片付け

```bash title="一般形"
rm ファイル名            # ファイルを削除する（ごみ箱には入らない）
rm -r ディレクトリ名     # ディレクトリを、中身ごと削除する
```

STEP 4で作った`class-c`を削除します。`school`にいることを確かめてから実行します。

```bash
cd ~/ultimate-it-hands-on/1-workspace/02-os/sandbox/school
rm -r class-c
```

!!! warning "注意：`rm`は元に戻せません"

    `rm`で消したファイルは、ゴミ箱に入らず、すぐに消えます。`-r`はディレクトリの中身ごと消すオプションです。消す前に、`pwd`で場所を、`ls`で対象を必ず確かめましょう。

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `No such file or directory` | 今いる場所（`pwd`）と、そこにあるもの（`ls`）を確かめる |
| 日本語のファイル名が打ちにくい | 途中まで打って`Tab`キーを押すと、名前を補ってくれる |

!!! next "次のレベル"

    中級では、`find`や`grep`でファイルを探す方法や、シェルスクリプトで作業を自動化する方法を学びます。
