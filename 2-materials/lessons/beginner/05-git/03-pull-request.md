---
id: B01-GIT-003
title: GitHubとプルリクエスト
level: 初級
area: Git・GitHub
required: true
time_min: 75
cost: 無料
env: [macOS, Linux, WSL2, ブラウザ]
checked: 2026-12-21
versions:
  git: "2.54"
  gh: "2.102"
sources:
  - title: "GitHub CLI manual：gh auth login"
    url: "https://cli.github.com/manual/gh_auth_login"
  - title: "GitHub Docs：フォークからプルリクエストを作成する"
    url: "https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request-from-a-fork"
  - title: "GitHub Docs：フォークを同期する"
    url: "https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork"
  - title: "GitHub Docs：Issue について"
    url: "https://docs.github.com/ja/issues/tracking-your-work-with-issues/about-issues"
---

# GitHubとプルリクエスト

## このページでできるようになること

- Fork・Clone・Push・Pullの関係を説明できる
- 自分のForkの中でプルリクエストを作り、マージできる
- プルリクエストに付く自動チェックの✅❌を読める
- 元の教材の更新を、自分のForkに取り込める
- Issueで作業を管理できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `05-git/03-pull-request/gh_api.py` | 自分で作る（`B01-GIT-003-H2`） |
| `04-prog/02-if-loop/task.py` | PROG-002で作ったファイル。プルリクエストの題材にする |

## まずイメージをつかもう

00章で、教材をForkしてCloneしました。その意味を整理します。

```mermaid
flowchart LR
  U["upstream<br>元の教材<br>TakaraKagei/…"] -- "Fork（GitHub上でコピー）" --> O["origin<br>あなたのFork<br>あなたの名前/…"]
  O -- "Clone" --> L["ローカル<br>あなたのパソコン"]
  L -- "Push（送る）" --> O
  O -- "Pull（取ってくる）" --> L
  U -. "Fetch（更新を取り込む）" .-> L
```

| 名前 | 場所 |
|---|---|
| `upstream` | 元の教材（読むだけ） |
| `origin` | あなたのFork（自由に変えてよい） |
| ローカル | あなたのパソコンのコピー |

**プルリクエスト**（PR）は、「このブランチの変更を`main`に取り込んでください」というお願いです。チームでは、PRで変更を見せ合い、確認してからマージします。

## 仕組みを知ろう

### PRの流れ

```mermaid
sequenceDiagram
  participant L as ローカル
  participant O as あなたのFork（origin）
  L->>L: ブランチを作って、コミット
  L->>O: git push
  O->>O: PRを作る（宛先は自分のForkのmain）
  O->>O: 自動チェック（✅❌）・レビュー
  O->>O: マージ
  O->>L: git pull
```

### 自動チェック（GitHub Actions）

GitHubには、PRを作ったときなどに、決めた作業を自動で実行する**GitHub Actions**という仕組みがあります。この教材では、PRで変更した演習の`check.py`を自動で実行します。結果はPRに✅（合格）か❌（不合格）で表示されます。

### Issue

**Issue**は、やること・不具合・質問などを1件ずつ記録するメモです。PRと結び付けて、「このPRでこのIssueを解決した」と管理できます。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>Fork / Clone | GitHub上で自分のアカウントにコピー / パソコンにコピー |
| <span class="term-star">★</span>Push / Pull | ローカルの変更をリモートに送る / リモートの変更を取ってくる |
| <span class="term-star">★</span>プルリクエスト（Pull Request） | ブランチの変更を取り込んでもらうお願い |
| <span class="term-star">★</span>Issue | やること・不具合・質問などを記録するメモ |
| ☆Fetch | リモートの変更を取ってくるが、まだ合流させないこと |
| ☆GitHub Actions | GitHubで決めた作業を自動で実行する仕組み |

!!! question "考えてみよう　`B01-GIT-003-Q1`"

    ForkとCloneは、どちらも「コピー」です。何がどう違うのでしょうか。

    また、この教材では、なぜ元の教材を直接Cloneせずに、Forkしてから自分のForkをCloneしたのでしょうか。

## やってみよう　`B01-GIT-003-H1`

PROG-002の演習（`04-prog/02-if-loop/task.py`）を題材にします。まだ解いていない場合は、先に解いておきましょう。

### STEP 1：GitHub CLIでログインする（最初の1回だけ）

Pushするには、GitHubへのログインが必要です。ログインには、GitHubをターミナルから使う道具**GitHub CLI**（コマンド名は`gh`）を使います。まず、`コマンド名 --version`（00章02）で、入っているか確かめます。

```bash title="一般形"
gh サブコマンド   # GitHub CLIで、GitHubを操作する（gh --version は、バージョンの表示）
```

```bash
gh --version
```

`gh version 2.…`と表示されれば入っています。`command not found`なら、次の方法で入れます。

=== "macOS"

    ```bash title="一般形"
    brew install パッケージ名   # Homebrewで、ソフトウェアを入れる
    ```

    ```bash
    brew install gh
    ```

    `brew`（Homebrew）がない場合は、[Homebrewの公式サイト](https://brew.sh/ja/)の手順で先に入れます。

=== "WSL2（Ubuntu）"

    [GitHub CLIの公式の手順](https://github.com/cli/cli/blob/trunk/docs/install_linux.md)を開き、「Debian」の欄のコマンドをまとめてコピーして、ターミナルに貼り付けて実行します。GitHub CLIの配布元を`apt`に登録してから入れる手順です。

    Ubuntuにもともと入っている`gh`（`sudo apt install gh`だけで入るもの）は古く、うまく動かないことがあると、公式の手順に書かれています。公式の手順で入れましょう。

```bash title="一般形"
gh auth login    # GitHub CLIで、GitHubにログインする（質問に答えて進める）
```

入れたら、ログインします。

```bash
gh auth login
```

質問には次のように答えます。

| 質問 | 選ぶもの |
|---|---|
| Where do you use GitHub? | `GitHub.com` |
| What is your preferred protocol for Git operations on this host? | `HTTPS` |
| Authenticate Git with your GitHub credentials? | `Yes` |
| How would you like to authenticate GitHub CLI? | `Login with a web browser` |

表示されたコードをブラウザに入力して、許可します。

**確認：** `gh auth status`で`Logged in to github.com`と表示されれば成功です。

### STEP 2：ブランチを作ってコミットする

```bash
cd ~/ultimate-it-hands-on
git status
git switch -c learn/B01-PROG-002
```

```bash title="一般形"
git push -u リモートの名前 ブランチ名   # ブランチを送り、今後の送り先として覚えさせる
git push                                # 2回目からは、これだけで送れる
```

`main`で`task.py`を書き換えていた場合も、まだコミットしていない変更は、新しいブランチにそのまま持っていけます。

```bash
git add 1-workspace/04-prog/02-if-loop/task.py
git commit -m "B01-PROG-002-H1 を解いた"
git push -u origin learn/B01-PROG-002
```

今いるのは教材のフォルダ（リポジトリのいちばん上）なので、パスは`1-workspace/`から書きます。

`-u`は「このブランチは、今後`origin`の同じ名前のブランチと対応させる」という設定です。2回目からは`git push`だけで送れます。

### STEP 3：プルリクエストを作る

1. ブラウザで、あなたのFork（`https://github.com/あなたの名前/ultimate-it-hands-on`）を開く。
2. 「Compare & pull request」ボタンを押す。
3. 画面上部の宛先を確かめる。

!!! warning "宛先を自分のForkに変える"

    GitHubは最初、宛先（base repository）に**元の教材**（`TakaraKagei/ultimate-it-hands-on`）を選びます。このままだと、元の教材にPRが送られてしまいます。

    「base repository」を押して、**あなたの名前/ultimate-it-hands-on**に変えてください。「base」は`main`にします。

4. テンプレートに沿って説明を書き、「Create pull request」を押す。

### STEP 4：自動チェックを読む

PRの画面の下のほうに、自動チェックの結果が表示されます。数十秒〜数分待ちます。

| 表示 | 意味 |
|---|---|
| 黄色の丸 | 実行中 |
| ✅（緑） | 合格 |
| ❌（赤） | 不合格。「Details」を押すと、`check.py`の出力が見られる |

!!! question "考えてみよう　`B01-GIT-003-Q2`"

    ❌が付いたとき、「Details」で何を確かめればよいでしょうか。直したあと、もう一度チェックしてもらうには、どうすればよいでしょうか。

### STEP 5：マージして、ローカルに取り込む

チェックが✅になったら、「Merge pull request」→「Confirm merge」を押します。

```bash title="一般形"
git pull   # 対応するリモートのブランチの新しいコミットを、取ってきて取り込む
```

ローカルでも`main`を最新にします。

```bash
git switch main
git pull
```

### STEP 6：元の教材の更新を取り込む

```bash title="一般形"
git fetch リモートの名前              # リモートの新しいコミットを取ってくる（取り込みはしない）
git merge リモートの名前/ブランチ名   # 取ってきたコミットを、今のブランチに取り込む
```

元の教材が更新されたら、次の手順で取り込みます。

```bash
git switch main
git fetch upstream
git merge upstream/main
git push
```

`main`では作業せず、ブランチで作業してきたので、コンフリクトは起きにくくなっています。

### STEP 7：Issueを使ってみる

Forkでは、Issueが最初は無効になっています。

1. あなたのForkの「Settings」→「General」→「Features」で、「Issues」にチェックを入れる。
2. 「Issues」タブ→「New issue」で、「B01-PROG-003 を解く」というIssueを作る。
3. 次にPROG-003のPRを作るとき、説明に`Closes #1`（`1`はIssueの番号）と書くと、マージしたときにIssueが自動で閉じる。

## GitHubをAPIで操作しよう　`B01-GIT-003-H2`

GitHubの画面でできることの多くは、プログラム用の窓口（**API**）からもできます。CIのツールやbotも、APIを使ってGitHubを操作しています。`gh api`でAPIを呼び、返ってきたJSONを自分のコードで読み解きます。

作るプログラムと、GitHubのAPIの関係は次のとおりです。

```mermaid
flowchart LR
  P["gh_api.py"] -->|"call_api<br>gh api repos/…"| G["GitHub の API"]
  G -->|"JSON"| P
  P --> S["summarize_repo<br>名前・既定のブランチ・Fork の元"]
  P --> C["count_pulls<br>open・merged・closed の数"]
```

`count_pulls`は、プルリクエストを1つずつ、次のように仕分けます。

```mermaid
flowchart TD
  P["プルリクエスト1つ"] --> Q{"state は open？"}
  Q -->|"はい"| O["open を1増やす"]
  Q -->|"いいえ"| M{"merged_at に<br>日時が入っている？"}
  M -->|"はい"| G["merged を1増やす"]
  M -->|"いいえ"| X["closed を1増やす"]
```

### 設計で使う書き方を小さく試そう

**これから何をするか：** このあと`gh_api.py`に、GitHubのAPIから、自分のリポジトリとプルリクエストの情報を取り出す関数を書きます。

- `call_api(path)`：`gh api`コマンドでAPIを呼び、返ってきた結果をPythonのデータにする（完成済み）
- `summarize_repo(data)`：リポジトリの情報から、名前・既定のブランチ・Forkかどうか・元のリポジトリを取り出して、辞書にまとめる
- `count_pulls(pulls)`：プルリクエストの一覧を1つずつ見て、「開いている・マージされた・閉じた」の数を数える

APIは、結果を**JSON**という文字の形で返します。そこで、JSONをPythonで扱う書き方と、完成済みの`call_api`で使っている書き方を、先に対話モードで試します。

| 順 | 試すこと | 設計のどこで使うか |
|---|---|---|
| 1 | JSONの文字列を、辞書やリストにする | `call_api`で、APIの結果をPythonのデータにする |
| 2 | 辞書の中の辞書・`null`を取り出す | `summarize_repo`で元のリポジトリの名前を取り出す。`count_pulls`で`merged_at`が空かを調べる |
| 3 | 辞書のリストを1つずつ見る | `count_pulls`で、プルリクエストを1つずつ見る |
| 4 | コマンドが失敗したら、エラーにする | `call_api`で、`gh api`が失敗したことに気づけるようにする |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

#### 1. JSONの文字列を、辞書やリストにする

**目的：** `gh api`が返すのは、JSONという形の文字です。JSONは、Pythonの辞書やリストとよく似た書き方で、データを文字にしたものです。`call_api`は、この文字をPythonの辞書やリストにしてから返します。その書き方を試します。

```python title="一般形"
import json
データ = json.loads(JSONの文字列)   # JSON の文字列を、Python の辞書やリストにする
```

```pycon
>>> import json
>>> text = '{"full_name": "taro/app", "fork": true, "parent": {"full_name": "uitho/app"}, "merged_at": null}'
>>> data = json.loads(text)
>>> data["full_name"]
'taro/app'
```

| 行 | すること |
|---|---|
| `text = '{"full_name": …}'` | APIが返すものと同じ形の、JSONの文字列を用意する。JSONは文字列を`"`で囲む決まりなので、外側は`'`で囲む |
| `data = json.loads(text)` | JSONの文字列を、Pythonの辞書にする |
| `data["full_name"]` | 辞書になったので、キーで値を取り出せる |

#### 2. 辞書の中の辞書・`null`を取り出す

**目的：** `summarize_repo`は、Forkしたリポジトリなら、元のリポジトリの名前`data["parent"]["full_name"]`も取り出します。`count_pulls`は、プルリクエストの`merged_at`（マージした日時）が空かどうかで、「マージされた」と「閉じただけ」を分けます。1で作った`data`の続きで試します。

```python title="一般形"
辞書[キー][キー]   # 辞書の中の辞書から、値を取り出す
値 is None         # JSON の null（空）だったか
```

```pycon
>>> data["fork"]
True
>>> data["parent"]["full_name"]
'uitho/app'
>>> data["merged_at"] is None
True
```

| 行 | すること |
|---|---|
| `data["fork"]` | JSONの`true`は、Pythonでは`True`になる（`false`は`False`） |
| `data["parent"]["full_name"]` | `parent`の値が辞書なので、続けて`["full_name"]`を書くと、中の値を取り出せる |
| `data["merged_at"] is None` | JSONの`null`は、Pythonでは`None`になる。`is None`で、空だったかを調べる |

#### 3. 辞書のリストを1つずつ見る

**目的：** プルリクエストの一覧は、「プルリクエスト1つ分の辞書」が並んだリストで返ってきます。`count_pulls`は、これを`for`で1つずつ取り出して、`state`や`merged_at`を調べます。

```pycon
>>> pulls = json.loads('[{"state": "open", "merged_at": null}, {"state": "closed", "merged_at": "2026-12-01T10:00:00Z"}]')
>>> len(pulls)
2
>>> for pr in pulls:
...     print(pr["state"], pr["merged_at"] is None)
...
open True
closed False
```

| 行 | すること |
|---|---|
| `pulls = json.loads('[…]')` | `[ ]`で囲んだJSONは、Pythonのリストになる。中の`{ }`は、それぞれ辞書になる |
| `len(pulls)` | プルリクエストの数 |
| `for pr in pulls:`と`print(…)` | 1つずつ取り出して、状態と、`merged_at`が空かを表示する。2つ目は閉じていて、日時が入っている（マージされた） |

#### 4. コマンドが失敗したら、エラーにする

**目的：** 完成済みの`call_api`は、`subprocess.run`に`check=True`を付けています。`gh api`が失敗したとき（リポジトリの名前のまちがいなど）に、何も起きなかったように進まず、エラーで知らせるためです。その動きを、ないファイルを`ls`して試します。

```python title="一般形"
subprocess.run(リスト, check=True)   # 終了コードが0でなければ、CalledProcessError を起こす
```

```pycon
>>> import subprocess
>>> try:
...     subprocess.run(["ls", "nosuch"], capture_output=True, check=True)
... except subprocess.CalledProcessError as error:
...     print("失敗しました。終了コード：", error.returncode)
...
失敗しました。終了コード： 1
```

`ls nosuch`は失敗するので、`check=True`によって`CalledProcessError`というエラーが起きました（終了コードの数は、OSによって違います）。`call_api`ではエラーを受け止めていないので、失敗するとプログラムがそこで止まり、エラーの表示で気づけます。

試し終わったら、`exit()`で対話モードを終わります。

### 書いてみよう

**作るファイル：** `05-git/03-pull-request/gh_api.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 05-git/03-pull-request
touch 05-git/03-pull-request/gh_api.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:05-git/03-pull-request/gh_api.py -->
**`05-git/03-pull-request/gh_api.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="05-git/03-pull-request/gh_api.py（ファイル全体の形）"
"""GitHub の API から、自分のリポジトリとプルリクエストの情報を取り出すプログラム。"""
import json
import subprocess
import sys


def call_api(path):
    """gh api で GitHub の API を呼び、JSON を Python のデータにして返す（完成済み）。"""
    out = subprocess.run(["gh", "api", path], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def summarize_repo(data):
    """リポジトリの JSON から、必要な情報だけを取り出す。"""
    ...  # 自分で書く


def count_pulls(pulls):
    """プルリクエストの一覧から、状態ごとの数を数える。"""
    ...  # 自分で書く


if __name__ == "__main__":
    repo = sys.argv[1]           # 例：your-name/ultimate-it-hands-on
    info = summarize_repo(call_api(f"repos/{repo}"))
    print(f"リポジトリ：{info['name']}")
    print(f"既定のブランチ：{info['default_branch']}")
    print(f"Fork：{info['is_fork']}（元：{info['parent']}）")
    pulls = call_api(f"repos/{repo}/pulls?state=all&per_page=100")
    print(f"プルリクエスト：{count_pulls(pulls)}")
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""GitHub の API から、自分のリポジトリとプルリクエストの情報を取り出すプログラム。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 下準備の関数`call_api`は、形のとおりに打ち込みます。

4. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `summarize_repo(data)` | リポジトリの JSON から、必要な情報だけを取り出す。 |
    | `count_pulls(pulls)` | プルリクエストの一覧から、状態ごとの数を数える。 |

5. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `summarize_repo`：`data["full_name"]`、`data["default_branch"]`、`data["fork"]` を取り出す。Fork なら、元のリポジトリの名前 `data["parent"]["full_name"]` も入れる（Fork でなければ None）
- `count_pulls`：`state` が `"open"` なら `open`、閉じていて `merged_at` に日時が入っていれば `merged`、入っていなければ `closed` を1増やす
<!-- /design -->

```bash title="一般形"
gh api パス   # GitHubのAPI（https://api.github.com/パス）を、ログインした状態で呼び、JSONを表示する
```

まず、APIが返すJSONを、そのまま見てみます。`あなたの名前`は、自分のGitHubのユーザー名に置き換えます。

```bash
gh api repos/あなたの名前/ultimate-it-hands-on | head -20
```

次に、自分のプログラムで読み解きます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-GIT-003-H2
python 05-git/03-pull-request/gh_api.py あなたの名前/ultimate-it-hands-on
```

```text
リポジトリ：あなたの名前/ultimate-it-hands-on
既定のブランチ：main
Fork：True（元：TakaraKagei/ultimate-it-hands-on）
プルリクエスト：{'open': 0, 'merged': 1, 'closed': 0}
```

上は表示の例です。H1でプルリクエストをマージしていれば、`merged`が1以上になります。

**確認：** `check.py`で2/2になり、自分のForkの情報が表示されれば成功です。

## Claudeと答え合わせしよう

```text
B01-GIT-003-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - `upstream`は元の教材、`origin`は自分のFork。作業は自分のForkで行う
    - ブランチをPushしてPRを作り、チェックとレビューを経てマージする
    - Fork内でPRを作るときは、宛先を自分のForkに変える

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `gh: command not found` | STEP 1でGitHub CLIを入れたか。入れたあと、ターミナルを開き直したか |
| `Permission denied`や`Authentication failed` | `gh auth status`でログインしているか |
| `git add`で`pathspec … did not match any files` | 教材のフォルダ（`~/ultimate-it-hands-on`）にいるか。パスを`1-workspace/`から書いたか |
| 自動チェックが動かない | Forkの「Actions」タブで、ワークフローを有効にしたか（00章） |
| 元の教材にPRを送ってしまった | あわてなくて大丈夫。PRの画面で「Close pull request」を押して閉じる |
| `fatal: 'upstream' does not appear to be a git repository` | 00章の`git remote add upstream …`をしたか。`git remote -v`で確かめる |

!!! next "次のレベル"

    中級では、ブランチの保護ルールや、チームでのPRの運用（レビュー必須、CI必須など）を学びます。
