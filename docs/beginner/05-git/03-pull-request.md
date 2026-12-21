---
id: B01-GIT-003
title: GitHubとプルリクエスト
level: 初級
area: Git・GitHub
required: true
time_min: 60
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

PROG-002の演習（`exercises/beginner/prog/002/starter/task.py`）を題材にします。まだ解いていない場合は、先に解いておきましょう。

### STEP 1：GitHub CLIでログインする（最初の1回だけ）

Pushするには、GitHubへのログインが必要です。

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

`main`で`task.py`を書き換えていた場合も、まだコミットしていない変更は、新しいブランチにそのまま持っていけます。

```bash
git add exercises/beginner/prog/002/starter/task.py
git commit -m "B01-PROG-002-H1 を解いた"
git push -u origin learn/B01-PROG-002
```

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

ローカルでも`main`を最新にします。

```bash
git switch main
git pull
```

### STEP 6：元の教材の更新を取り込む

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

`exercises/beginner/git/003/starter/gh_api.py`の`____`を書き換えます。

- TODO 1：`summarize_repo`　リポジトリのJSONから、名前・既定のブランチ・Forkかどうかを取り出す
- TODO 2：`count_pulls`　プルリクエストを「開いている・マージ済み・閉じた」に分けて数える

まず、APIが返すJSONを、そのまま見てみます。`あなたの名前`は、自分のGitHubのユーザー名に置き換えます。

```bash
gh api repos/あなたの名前/ultimate-it-hands-on | head -20
```

次に、自分のプログラムで読み解きます。

```bash
cd ~/ultimate-it-hands-on
source .venv/bin/activate
python exercises/beginner/git/003/check.py
python exercises/beginner/git/003/starter/gh_api.py あなたの名前/ultimate-it-hands-on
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
| `Permission denied`や`Authentication failed` | `gh auth status`でログインしているか |
| 自動チェックが動かない | Forkの「Actions」タブで、ワークフローを有効にしたか（00章） |
| 元の教材にPRを送ってしまった | あわてなくて大丈夫。PRの画面で「Close pull request」を押して閉じる |
| `fatal: 'upstream' does not appear to be a git repository` | 00章の`git remote add upstream …`をしたか。`git remote -v`で確かめる |

!!! next "次のレベル"

    中級では、ブランチの保護ルールや、チームでのPRの運用（レビュー必須、CI必須など）を学びます。
