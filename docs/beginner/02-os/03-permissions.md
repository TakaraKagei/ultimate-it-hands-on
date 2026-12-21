---
id: B01-OS-003
title: 権限とユーザー
level: 初級
area: OS・Linux
required: true
time_min: 45
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
sources:
  - title: "GNU Coreutils: chmod invocation"
    url: "https://www.gnu.org/software/coreutils/manual/html_node/chmod-invocation.html"
---

# 権限とユーザー

## このページでできるようになること

- ユーザーと権限が何のためにあるか説明できる
- `ls -l`の表示から、読み・書き・実行の権限を読み取れる
- `chmod`で実行権限を付けられる

## まずイメージをつかもう

学校の教室には、「生徒は入れるが、職員室には先生しか入れない」というルールがあります。

コンピュータも同じで、1台を何人もの**ユーザー**が使います。ファイルごとに「誰が・何をしてよいか」という**権限**を決めて、大事なファイルを守っています。

## 仕組みを知ろう

### 3種類の権限

| 記号 | 権限 | ファイルの場合 |
|---|---|---|
| `r` | 読み取り（read） | 中身を見られる |
| `w` | 書き込み（write） | 中身を変えられる |
| `x` | 実行（execute） | プログラムとして動かせる |

### 3種類の相手

権限は、「持ち主」「グループ」「その他の人」の3つに分けて決めます。

```text
-rwxr-xr-x
 │  │  └ その他の人：r-x（読める・実行できる）
 │  └ グループ  ：r-x（読める・実行できる）
 └ 持ち主      ：rwx（読める・書ける・実行できる）
```

`-`は「その権限がない」という意味です。いちばん左の文字は種類で、`-`はファイル、`d`はディレクトリです。

### 管理者（root）と sudo

すべての権限を持つ特別なユーザーを**root**（管理者）と呼びます。ふだんは普通のユーザーで作業し、必要なときだけ`sudo`を付けて管理者として実行します。間違った操作で大事なファイルを壊さないためです。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>ユーザー（User） | コンピュータを使う人ごとのアカウント |
| <span class="term-star">★</span>権限（Permission） | 誰がファイルに何をしてよいかの決まり |
| ☆グループ（Group） | ユーザーをまとめたもの。まとめて権限を与えられる |

!!! question "考えてみよう　`B01-OS-003-Q1`"

    `-rw-r--r--`という権限のファイルがあります。

    持ち主・グループ・その他の人は、それぞれ何ができるでしょうか。このファイルをプログラムとして実行できる人はいますか。

## やってみよう　`B01-OS-003-H1`

### STEP 1：権限を見る

```bash
cd ~/ultimate-it-hands-on/exercises/beginner/os/sandbox
ls -l scripts
```

```text
-rw-r--r--  1 yamada  staff  53 Dec 21 10:25 hello.sh
```

`hello.sh`は、あいさつを表示するシェルスクリプト（コマンドを並べたファイル）です。

### STEP 2：実行してみる

```bash
./scripts/hello.sh
```

`./`は「今いる場所にある」という意味です。

**確認：** 次のようなエラーになります（シェルによって表示は少し違います）。

```text
zsh: permission denied: ./scripts/hello.sh
```

!!! question "考えてみよう　`B01-OS-003-Q2`"

    STEP 1の権限の表示を見て、なぜ「permission denied（権限がない）」になったのか説明してください。

### STEP 3：実行権限を付ける

```bash
chmod +x scripts/hello.sh
ls -l scripts
./scripts/hello.sh
```

`chmod +x`は「実行権限（`x`）を付ける」という意味です。

**確認：** 権限が`-rwxr-xr-x`に変わり、`こんにちは、あなたの名前 さん！`と表示されれば成功です。

## 権限の数字を自分で変換しよう　`B01-OS-003-H2`

`chmod 755`の`755`は、ただの番号ではありません。1けたが3つのビット（`r`＝4、`w`＝2、`x`＝1）の足し算になっています。OSは、この数をビットとして調べて、読める・書ける・実行できるを決めています。

`exercises/beginner/os/003/starter/perm.py`の`____`を書き換えます。

- TODO 1：`digit_to_symbol`　`d & 4`（ビットのAND）で、`r`が入っているかを調べる
- TODO 2：`to_octal`　`r`・`w`・`x`を4・2・1にして足す

```bash
cd ~/ultimate-it-hands-on
source .venv/bin/activate
python exercises/beginner/os/003/check.py
python exercises/beginner/os/003/starter/perm.py
```

```text
755 → rwxr-xr-x → 755
644 → rw-r--r-- → 644
600 → rw------- → 600
777 → rwxrwxrwx → 777

exercises/beginner/os/sandbox/scripts/hello.sh の権限：644（rw-r--r--）
```

H1で`chmod +x`をした人は、`hello.sh`の権限が`755`と表示されます。`ls -l`の表示と比べてみましょう。

**確認：** `check.py`で3/3になれば成功です。

## Claudeと答え合わせしよう

```text
B01-OS-003-Q2
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - 権限は「読み（r）・書き（w）・実行（x）」を「持ち主・グループ・その他」ごとに決める
    - 実行権限がないファイルは、プログラムとして動かせない
    - 管理者（root）の権限は強力なので、必要なときだけ`sudo`で使う

## 片付け

権限を元に戻します。

```bash
chmod -x scripts/hello.sh
```

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `ls -l`の表示に`@`が付いている | macOSの追加情報の印。権限の読み方は同じ |
| `chmod`しても動かない | ファイル名とパスが合っているか。`./`を付けたか |

!!! warning "注意"

    「とりあえず全部の権限を付ける」（`chmod 777`など）はやめましょう。誰でも書き換えられるようになり、危険です。必要な権限だけを付けるのが原則です（11章「最小権限」）。

!!! next "次のレベル"

    中級では、ユーザーやグループの作成、数字で権限を表す方法（`755`など）を学びます。
