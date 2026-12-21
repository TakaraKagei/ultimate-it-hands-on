---
id: B01-DEVOPS-004
title: 第3部 確認問題
level: 初級
area: DevOps・CI/CD・IaC
required: true
time_min: 45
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

## 第3部をつなげよう　`B01-DEVOPS-004-H1`

第3部のまとめとして、**テストに合格したときだけ、アプリをリリースする**小さなパイプラインを作ります。GitHub Actionsやクラウドのデプロイがしていることの、いちばん小さな形です。

```mermaid
flowchart LR
  A["チェック<br>文法・テスト"] -- "すべて合格" --> B["リリース<br>releases/v1, v2, …"]
  A -- "1つでも失敗" --> C["止める<br>リリースしない"]
  B --> D["current.txt<br>今の版を書く"]
```

リリースする版は`releases/v1`、`releases/v2`のように残し、`current.txt`に「今どの版か」を書きます。古い版を残しておけば、問題が起きたときに`current.txt`を前の版に戻すだけで、元に戻せます（**ロールバック**）。

**作るファイル：** `10-devops/04-review/pipeline.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 10-devops/04-review
touch 10-devops/04-review/pipeline.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`や「ここを自分で書く」の部分は、説明を読んで自分で考えて書きます。

```python title="10-devops/04-review/pipeline.py"
"""第3部のまとめ：テストに合格したときだけ、アプリをリリース（配布用のフォルダへコピー）するパイプライン。

  ① チェック（テストなど）を順に実行 → ② すべて合格なら、新しい版としてリリース → ③ 失敗なら止める
  リリースした版は releases/v1, v2, … に残し、current.txt に「今どの版か」を書く（戻すのも簡単）
"""
import shutil
import subprocess
import sys
from pathlib import Path

APP = Path("10-devops/01-cicd/app")              # リリースするアプリ（DEVOPS-001 で使ったもの）
RELEASES = Path("10-devops/04-review/releases")  # リリース先


def run_checks(commands):
    """コマンドを順に実行する。すべて成功なら True。1つでも失敗したら、そこで止めて False。"""
    for command in commands:
        print(f"▶ {' '.join(command)}", flush=True)
        # TODO 1: subprocess.run(command) で実行し、終了コード（returncode）が 0 でなければ False を返そう
        ...
    return True


def next_version(releases):
    """次の版の名前（v1, v2, …）を返す。"""
    releases.mkdir(parents=True, exist_ok=True)
    numbers = [int(p.name[1:]) for p in releases.iterdir() if p.is_dir() and p.name.startswith("v")]
    # TODO 2: 今ある番号の最大＋1（何もなければ1）を使って、"v3" のような名前を返そう
    return ...


def release(app, releases):
    """app を releases/<次の版> にコピーし、current.txt に版の名前を書く。版の名前を返す。"""
    version = next_version(releases)
    # TODO 3: shutil.copytree で app を releases / version にコピーし、
    #         releases / "current.txt" に version を書き込もう
    ...
    return version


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

骨組みの`...`の部分を、自分で書きます。

- TODO 1：コマンドを実行し、終了コードが0でなければ`False`を返す（02章の終了コード）
- TODO 2：今ある版の番号の最大＋1で、次の版の名前を作る
- TODO 3：アプリをコピーし、`current.txt`に版の名前を書く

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

!!! question "考えてみよう　`B01-DEVOPS-004-Q6`"

    v3をリリースした後で、v3に不具合が見つかりました。このパイプラインの仕組みで、v2に戻すにはどうすればよいでしょうか。データベースの形を変える変更が入っていた場合、戻すときに何に気を付ける必要があるでしょうか。

## 問題

1問ずつ、自分の考えを`progress/notes.md`に書いてから、Claudeと答え合わせしましょう。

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
