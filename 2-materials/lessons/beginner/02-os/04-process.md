---
id: B01-OS-004
title: プロセス・環境変数・ログ
level: 初級
area: OS・Linux
required: true
time_min: 45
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

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 02-os/04-process
touch 02-os/04-process/proc.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="02-os/04-process/proc.py"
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

骨組みの`...`の部分を、自分で書きます。

- TODO 1：`start_and_stop`　子プロセスに終わるよう知らせて（`terminate`）、終わるのを待つ（`wait`）
- TODO 2：`count_levels`　ログのレベルごとに行数を数える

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

PIDは毎回変わります。終了コードの`-15`は「15番のシグナル（SIGTERM）で止められた」という意味です。`kill`コマンドが、何も指定しないときに送るのも、このSIGTERMです。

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
