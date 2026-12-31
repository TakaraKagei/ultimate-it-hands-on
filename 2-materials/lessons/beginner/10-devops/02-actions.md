---
id: B01-DEVOPS-002
title: GitHub Actionsでテストを自動化しよう
level: 初級
area: DevOps・CI/CD・IaC
required: true
time_min: 40
cost: 無料
env: [macOS, Linux, WSL2, ブラウザ]
checked: 2026-12-21
versions:
  actions/checkout: "v7"
  actions/setup-python: "v7"
sources:
  - title: "GitHub CLI manual：gh auth refresh"
    url: "https://cli.github.com/manual/gh_auth_refresh"
  - title: "GitHub Docs：GitHub Actions のワークフロー構文"
    url: "https://docs.github.com/ja/actions/writing-workflows/workflow-syntax-for-github-actions"
---

# GitHub Actionsでテストを自動化しよう

## このページでできるようになること

- ワークフローのYAMLファイルを読める
- Pythonのテストを自動で実行するワークフローを書ける
- インデントの間違いで、ワークフローの意味が変わることを説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `10-devops/02-actions/python-tests.yml` | 自分で作る（`B01-DEVOPS-002-H1`） |
| `10-devops/02-actions/app/` | テストされる小さなアプリ |
| `10-devops/02-actions/lint.py` | 最初から置いてある。読む・実行する |
| `10-devops/02-actions/broken/` | 不具合を調べる演習で使うプログラム |

!!! mydiagram "今回の構成図"

    10章の最初に描いた自分の構成図（`10-devops/01-cicd/architecture.drawio`）を開いて、横に置こう。

    - 今回作るのは、図のGitHub Actions（pushでテストが走るところ）です
    - 図のGitHub Actionsに、ワークフローのファイル名（python-tests.yml）と、動くきっかけ（push・pull_request）を書きこもう

## まずイメージをつかもう

GIT-003では、PRに付く✅❌を読みました。今度は、その自動チェックを自分で作ります。

GitHub Actionsは、`.github/workflows/`フォルダに置いたYAMLファイル（**ワークフロー**）を読んで、決められたタイミングで、決められた手順を実行します。

```mermaid
flowchart TB
  W["ワークフロー<br>python-tests.yml"] --> ON["on：いつ動くか<br>push・pull_request"]
  W --> J["jobs：何をするか"]
  J --> R["runs-on：どこで<br>ubuntu-latest"]
  J --> S["steps：手順を上から順に"]
  S --> S1["1. ファイルを取ってくる"]
  S --> S2["2. Pythonを用意する"]
  S --> S3["3. パッケージを入れる"]
  S --> S4["4. テストを実行する"]
```

## 仕組みを知ろう

### ワークフローの書き方

ワークフローのファイル全体は、次の形です。

```yaml title="一般形"
name: ワークフローの名前
on:                          # いつ動くか
  きっかけ:                  # push や pull_request（いくつでも並べられる）
jobs:
  仕事の名前:
    runs-on: コンピュータの種類
    steps:                   # 手順。上から順に実行する
      - uses: アクションの名前@版       # ほかの人が作った部品を使う
        with:
          設定の名前: 値                # アクションに渡す設定
      - run: コマンド                   # コマンドを実行する
```

| キー | 意味 |
|---|---|
| `name` | ワークフローの名前 |
| `on` | 動くきっかけ（`push`、`pull_request`など） |
| `jobs` | 実行する仕事のまとまり |
| `runs-on` | 仕事を動かすコンピュータの種類（`ubuntu-latest`など） |
| `steps` | 手順の一覧。上から順に実行する |
| `uses` | ほかの人が作った部品（アクション）を使う |
| `run` | コマンドを実行する |
| `with` | アクションに渡す設定 |

### YAMLのインデント

YAMLは、インデント（字下げ）で「何の中にあるか」を表します（PythonやWEB-003のデータ形式と同じ考え方です）。インデントがずれると、意味が変わります。

```yaml title="一般形"
キー: 値                # キーと値の組（: の後ろに空白を1つ）
キー:                   # 値が「中のかたまり」のとき
  キー: 値              # 空白2つ下げると、上のキーの中になる
キー:
  - 値                  # - と空白1つで、リストの1つ分
  - 値
```

たとえば、次のようになります。

```yaml
- uses: actions/setup-python@v7
  with:
    python-version: "3.14"   # with の中（正しい）
```

行の頭の`-`（ハイフンと空白1つ）は、リストの1つ分の印です。`steps:`の下に`-`で始まるかたまりを並べると、手順のリストになります。`#`から後ろは、コメント（メモ）です。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| ☆GitHub Actions | GitHubで、決めた作業を自動で実行する仕組み |
| ☆ワークフロー（Workflow） | 自動で実行する手順を書いたYAMLファイル |

## コードを読もう

テストしたいのは、`10-devops/02-actions/app/`の小さなモジュールです。

```python
# 10-devops/02-actions/app/test_calc.py
from calc import add, average


def test_add():
    assert add(2, 3) == 5


def test_average():
    assert average([60, 80, 100]) == 80
```

`from calc import add, average`は、同じフォルダにある`calc.py`から、`add`と`average`の2つの関数を読み込む行です。自分で作ったファイルも、`.py`を除いた名前で`import`できます。テストの書き方（`test_`で始まる関数と`assert`）は、04章06で学びました。

まず、手元でテストが合格することを確かめます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python -m pytest 10-devops/02-actions/app
```

**確認：** `3 passed`と表示されれば成功です。

!!! question "読んで説明しよう　`B01-DEVOPS-002-Q1`"

    手元でテストを実行できるのに、わざわざGitHub Actionsでも実行するのはなぜでしょうか。チームで開発している場面を想像して考えてください。

## 自分で書いてみよう　`B01-DEVOPS-002-H1`

### STEP 1：ワークフローを完成させる

**作るファイル：** `10-devops/02-actions/python-tests.yml`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 10-devops/02-actions
touch 10-devops/02-actions/python-tests.yml
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`や「ここを自分で書く」の部分は、説明を読んで自分で考えて書きます。

```yaml title="10-devops/02-actions/python-tests.yml"
# Pythonのテストを自動で実行するワークフロー
# 完成したら、.github/workflows/python-tests.yml にコピーして使う

name: python-tests

# TODO 1: push と pull_request のときに動くようにしよう
# ヒント：
#   on:
#     push:
#     pull_request:
# ← ここを自分で書く

jobs:
  test:
    # TODO 2: ubuntu-latest の上で動かそう
    # ← ここを自分で書く
    steps:
      # リポジトリのファイルを取ってくる
      - uses: actions/checkout@v7

      # Python 3.14 を使えるようにする
      - uses: actions/setup-python@v7
        with:
          python-version: "3.14"

      # 必要なパッケージを入れる
      - run: pip install -r requirements.txt

      # TODO 3: テストを実行しよう
      # ヒント：- run: python -m pytest 1-workspace/10-devops/02-actions/app
      # ← ここを自分で書く
```

骨組みの「← ここを自分で書く」の部分を、自分で書きます（その行は消して、代わりに書きます）。

- TODO 1：`push`と`pull_request`のときに動く
- TODO 2：`ubuntu-latest`の上で動かす
- TODO 3：`python -m pytest 1-workspace/10-devops/02-actions/app`を実行する（リポジトリのフォルダから見たパス）

```bash
python check.py B01-DEVOPS-002-H1
```

**確認：** 次のように表示されれば成功です。

```text
✅ 1 YAMLとして読み込める
✅ 2 pushとpull_requestで動く
✅ 3 ubuntuで動く
✅ 4 テストを実行する

合格：4/4。Claudeと答え合わせをしてみよう。
```

### STEP 2：自分のForkで動かす

```mermaid
sequenceDiagram
  participant Y as あなた
  participant G as GitHub（自分のFork）
  participant R as 実行環境（ubuntu-latest）
  Y->>G: git push
  G->>R: on の push で、ワークフローを起動
  R->>R: checkout → setup-python → pip install → pytest
  R-->>G: 合格か失敗か
  G-->>Y: Actions タブに結果が出る
```

ワークフローのファイルをPushするには、GitHub CLIに`workflow`の権限を追加する必要があります（最初の1回だけ）。

```bash
gh auth refresh -s workflow
```

ブラウザで許可したら、ブランチを作り、完成したワークフローを`.github/workflows/`にコピーしてPushします。GitHub Actionsは、リポジトリのいちばん上にある`.github/workflows/`のファイルしか読みません。作業フォルダの1つ上なので、`../`を付けて指定します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
git switch -c learn/B01-DEVOPS-002
cp 10-devops/02-actions/python-tests.yml ../.github/workflows/python-tests.yml
git add 10-devops/02-actions/python-tests.yml ../.github/workflows/python-tests.yml
git commit -m "Pythonのテストを自動で実行するワークフローを追加"
git push -u origin learn/B01-DEVOPS-002
```

あなたのForkの「Actions」タブを開きます。

**確認：** `python-tests`というワークフローが動き、✅になれば成功です。名前を押すと、各手順の出力が見られます。

### STEP 3：わざと失敗させる

`10-devops/02-actions/app/test_calc.py`の`assert add(2, 3) == 5`を`== 6`に変えて、コミットしてPushします。

```bash
git add 10-devops/02-actions/app/test_calc.py
git commit -m "わざとテストを失敗させる"
git push
```

**確認：** 「Actions」タブで、`python-tests`が❌になれば成功です。失敗した手順を開き、どのテストが失敗したか読みましょう。読めたら、`== 5`に戻してPushし、✅に戻ることを確かめます。

## エラーを読んでみよう　`B01-DEVOPS-002-R1`

`broken/broken.yml`は、Python 3.14を用意するはずのワークフローですが、どこかがおかしいです。YAMLとして読んだ結果を表示してみます。

```bash
python 10-devops/02-actions/lint.py 10-devops/02-actions/broken/broken.yml
```

```text
✅ 10-devops/02-actions/broken/broken.yml をYAMLとして読み込めました
   ジョブ test の手順1: {'uses': 'actions/checkout@v7'}
   ジョブ test の手順2: {'uses': 'actions/setup-python@v7', 'with': None, 'python-version': '3.14'}
   ジョブ test の手順3: {'run': 'python --version'}
```

YAMLとしては読み込めましたが、GitHubに置くと、ワークフローの書き方が正しくないというエラーになります。

!!! question "調べてみよう　`B01-DEVOPS-002-R1`"

    1. 手順2の表示で、`with`が`None`（空）になっているのはなぜでしょうか。`broken.yml`のインデントを見て説明してください。
    2. 正しいワークフロー（STEP 1で書いたもの）を`lint.py`で表示して、手順2の形を比べてください。
    3. どう直せばよいでしょうか。直して、`lint.py`で確かめましょう。

## Claudeと答え合わせしよう

```text
B01-DEVOPS-002-R1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - ワークフローは「いつ（`on`）・どこで（`runs-on`）・何を（`steps`）」を書く
    - PushやPRのたびに、テストを自動で実行できる（CI）
    - YAMLはインデントで意味が変わる。読み込めても、意味が正しいとは限らない

## 片付け

STEP 2のワークフローは、`learn/B01-DEVOPS-002`ブランチにだけあります。このブランチへPushするたびに動きます。確かめ終わったら`main`へ戻り、GitHubのブランチを削除します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
git switch main
git push origin --delete learn/B01-DEVOPS-002
```

`git push origin --delete ブランチ名`は、GitHub（`origin`）にあるそのブランチを消します。

手元のブランチは、自分の記録として残しておいてかまいません。

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| 「Actions」タブにワークフローが出ない | ファイルを`.github/workflows/`に置いたか。ForkでActionsを有効にしたか |
| Pushすると「without `workflow` scope」を含むエラーになる | `gh auth refresh -s workflow`を実行したか |
| `No module named pytest` | `pip install -r requirements.txt`の手順を、テストより前に書いたか |

!!! next "次のレベル"

    中級では、テストに合格したら自動でデプロイするワークフローや、秘密情報（Secrets）の扱いを学びます。
