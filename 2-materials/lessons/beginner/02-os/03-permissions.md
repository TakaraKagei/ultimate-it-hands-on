---
id: B01-OS-003
title: 権限とユーザー
level: 初級
area: OS・Linux
required: true
time_min: 65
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

```bash title="一般形"
./ファイル名            # 今いる場所にあるファイルを、プログラムとして実行する
./フォルダ/ファイル名
```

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

```bash title="一般形"
chmod +x ファイル名   # 実行権限（x）を付ける（-x なら外す）
ls -l [フォルダ]      # 権限なども含めて、くわしく一覧表示する
```

```bash
chmod +x scripts/hello.sh
ls -l scripts
./scripts/hello.sh
```

`chmod +x`は「実行権限（`x`）を付ける」という意味です。

**確認：** 権限が`-rwxr-xr-x`に変わり、`こんにちは、あなたの名前 さん！`と表示されれば成功です。

## H2で使う書き方を小さく試そう

**これから何をするか：** H2では、`perm.py`に、権限の数字（`755`）と記号（`rwxr-xr-x`）を行き来する関数を書きます。

- `digit_to_symbol(d)`：1けたの数字（0〜7）を、`r`・`w`・`x`の3文字にする。4・2・1のビットが入っているかで決まる
- `to_symbolic(octal)`：`0o755`のような数を、3けた分の記号`rwxr-xr-x`にする
- `to_octal(symbolic)`：逆に、記号を3文字ずつ見て、数に戻す
- `mode_of(path)`：本物のファイルの権限を調べる

そのために必要な書き方を、先に対話モードで試します。

| 試すこと | 設計のどこで使うか |
|---|---|
| ビットのAND（&） | `digit_to_symbol`で、4（`r`）・2（`w`）・1（`x`）のビットが入っているかを調べる（TODO 1） |
| 番号を一定の間隔で作る | `to_octal`で、記号の0・3・6文字目から、3文字ずつ見ていく |
| スライス | `to_octal`で、記号から3文字ずつ切り出す。1文字ずつ`r`・`w`・`x`かを調べる（TODO 2） |
| 8進数で表す | `0o755`のように権限の数を書き、`755`の形で表示する |
| ファイルの権限を調べる | `mode_of`で、ファイルの本物の権限を取り出す |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

### ビットのAND（&）

**目的：** 権限の数字の1けたは、`r`（4）・`w`（2）・`x`（1）の足し算です。たとえば5は4＋1で`r-x`です。ある数に4のビットが入っているかを調べる書き方を試します。`digit_to_symbol`では、これで`r`・`w`・`x`か`-`かを決めます。

```python title="一般形"
整数 & 整数   # ビットのAND（両方が1のビットだけを1にする）
```

`a & b`は、2つの数を2進数で並べて、**両方が1のビットだけを1にした数**を返します（ビットのAND）。`5`は2進数で`101`、`4`は`100`なので、`5 & 4`は`100`（＝4）になります。`5 & 2`は、重なるビットがないので0です。

```pycon
>>> bin(5)
'0b101'
>>> 5 & 4
4
>>> 5 & 2
0
>>> 5 & 1
1
```

数の`0`は、`if`の条件では「成り立たない」として扱われます。0以外の数は「成り立つ」です。そのため`if d & 4:`は、「`d`に4のビットが入っていれば」という意味になります。

```pycon
>>> d = 5
>>> if d & 4:
...     print("r が入っている")
...
r が入っている
>>> if d & 2:
...     print("w が入っている")
...
```

### 番号を一定の間隔で作る

**目的：** 記号`rwxr-xr-x`は、持ち主・グループ・ほかの人の3文字ずつに分かれています。その区切りの位置0・3・6を、`for`で順に作る書き方を試します。

```python title="一般形"
range(始まり, 終わり, 間隔)   # 始まりから、終わりの手前まで、間隔ごとの数
list(並び)                    # 並びをリストにする
```

`range(始まり, 終わり, 間隔)`は、始まりから終わりの**手前まで**、間隔ごとの数を作ります。`for`と組み合わせて使います。中身を見るときは`list(...)`でリストにします。

```pycon
>>> list(range(0, 9, 3))
[0, 3, 6]
>>> for i in range(0, 9, 3):
...     print(i)
...
0
3
6
```

### 文字列の一部を切り出す（スライス）

**目的：** `to_octal`は、記号から3文字ずつ（`rwx`・`r-x`・`r-x`）を切り出し、その中の1文字ずつが`r`・`w`・`x`かを調べます。そのための、番号で取り出す・切り出す書き方を試します。

文字列も、リストと同じように番号で1文字を取り出せます。`文字列[a:b]`と書くと、a番目から**b番目の手前まで**を切り出せます。これを**スライス**といいます。

```pycon
>>> s = "rw-r--r--"
>>> s[0]
'r'
>>> s[1]
'w'
>>> s[0:3]
'rw-'
>>> s[3:6]
'r--'
>>> i = 6
>>> s[i:i + 3]
'r--'
```

### 8進数で表す

**目的：** 権限の`755`は8進数です。Pythonで8進数の数を書く書き方と、計算した数を`755`の形で表示する書き方を試します。

権限の数字`755`は、8進数（0〜7の8種類で数を表す書き方）です。Pythonでは`0o`で始めると8進数として書けます。

f文字列の中で`{数:03o}`と書くと、3けたの8進数で表示します（`o`は8進数、`03`は3けたにそろえて前を0で埋める）。

```pycon
>>> 0o755
493
>>> f"{493:03o}"
'755'
>>> f"{0o644:03o}"
'644'
```

### ファイルの権限を調べる

**目的：** `mode_of`は、本物のファイルの権限を調べて返します。ファイルの情報から、権限の部分だけを取り出す書き方を試します。

`os.stat(パス)`は、ファイルの情報（大きさ・更新した時刻・権限など）を返します。その`.st_mode`には、ファイルの種類と権限が1つの数として入っています。`stat`モジュールの`stat.S_IMODE(数)`で、そこから権限の部分だけを取り出せます。

```pycon
>>> import os
>>> import stat
>>> mode = stat.S_IMODE(os.stat("02-os/sandbox/school/README.md").st_mode)
>>> f"{mode:03o}"
'644'
```

試し終わったら、`exit()`で対話モードを終わります。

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

2つのSTEPに分けて進めます。まず数字を記号にし、次に記号を数字に戻します。

### STEP 1：数字を記号にする（digit_to_symbol、to_symbolic）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 02-os/03-permissions
touch 02-os/03-permissions/perm.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分（TODO 1）は、すぐ上の`r`の書き方をまねて、自分で書きます。

```python title="02-os/03-permissions/perm.py（STEP 1）"
"""権限の数字（755など）と記号（rwxr-xr-xなど）を変換するプログラム。

権限の数字の1けたは、3つのビット（4=r, 2=w, 1=x）の足し算です。
  7 = 4+2+1 = rwx,  5 = 4+0+1 = r-x,  4 = 4+0+0 = r--
"""
import os
import stat


def digit_to_symbol(d):
    """数字1けた（0〜7）を、3文字の記号にする。例：5 → "r-x" """
    result = ""
    if d & 4:
        result += "r"
    else:
        result += "-"
    # TODO 1: 同じように、2 のビットが入っていれば "w"、1 のビットが入っていれば "x" を足そう
    ...
    return result


def to_symbolic(octal):
    """"755" のような3けたの文字列を、"rwxr-xr-x" にする。"""
    result = ""
    for ch in octal:
        result += digit_to_symbol(int(ch))
    return result


if __name__ == "__main__":
    for octal in ["755", "644", "600", "777"]:
        print(octal, "→", to_symbolic(octal))
```

文字列にも`+=`が使えます。`result += "r"`は、`result`の後ろに`"r"`をつなげます。`to_symbolic`は、`"755"`を1文字ずつ取り出し、`int(ch)`で数にしてから`digit_to_symbol`で記号にして、つなげています。

TODO 1のヒント：`if d & 4:`から`result += "-"`までの4行を、`2`と`"w"`、`1`と`"x"`に変えて、2回書きます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 02-os/03-permissions/perm.py
```

```text
755 → rwxr-xr-x
644 → rw-r--r--
600 → rw-------
777 → rwxrwxrwx
```

4行とも同じになれば、STEP 1は完成です。

### STEP 2：記号を数字に戻す（to_octal）

`to_symbolic`の下に`to_octal`と`mode_of`を書き足し、`if __name__ == "__main__":`の中を書きかえます。ファイルの後半は次のとおりです。

```python title="02-os/03-permissions/perm.py（STEP 2・後半）"
def to_symbolic(octal):
    # （STEP 1で書いたまま）


def to_octal(symbolic):
    """"rw-r--r--" のような9文字を、"644" にする。"""
    result = ""
    for i in range(0, 9, 3):
        part = symbolic[i:i + 3]          # 3文字ずつ（持ち主・グループ・その他）
        d = 0
        # TODO 2: part[0] が "r" なら4、part[1] が "w" なら2、part[2] が "x" なら1 を、d に足そう
        ...
        result += str(d)
    return result


def mode_of(path):
    """実際のファイルの権限を "644" のような文字列で返す（完成済み）。"""
    mode = stat.S_IMODE(os.stat(path).st_mode)
    return f"{mode:03o}"


if __name__ == "__main__":
    for octal in ["755", "644", "600", "777"]:
        print(f"{octal} → {to_symbolic(octal)} → {to_octal(to_symbolic(octal))}")
    print()
    path = "02-os/sandbox/scripts/hello.sh"
    print(f"{path} の権限：{mode_of(path)}（{to_symbolic(mode_of(path))}）")
```

`to_octal`は、`i`を0・3・6と変えながら、記号を3文字ずつ切り出します。`mode_of`は、上で試した`os.stat`と`stat.S_IMODE`で、本物のファイルの権限を調べます。

TODO 2のヒント：`if part[0] == "r":`の中で`d += 4`。同じ形の`if`を3つ並べます（`else`はいりません）。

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
