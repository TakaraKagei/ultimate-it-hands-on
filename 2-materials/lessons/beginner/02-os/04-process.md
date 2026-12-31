---
id: B01-OS-004
title: プロセス・環境変数・ログ
level: 初級
area: OS・Linux
required: true
time_min: 65
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
---

# プロセス・環境変数・ログ

## このページでできるようになること

- プロセスが何か説明できる
- 環境変数を設定して使える
- ログが何のためにあるか説明でき、ログから問題を探せる
- パッケージマネージャーの役割を説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `02-os/04-process/proc.py` | 自分で作る（`B01-OS-004-H2`） |
| `02-os/sandbox/` | 練習用のフォルダ（ファイルやフォルダの操作に使う） |

## まずイメージをつかもう

レシピ本（プログラム）は、本棚にあるだけでは料理になりません。料理人が実際に作り始めて、はじめて料理が進みます。

コンピュータでは、ストレージにあるプログラムを動かし始めたもの（実行中のプログラム）を**プロセス**と呼びます。同じプログラムを2つ起動すれば、プロセスも2つになります。

```mermaid
flowchart LR
  P["プログラム<br>ストレージ上のファイル"] -- "起動" --> R1["プロセス1<br>実行中"]
  P -- "もう1回起動" --> R2["プロセス2<br>実行中"]
```

## 仕組みを知ろう

### プロセス

OSは、プロセスごとに番号（**PID**）を付けて管理します。動かなくなったプロセスは、PIDを指定して止められます。

### 環境変数

**環境変数**は、OSやシェルが覚えている「名前と値」の組です。プログラムは環境変数を読んで、動き方を変えられます。

| 環境変数 | 意味 |
|---|---|
| `HOME` | ホームディレクトリの場所 |
| `USER` | 今のユーザー名 |
| `PATH` | コマンドを探す場所の一覧 |

### ログ

**ログ**は、プログラムが「いつ・何をしたか・何が起きたか」を書き残した記録です。問題が起きたとき、まずログを見て原因を探します。

### パッケージマネージャー

ソフトウェアのインストール・更新・削除をまとめて行う道具を**パッケージマネージャー**と呼びます。Ubuntuでは`apt`、macOSでは`brew`（Homebrew）、Pythonでは`pip`がよく使われます。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>プロセス（Process） | 実行中のプログラム |
| <span class="term-star">★</span>環境変数 | OSやシェルが覚えている名前と値の組 |
| <span class="term-star">★</span>ログ（Log） | プログラムが残す、出来事の記録 |
| <span class="term-star">★</span>パッケージマネージャー | ソフトウェアのインストールなどをまとめて行う道具 |
| ☆スレッド（Thread） | 1つのプロセスの中で、同時に進む作業の流れ |

## やってみよう　`B01-OS-004-H1`

### STEP 1：プロセスを見る・止める

```bash title="一般形"
sleep 秒数        # 秒数だけ、何もしないで待つ
コマンド &        # 裏で動かして、すぐ次のコマンドを打てるようにする
ps                # 動いているプロセスを一覧表示する
kill PIDか%番号   # プロセスを止める（%1 は、裏で動かした1つ目の作業）
```

```bash
sleep 100 &
ps
```

`sleep 100`は「100秒何もしないで待つ」コマンドです。最後の`&`は、裏で動かして、すぐ次のコマンドを打てるようにする印です。

**確認：** 一覧に`sleep 100`の行があれば成功です。左の数字がPIDです。

次のコマンドで止めます。`%1`は「裏で動かした1つ目の作業」という意味です。

```bash
kill %1
ps
```

**確認：** `sleep 100`の行が消えていれば成功です。

### STEP 2：環境変数を使う

```bash title="一般形"
export 名前=値   # 環境変数を作る（= の前後に空白を入れない）
echo $名前       # 環境変数の中身を表示する
```

```bash
echo $HOME
export GREETING=hello
echo $GREETING
```

`$`を付けると、環境変数の値を取り出せます。`export`で新しい環境変数を作ります。

**確認：** ホームディレクトリの場所と、`hello`が表示されれば成功です。

!!! question "考えてみよう　`B01-OS-004-Q1`"

    ターミナルを閉じて開き直してから`echo $GREETING`を打つと、何が表示されると思いますか。理由も考えてください。（予想したら、実際に試してみましょう）

### STEP 3：ログから問題を探す　`B01-OS-004-R1`

```bash title="一般形"
grep 言葉 ファイル名   # ファイルの中から、その言葉を含む行だけを取り出す
```

```bash
cd ~/ultimate-it-hands-on/1-workspace/02-os/sandbox
cat logs/app.log
grep ERROR logs/app.log
```

`grep`は、ファイルの中から指定した言葉を含む行だけを取り出すコマンドです。

**確認：** 次の1行が表示されれば成功です。

```text
2026-12-21 09:10:02 ERROR データベースに接続できません: connection refused
```

!!! question "調べてみよう　`B01-OS-004-R1`"

    `logs/app.log`全体を読んで、答えてください。

    1. 何時何分に、どんな問題が起きましたか。
    2. その問題は、そのあとどうなりましたか。
    3. ERRORのほかに、気にしておいたほうがよい行はありますか。

## H2で使う書き方を小さく試そう

**これから何をするか：** H2では、`proc.py`に次の2つの関数を書きます。

- `start_and_stop()`：Pythonの中から子プロセスを起動し、動いていることを確かめてから、止めて、終わるのを待つ
- `count_levels(path)`：ログファイルを1行ずつ読み、`INFO`・`WARN`・`ERROR`がそれぞれ何行あるかを数える

そのために必要な書き方を、先に対話モードで試します。

| 試すこと | 設計のどこで使うか |
|---|---|
| 待つ | `start_and_stop`で、子プロセスが動き出すまで少し待つ |
| 子プロセスを起動して、止める | `start_and_stop`で、起動し、動いているか調べ、止めて待つ（TODO 1） |
| 辞書 | `count_levels`で、レベルの名前ごとに数を数える（TODO 2） |
| ファイルを1行ずつ読む | `count_levels`で、ログを1行ずつ読み、空白で分けてレベルを取り出す |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

### 待つ

**目的：** 子プロセスを起動した直後は、まだ動き出していないことがあります。少し待ってから調べるための書き方を試します。

`time`モジュールの`time.sleep(秒)`は、その秒数だけ何もせずに待ちます。`0.5`のように、小数も書けます。

```pycon
>>> import time
>>> time.sleep(0.5)
```

### 子プロセスを起動して、止める

**目的：** `start_and_stop`は、子プロセスを起動し、動いていることを確かめ、止めて、終わるのを待ちます（TODO 1）。その4つの操作を、順に試します。

02章01の`subprocess.run`は、子プロセスが終わるまで待ちました。`subprocess.Popen(リスト)`は、子プロセスを起動したら**待たずに**すぐ戻ってきます。そのあいだに、親は別のことができます。

| 書き方 | 意味 |
|---|---|
| `child = subprocess.Popen(リスト)` | 子プロセスを起動して、すぐ戻る |
| `child.pid` | 子プロセスのPID（プロセスの番号） |
| `child.poll()` | まだ動いていれば`None`、終わっていれば終了コードを返す |
| `child.terminate()` | 子プロセスに「終わって」と知らせる（SIGTERMを送る） |
| `child.wait()` | 子プロセスが終わるまで待ち、終了コードを返す |

`None`は「何もない」ことを表す値でした。ある値が`None`かどうかは、`値 is None`で調べます。

```pycon
>>> import subprocess
>>> child = subprocess.Popen(["sleep", "10"])
>>> child.poll()
>>> child.poll() is None
True
```

`child.poll()`は、何も表示されませんでした。まだ動いているので`None`が返り、対話モードは`None`を表示しないからです。`is None`で確かめると`True`になります。

次に、動いている子プロセスを止めて、終わるのを待ちます。

```pycon
>>> child.terminate()
>>> child.wait()
-15
>>> child.poll() is None
False
```

`sleep 10`は10秒待つだけのコマンドです。止めたので、10秒たたずに終わりました。`-15`は「15番のシグナル（SIGTERM）で止められた」という意味です。

`sys`モジュールの`sys.executable`には、今動いているPythonの場所が入っています。H2では、`sleep`の代わりに、このPythonで「10秒待つプログラム」を子プロセスとして起動します（Windowsにも対応できるようにするため）。

```pycon
>>> import sys
>>> sys.executable
'/Users/you/ultimate-it-hands-on/.venv/bin/python'
```

### 辞書：名前で値を引く

**目的：** `count_levels`は、`{"INFO": 3, "WARN": 1}`のように、レベルの名前ごとに行の数を数えます。名前で値を入れたり取り出したりできる「辞書」と、まだない名前から数え始める書き方を試します（TODO 2）。

`{}`は**辞書**です。リストは番号で要素を取り出しましたが、辞書は**キー**（名前）で値を取り出します。`辞書[キー] = 値`で、値を入れたり書きかえたりします。

```pycon
>>> counts = {}
>>> counts["INFO"] = 1
>>> counts["WARN"] = 1
>>> counts
{'INFO': 1, 'WARN': 1}
>>> counts["INFO"]
1
>>> counts["INFO"] = counts["INFO"] + 1
>>> counts
{'INFO': 2, 'WARN': 1}
```

まだないキーを`辞書[キー]`で取り出そうとすると、エラーになります。`辞書.get(キー, 0)`と書くと、キーがなければ`0`を返します。数えるときに便利です。

```pycon
>>> counts.get("ERROR", 0)
0
>>> counts.get("INFO", 0)
2
>>> counts["ERROR"] = counts.get("ERROR", 0) + 1
>>> counts
{'INFO': 2, 'WARN': 1, 'ERROR': 1}
```

### ファイルを1行ずつ読む

**目的：** `count_levels`は、ログファイルを開いて1行ずつ読み、空白で分けて3つ目のレベルを取り出します。ファイルの開き方と、1行ずつの読み方を試します。

```python title="一般形"
with open(パス, encoding="utf-8") as 変数:
    開いたファイル（変数）を使う処理
# ここに来たら、ファイルは自動で閉じている
```

`open(パス, encoding="utf-8")`は、ファイルを開きます。`with 〜 as f:`と書くと、開いたファイルが`f`に入り、字下げしたところが終わったら、自動でファイルを閉じてくれます。開いたファイルを`for`で回すと、1行ずつ取り出せます。

```pycon
>>> with open("02-os/sandbox/logs/app.log", encoding="utf-8") as f:
...     for line in f:
...         print(line.split())
...
['2026-12-21', '09:00:01', 'INFO', 'アプリを起動しました']
['2026-12-21', '09:00:02', 'INFO', '設定ファイルを読み込みました']
['2026-12-21', '09:05:13', 'INFO', 'ユーザー', 'yamada', 'がログインしました']
['2026-12-21', '09:07:45', 'WARN', 'ディスクの空きが少なくなっています（残り', '15%）']
['2026-12-21', '09:10:02', 'ERROR', 'データベースに接続できません:', 'connection', 'refused']
['2026-12-21', '09:10:05', 'INFO', 'データベースへの接続を再試行します']
['2026-12-21', '09:10:06', 'INFO', 'データベースに接続しました']
```

```python title="一般形"
値 < 値   # 左が右より小さいか
```

`split()`で空白ごとに分けると、`[日付, 時刻, レベル, メッセージ…]`になります（メッセージに空白があれば、さらに分かれます）。3つ目（番号は2）がレベルです。`<`は「より小さい」なので、`len(parts) < 3`は「3つに分けられなかった行（空の行など）」を表します。

```pycon
>>> len("".split()) < 3
True
>>> len("2026-12-21 09:00:01 INFO 起動".split()) < 3
False
```

試し終わったら、`exit()`で対話モードを終わります。

## プロセスとログをコードで扱おう　`B01-OS-004-H2`

H1では`ps`や`kill`で、プロセスを外から見て止めました。今度は、プログラムの中から子プロセスを起動して止めます。あわせて、`grep`でしたログの調査を、自分のコードで集計します。

`start_and_stop`の中では、親と子のプロセスが次のようにやり取りします。

```mermaid
sequenceDiagram
  participant P as proc.py（親）
  participant C as 子プロセス（10秒待つ）
  P->>C: Popen で起動する
  P->>C: poll() で確かめる（None なら動いている）
  P->>C: terminate()「終わって」と知らせる
  P->>C: wait() で終わるのを待つ
  C-->>P: 終わる（returncode が決まる）
```

`count_levels`は、ログを1行ずつ空白で区切り、3つ目をレベルとして数えます。

```mermaid
flowchart TD
  L["2026-12-21 09:00:01 INFO アプリを起動しました"] -->|"split()"| P["2026-12-21 ／ 09:00:01 ／ INFO ／ アプリを…"]
  P -->|"parts[2]"| V["INFO"]
  V --> C["counts<br>INFO の数を1増やす"]
```

**作るファイル：** `02-os/04-process/proc.py`（作業フォルダ`1-workspace`の中）

2つのSTEPに分けて進めます。まずプロセスを起動して止め、次にログを数えます。

### STEP 1：子プロセスを起動して止める（start_and_stop）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 02-os/04-process
touch 02-os/04-process/proc.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分（TODO 1）は、上で試した書き方を思い出して、自分で書きます。

```python title="02-os/04-process/proc.py（STEP 1）"
"""プロセスを起動して止める、ログを数える。"""
import subprocess
import sys
import time


def start_and_stop():
    """子プロセスを起動し、動いていることを確かめてから止める。(PID, 動いていたか, 終了コード) を返す。"""
    # 10秒待つだけの Python のプログラムを、子プロセスとして起動する
    child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(10)"])
    time.sleep(0.5)
    running = child.poll() is None       # poll() が None なら、まだ動いている
    print(f"子プロセスを起動しました。PID={child.pid}、動いている={running}")
    # TODO 1: 子プロセスに「終わって」と知らせて（terminate）、終わるのを待とう（wait）
    ...
    print(f"子プロセスを止めました。終了コード={child.returncode}")
    return child.pid, running, child.returncode


if __name__ == "__main__":
    start_and_stop()
```

`[sys.executable, "-c", "import time; time.sleep(10)"]`で起動するのは、ターミナルで次のコマンドを打ったときと同じプログラムです。

```bash
python -c "import time; time.sleep(10)"
```

`-c`は「後ろの文字列を、Pythonのプログラムとして実行する」という指定です。

TODO 1のヒント：`child.terminate()`と`child.wait()`の2行です。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 02-os/04-process/proc.py
```

```text
子プロセスを起動しました。PID=83600、動いている=True
子プロセスを止めました。終了コード=-15
```

PIDは毎回変わります。10秒待たずに、すぐ終われば、STEP 1は完成です。

### STEP 2：ログのレベルを数える（count_levels）

`start_and_stop`の下に`count_levels`を書き足し、`if __name__ == "__main__":`の中に1行書き足します。ファイルの後半は次のとおりです。

```python title="02-os/04-process/proc.py（STEP 2・後半）"
def start_and_stop():
    # （STEP 1で書いたまま）


def count_levels(path):
    """ログファイルを読み、レベル（INFO, WARN, ERROR）ごとの行数を辞書で返す。"""
    counts = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) < 3:
                continue
            level = parts[2]             # 「日付 時刻 レベル メッセージ」の3つ目
            # TODO 2: counts[level] を1増やそう（まだなければ 0 から）
            counts[level] = ...
    return counts


if __name__ == "__main__":
    start_and_stop()
    print(count_levels("02-os/sandbox/logs/app.log"))
```

TODO 2のヒント：上で試した`counts.get(キー, 0) + 1`の形です。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-OS-004-H2
python 02-os/04-process/proc.py
```

```text
子プロセスを起動しました。PID=83600、動いている=True
子プロセスを止めました。終了コード=-15
{'INFO': 5, 'WARN': 1, 'ERROR': 1}
```

終了コードの`-15`は「15番のシグナル（SIGTERM）で止められた」という意味です。`kill`コマンドが、何も指定しないときに送るのも、このSIGTERMです。

**確認：** `check.py`で2/2になれば成功です。

## Claudeと答え合わせしよう

```text
B01-OS-004-R1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - プロセスは実行中のプログラム。OSはPIDで管理する
    - 環境変数は名前と値の組。`export`で作り、`$名前`で使う
    - 問題が起きたら、まずログを見る。`grep`で必要な行を探せる

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `kill %1`で`no such job` | 同じターミナルで`sleep 100 &`を実行したか |
| `grep`で何も表示されない | 大文字・小文字が合っているか（`ERROR`） |

!!! next "次のレベル"

    中級では、サービスとして常に動くプロセスの管理（systemd）や、システム全体のログの見方を学びます。
