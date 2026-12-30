---
id: B01-DEVOPS-004
title: 第3部 確認問題
level: 初級
area: DevOps・CI/CD・IaC
required: true
time_min: 65
cost: 無料
env: [ブラウザ]
checked: 2026-12-21
---

# 第3部 確認問題

第3部「動かす・届ける」（08 仮想化・コンテナ・09 クラウド・10 DevOps）のまとめです。

## ここまでで、できるようになったこと

- 仮想マシンとコンテナの違いを説明でき、Dockerfileを書ける
- クラウドのサービスを分類でき、費用と責任の注意点を説明できる
- GitHub Actionsでテストを自動化し、Terraformの設定ファイルを読める

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `10-devops/04-review/pipeline.py` | 自分で作る（`B01-DEVOPS-004-H1`） |
| `10-devops/01-cicd/app/` | テストされる小さなアプリ |

!!! mydiagram "今回の構成図"

    10章の最初に描いた自分の構成図（`10-devops/01-cicd/architecture.drawio`）を開いて、横に置こう。

    - この確認問題では、図の「合格したら届ける」と「問題が起きたら前の版に戻す」を、小さく作ります
    - 図に、前の版（releases/v1）に戻す道を描き足そう

## 第3部をつなげよう　`B01-DEVOPS-004-H1`

第3部のまとめとして、**テストに合格したときだけ、アプリをリリースする**小さなパイプラインを作ります。GitHub Actionsやクラウドのデプロイがしていることの、いちばん小さな形です。

```mermaid
flowchart LR
  A["チェック<br>文法・テスト"] -- "すべて合格" --> B["リリース<br>releases/v1, v2, …"]
  A -- "1つでも失敗" --> C["止める<br>リリースしない"]
  B --> D["current.txt<br>今の版を書く"]
```

リリースする版は`releases/v1`、`releases/v2`のように残し、`current.txt`に「今どの版か」を書きます。古い版を残しておけば、問題が起きたときに`current.txt`を前の版に戻すだけで、元に戻せます（**ロールバック**）。

```mermaid
flowchart LR
  C["current.txt<br>v2"] --> V2["releases/v2<br>今の版"]
  C -.->|"問題が起きたら<br>v1 に書き換えるだけ"| V1["releases/v1<br>前の版"]
```

### 設計で使う書き方を小さく試そう

`release`で使う、フォルダをまるごとコピーする書き方を、対話モードで試しておきます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

`shutil`モジュールの`shutil.copytree(元のフォルダ, コピー先)`は、フォルダを中身ごとコピーします（`cp -r`と同じ）。`ignore=shutil.ignore_patterns("名前")`を付けると、その名前のファイルやフォルダはコピーしません。ここでは、Pythonが自動で作る`__pycache__`フォルダを除いています。`パス.is_dir()`は、フォルダなら`True`を返します。

```pycon
>>> import shutil
>>> from pathlib import Path
>>> Path("try-app/__pycache__").mkdir(parents=True, exist_ok=True)
>>> Path("try-app/calc.py").write_text("print(1)", encoding="utf-8")
8
>>> sorted(p.name for p in Path("try-app").iterdir())
['__pycache__', 'calc.py']
>>> shutil.copytree(Path("try-app"), Path("try-releases") / "v1", ignore=shutil.ignore_patterns("__pycache__"))
PosixPath('try-releases/v1')
>>> sorted(p.name for p in Path("try-releases/v1").iterdir())
['calc.py']
>>> Path("try-releases/v1").is_dir()
True
>>> numbers = [int(p.name[1:]) for p in Path("try-releases").iterdir() if p.is_dir() and p.name.startswith("v")]
>>> numbers
[1]
```

まず、練習用のフォルダ`try-app`を作り、中に`calc.py`と`__pycache__`を用意してから、コピーしています。`copytree`は、コピー先のパスを返します。`try-releases`のように、途中のフォルダがなくても作ってくれます。

試し終わったら、`exit()`で対話モードを終わり、`rm -r try-app try-releases`で練習用のフォルダを消しておきます。

`print(..., flush=True)`は、表示をためずに、すぐ画面に出す指定です。このあと`subprocess.run`で動かすコマンドの表示と、順番が入れかわらないようにしています。`sys.exit(1)`は、終了コード1でプログラムを終わります（終了コードは02章01）。0以外は「失敗」の印なので、GitHub Actionsなどは、ここで失敗したと分かります。

### 書いてみよう

**作るファイル：** `10-devops/04-review/pipeline.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 10-devops/04-review
touch 10-devops/04-review/pipeline.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:10-devops/04-review/pipeline.py -->
**`10-devops/04-review/pipeline.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="10-devops/04-review/pipeline.py（ファイル全体の形）"
"""第3部のまとめ：テストに合格したときだけ、アプリをリリース（配布用のフォルダへコピー）するパイプライン。"""
import shutil
import subprocess
import sys
from pathlib import Path

APP = Path("10-devops/01-cicd/app")              # リリースするアプリ（DEVOPS-001 で使ったもの）
RELEASES = Path("10-devops/04-review/releases")  # リリース先


def run_checks(commands):
    """コマンドを順に実行する。すべて成功なら True。1つでも失敗したら、そこで止めて False。"""
    ...  # 自分で書く


def next_version(releases):
    """次の版の名前（v1, v2, …）を返す。"""
    ...  # 自分で書く


def release(app, releases):
    """app を releases/<次の版> にコピーし、current.txt に版の名前を書く。版の名前を返す。"""
    ...  # 自分で書く


if __name__ == "__main__":
    checks = [
        [sys.executable, "-m", "py_compile", str(APP / "calc.py")],
        [sys.executable, "-m", "pytest", "-q", str(APP)],
    ]
    if run_checks(checks):
        version = release(APP, RELEASES)
        print(f"✅ すべてのチェックに合格したので、{version} をリリースしました")
    else:
        print("❌ チェックに失敗したので、リリースしませんでした")
        sys.exit(1)
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""第3部のまとめ：テストに合格したときだけ、アプリをリリース（配布用のフォルダへコピー）するパイプライン。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `run_checks(commands)` | コマンドを順に実行する。すべて成功なら True。1つでも失敗したら、そこで止めて False。 |
    | `next_version(releases)` | 次の版の名前（`v1, v2`, …）を返す。 |
    | `release(app, releases)` | `app` を `releases/<次の版>` にコピーし、`current.txt` に版の名前を書く。版の名前を返す。 |

5. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `run_checks`：コマンドを1つずつ取り出し、実行する前に `print(f"▶ {' '.join(command)}", flush=True)` で何を実行するかを表示する
- `run_checks`：`subprocess.run(command)` で実行し、終了コード（`returncode`）が 0 でなければ False を返す
- `next_version`：まず `releases.mkdir(parents=True, exist_ok=True)` でフォルダを用意する。中にある `v1`・`v2` のようなフォルダの名前から、先頭の `v` を除いて整数にする（`int(p.name[1:])`）
- `next_version`：今ある番号の最大＋1（何もなければ1）を使って、`"v3"` のような名前を返す。ヒント：リストが空かどうかは `if not numbers:` で調べられる。空でなければ `max(numbers)` が最大の番号
- `release`：`shutil.copytree` で `app` を `releases / version` にコピーし、`releases / "current.txt"` に `version` を書き込む
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-DEVOPS-004-H1
python 10-devops/04-review/pipeline.py
```

```text
▶ （Pythonのパス） -m py_compile 10-devops/01-cicd/app/calc.py
▶ （Pythonのパス） -m pytest -q 10-devops/01-cicd/app
...                                                                      [100%]
3 passed in 0.00s
✅ すべてのチェックに合格したので、v1 をリリースしました
```

もう一度実行すると`v2`ができます。次に、`10-devops/01-cicd/app/calc.py`をわざと壊して（たとえば`+`を`-`に変える）実行し、リリースされないことを確かめます。確かめたら、元に戻しましょう。

**確認：** `check.py`で3/3になり、テストが失敗したときに「リリースしませんでした」と表示されれば成功です。

確かめ終わったら、壊した`calc.py`を元に戻し、リリースのフォルダを消しておきます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
git restore 10-devops/01-cicd/app/calc.py
rm -r 10-devops/04-review/releases
```

!!! question "考えてみよう　`B01-DEVOPS-004-Q6`"

    v3をリリースした後で、v3に不具合が見つかりました。このパイプラインの仕組みで、v2に戻すにはどうすればよいでしょうか。データベースの形を変える変更が入っていた場合、戻すときに何に気を付ける必要があるでしょうか。

## 問題

1問ずつ、自分の考えをこの章のノート（`progress/note_10.md`）に書いてから、Claudeと答え合わせしましょう。

!!! question "`B01-DEVOPS-004-Q1`"

    WEB-003で作ったAPIサーバーを、世界中の人に使ってもらうことにしました。「Dockerfile」「レジストリ」「クラウド」「GitHub Actions」を使って、コードを書いてから利用者に届くまでの流れを考えてください。

!!! question "`B01-DEVOPS-004-Q2`"

    「自分のパソコンでは動くのに、サーバーでは動かない」という問題が起きました。この部で学んだ技術のうち、この問題を防ぐのに役立つものを2つ挙げ、どう役立つか説明してください。

!!! question "`B01-DEVOPS-004-Q3`"

    クラウドで、「データベースのデータを誰でも見られる設定にしてしまった」という事故が起きました。共有責任モデルでは、誰の責任でしょうか。IaCとPRのレビューを使っていたら、どこで防げた可能性があるでしょうか。

!!! question "`B01-DEVOPS-004-Q4`"

    仮想マシン、コンテナ、サーバーレス。3つを「自分で管理するものの多さ」の順に並べ、それぞれどんな場面に向いているか説明してください。

!!! question "`B01-DEVOPS-004-Q5`"

    クラウドやTerraformで、費用の事故を防ぐために、この部で学んだ工夫を3つ挙げてください。

## Claudeと答え合わせしよう

```text
B01-DEVOPS-004-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - 第3部は「動かす・届ける」。第4部では、作って届けたものを守り、支える仕組みを学ぶ
    - 分からなかった問題は、該当する章に戻って読み直そう
