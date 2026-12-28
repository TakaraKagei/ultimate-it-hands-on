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

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `02-os/03-permissions/perm.py` | 自分で作る（`B01-OS-003-H2`） |
| `02-os/sandbox/` | 練習用のフォルダ（ファイルやフォルダの操作に使う） |

## まずイメージをつかもう

学校の教室には、「生徒は入れるが、職員室には先生しか入れない」というルールがあります。

コンピュータも同じで、1台を何人もの**ユーザー**が使います。ファイルごとに「誰が・何をしてよいか」という**権限**を決めて、大事なファイルを守っています。

```mermaid
flowchart LR
  O["持ち主"] -->|"読む・書く・実行"| F["hello.sh<br>rwxr-xr-x"]
  G["グループの人"] -->|"読む・実行"| F
  T["その他の人"] -->|"読む・実行"| F
```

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
cd ~/ultimate-it-hands-on/1-workspace/02-os/sandbox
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

`755`を1けたずつ分けて、ビットに直すと、次のようになります。

```mermaid
flowchart TD
  N["755"] --> O["持ち主：7"]
  N --> G["グループ：5"]
  N --> T["その他：5"]
  O --> O2["4＋2＋1<br>rwx"]
  G --> G2["4＋0＋1<br>r-x"]
  T --> T2["4＋0＋1<br>r-x"]
```

**作るファイル：** `02-os/03-permissions/perm.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 02-os/03-permissions
touch 02-os/03-permissions/perm.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="02-os/03-permissions/perm.py"
"""権限の数字（755など）と記号（rwxr-xr-xなど）を変換するプログラム。

権限の数字の1けたは、3つのビット（4=r, 2=w, 1=x）の足し算です。
  7 = 4+2+1 = rwx,  5 = 4+0+1 = r-x,  4 = 4+0+0 = r--
"""
import os
import stat


def digit_to_symbol(d):
    """数字1けた（0〜7）を、3文字の記号にする。例：5 → "r-x" """
    # TODO 1: d に 4 のビットが入っていれば "r"、なければ "-"。2 なら "w"、1 なら "x"。
    #         ビットが入っているかは、d & 4 が 0 でないかで調べる
    return ...


def to_symbolic(octal):
    """"755" のような3けたの文字列を、"rwxr-xr-x" にする。"""
    return "".join(digit_to_symbol(int(ch)) for ch in octal)


def to_octal(symbolic):
    """"rw-r--r--" のような9文字を、"644" にする。"""
    result = ""
    for i in range(0, 9, 3):
        part = symbolic[i:i + 3]          # 3文字ずつ（持ち主・グループ・その他）
        # TODO 2: r なら4、w なら2、x なら1 を足して、1けたの数にしよう
        d = ...
        result += str(d)
    return result


def mode_of(path):
    """実際のファイルの権限を "644" のような文字列で返す（完成済み）。"""
    return format(stat.S_IMODE(os.stat(path).st_mode), "03o")


if __name__ == "__main__":
    for octal in ["755", "644", "600", "777"]:
        print(f"{octal} → {to_symbolic(octal)} → {to_octal(to_symbolic(octal))}")
    print()
    path = "02-os/sandbox/scripts/hello.sh"
    print(f"{path} の権限：{mode_of(path)}（{to_symbolic(mode_of(path))}）")
```

骨組みの`...`の部分を、自分で書きます。

- TODO 1：`digit_to_symbol`　`d & 4`（ビットのAND）で、`r`が入っているかを調べる
- TODO 2：`to_octal`　`r`・`w`・`x`を4・2・1にして足す

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-OS-003-H2
python 02-os/03-permissions/perm.py
```

```text
755 → rwxr-xr-x → 755
644 → rw-r--r-- → 644
600 → rw------- → 600
777 → rwxrwxrwx → 777

02-os/sandbox/scripts/hello.sh の権限：644（rw-r--r--）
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

権限を元に戻します。H2で作業フォルダに移動しているので、先に`sandbox`へ移動します。

```bash
cd ~/ultimate-it-hands-on/1-workspace/02-os/sandbox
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

    中級では、ユーザーやグループの作成や、ファイルの持ち主を変える方法を学びます。
