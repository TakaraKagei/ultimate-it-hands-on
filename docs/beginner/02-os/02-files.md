---
id: B01-OS-002
title: ファイルとパスを操作しよう
level: 初級
area: OS・Linux
required: true
time_min: 55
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

## まずイメージをつかもう

ファイルとディレクトリは、木のように枝分かれして並んでいます。いちばん上（根っこ）は`/`です。

```mermaid
flowchart TB
  R["/"] --> U["Users または home"]
  U --> Y["あなたの名前（~）"]
  Y --> P["ultimate-it-hands-on"]
  P --> E["exercises"]
  E --> S["…/sandbox"]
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

| コマンド | 意味 | 例 |
|---|---|---|
| `pwd` | 今いる場所を表示 | `pwd` |
| `ls` | 中身を一覧表示 | `ls school` |
| `cd` | 移動する | `cd school` |
| `mkdir` | ディレクトリを作る | `mkdir class-c` |
| `touch` | 空のファイルを作る | `touch memo.txt` |
| `cat` | ファイルの中身を表示 | `cat README.md` |
| `cp` | コピーする | `cp a.txt b.txt` |
| `mv` | 移動する・名前を変える | `mv b.txt c.txt` |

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
cd ~/ultimate-it-hands-on/exercises/beginner/os/sandbox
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

## パスの解決を自分で書こう　`B01-OS-002-H2`

`cd ../music`と打ったとき、OSは「今いる場所」と「`..`」から、行き先の絶対パスを計算しています。この計算と、フォルダの中を下の階層まで探す`find`のような動きを、自分で書きます。

`exercises/beginner/os/002/starter/paths.py`の`____`を書き換えます。

- TODO 1：`resolve`　`..`なら1つ上へ、ふつうの名前なら1つ下へ
- TODO 2：`find_files`　フォルダなら、その中も同じ関数で探す（関数が自分自身を呼ぶ**再帰**）

```bash
cd ~/ultimate-it-hands-on
source .venv/bin/activate
python exercises/beginner/os/002/check.py
python exercises/beginner/os/002/starter/paths.py
```

```text
/home/taro/docs/report.txt
/home/taro/music/a.mp3
/etc/hosts
/

exercises/beginner/os/sandbox/school/class-a/members.txt
exercises/beginner/os/sandbox/school/class-b/members.txt
```

結果を、本物のコマンドと比べてみましょう。

```bash
find exercises/beginner/os/sandbox -name "*.txt"
```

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

STEP 4で作った`class-c`を削除します。`school`にいることを確かめてから実行します。

```bash
cd ~/ultimate-it-hands-on/exercises/beginner/os/sandbox/school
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
