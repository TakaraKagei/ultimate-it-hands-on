---
id: B01-START-003
title: 教材を自分のパソコンに取ってこよう
level: 初級
area: 学習の始め方
required: true
time_min: 20
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  zensical: "0.1.7"
sources:
  - title: "GitHub Docs: Fork a repository"
    url: "https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo"
---

# 教材を自分のパソコンに取ってこよう

## このページでできるようになること

- 教材のリポジトリを、自分のGitHubアカウントにコピー（Fork）できる
- Forkしたリポジトリを、自分のパソコンにコピー（Clone）できる
- 教材サイトを自分のパソコンで開ける

## このレッスンで使うファイル

このレッスンで、作業フォルダ（`1-workspace`）を含む教材一式を、自分のパソコンに取ってきます。最後のSTEP 6で、作業フォルダをVS Codeで開きます。

## まずイメージをつかもう

この教材は、GitHubの**リポジトリ**という場所に置いてあります。リポジトリは、ファイルとその変更の記録をまとめて保存する場所です。

教材を使うには、2回コピーします。

```mermaid
flowchart LR
  O["元の教材<br>TakaraKagei/ultimate-it-hands-on"] -- "① Fork<br>GitHub上でコピー" --> F["あなたの教材<br>あなたの名前/ultimate-it-hands-on"]
  F -- "② Clone<br>パソコンにコピー" --> L["あなたのパソコン"]
```

1. **Fork**：元の教材を、GitHub上の自分のアカウントにコピーする
2. **Clone**：自分のアカウントのコピーを、パソコンにコピーする

自分専用のコピーで練習するので、何を変えても元の教材は壊れません。

!!! info "補足"

    ForkやCloneの詳しい意味は、05章「Git・GitHub」で学びます。今はレシピどおりに進めれば大丈夫です。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>リポジトリ（Repository） | ファイルと変更の記録をまとめて保存する場所 |
| ☆Fork（フォーク） | GitHub上で、他の人のリポジトリを自分のアカウントにコピーすること |
| ☆Clone（クローン） | GitHubのリポジトリを、自分のパソコンにコピーすること |

## やってみよう

### STEP 1：Forkする　`B01-START-003-H1`

1. ブラウザで <https://github.com/TakaraKagei/ultimate-it-hands-on> を開く。
2. 右上の「Fork」ボタンを押す。
3. 表示された画面で「Create fork」を押す。

**確認：** ページ左上が「あなたのユーザー名 / ultimate-it-hands-on」になれば成功です。

!!! warning "注意：Forkは公開されます"

    元の教材が公開リポジトリなので、あなたのForkも誰でも見られます。個人情報や個人的なメモは、Forkに入れないでください。メモは、あとで作る`progress/`フォルダに書きます（このフォルダはGitHubに送られない設定になっています）。

### STEP 2：Cloneする

```bash title="一般形"
cd ディレクトリ名        # そのディレクトリに移動する（cd ~ はホームディレクトリ）
git clone リポジトリのURL  # リポジトリを、パソコンにコピーする
```

ターミナルで、次のコマンドを1行ずつ実行します。`あなたのユーザー名`は、自分のGitHubユーザー名に置き換えます。

```bash
cd ~
git clone https://github.com/あなたのユーザー名/ultimate-it-hands-on.git
cd ultimate-it-hands-on
```

| コマンド | 意味 |
|---|---|
| `cd ~` | 自分のホームディレクトリに移動する |
| `git clone URL` | URLのリポジトリをパソコンにコピーする |
| `cd ultimate-it-hands-on` | コピーしたディレクトリに入る |

**確認：** `ls`を実行して、`1-workspace`、`2-materials`、`3-documents`が表示されれば成功です。

教材のフォルダは、次の3つに分かれています。

| フォルダ | 中身 | あなたが触るか |
|---|---|---|
| `1-workspace` | **作業フォルダ**。あなたがフォルダやファイルを作る場所。演習で使うデータも置いてある | 毎回ここで作業する |
| `2-materials` | **ハンズオン資料**。レッスンの本文、動作確認のテスト、模範解答 | 読むだけ（本文はサイトで読む） |
| `3-documents` | **書類**。教材の設計書や方針 | 触らなくてよい |

ほかにある`README.md`や`zensical.toml`などのファイルは、教材の説明や設定です。

### STEP 3：元の教材を登録する

```bash title="一般形"
git remote add 名前 リポジトリのURL   # 送り先・取り込み元のリポジトリを、名前を付けて登録する
git remote -v                         # 登録してあるリポジトリを表示する
```

教材が更新されたときに、新しい内容を取り込めるようにします。

```bash
git remote add upstream https://github.com/TakaraKagei/ultimate-it-hands-on.git
git remote -v
```

**確認：** `origin`（あなたのFork）と`upstream`（元の教材）の2種類が表示されれば成功です。

### STEP 4：自動チェックを有効にする

ブラウザで、あなたのForkのページを開き、上部の「Actions」タブを押します。ワークフローを有効にするボタンが表示されたら、押してください。

Forkしたリポジトリでは、自動チェック（GitHub Actions）が最初は止まっています。05章以降の課題で使います。

### STEP 5：教材サイトを起動する

```bash title="一般形"
python3 -m venv フォルダ名         # そのフォルダに、仮想環境（専用のPythonの環境）を作る
source フォルダ名/bin/activate     # 仮想環境を使い始める
pip install -r ファイル名          # ファイルに書いてあるライブラリを、まとめて入れる
zensical serve                     # 教材サイトを、手元で起動する
```

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
zensical serve
```

| コマンド | 意味 |
|---|---|
| `python3 -m venv .venv` | この教材専用のPython環境（仮想環境）を作る |
| `source .venv/bin/activate` | 仮想環境を使い始める |
| `pip install -r requirements.txt` | 必要な道具をまとめてインストールする |
| `zensical serve` | 教材サイトを起動する |

ブラウザで <http://localhost:8000> を開きます。

**確認：** このページと同じ教材サイトが表示されれば成功です。

サイトを止めるときは、ターミナルで`Ctrl`＋`C`を押します。

!!! question "考えてみよう　`B01-START-003-Q1`"

    STEP 1のForkと、STEP 2のCloneは、どちらも「コピー」でした。

    2つのコピーは、**どこからどこへ**コピーしたのでしょうか。それぞれ説明してください。

### STEP 6：作業フォルダをVS Codeで開く

VS Codeのメニューから「ファイル」→「フォルダーを開く」を選び、`ultimate-it-hands-on`の中の<strong><code>1-workspace</code></strong>フォルダを開きます。教材全体ではなく、作業フォルダだけを開くのがポイントです。左側には、あなたが作るものと演習のデータだけが並びます。

**確認：** 左側（エクスプローラー）に`README.md`、`check.py`、`progress`などが表示されれば成功です。

VS Codeの「ターミナル」→「新しいターミナル」で開いたターミナルは、最初から`1-workspace`の中にいます。演習のコマンドは、このターミナルで実行します。

| 作業フォルダにあるもの | 意味 |
|---|---|
| `check.py` | 演習の動作確認をする（`python check.py 問題ID`） |
| `progress/` | あなたの学習メモを書く場所（GitHubには送られない） |
| `02-os/`などの番号付きフォルダ | 章ごとの作業場所。章の番号と名前は、教材サイトの章と同じ |

番号付きのフォルダは、レッスンを進めながら、あなたが作っていきます。最初から置いてあるのは、演習に必要なデータ（`02-os/sandbox`など）だけです。

## 2回目からの始め方

次に学習するときは、ターミナルで次を実行します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
```

VS Codeでは、「ファイル」→「最近使用した項目を開く」から`1-workspace`を開けます。教材サイトは、公開されているサイトで読めば十分です。自分のパソコンで起動したいときは、別のターミナルで次を実行します。

```bash
cd ~/ultimate-it-hands-on
source .venv/bin/activate
zensical serve
```

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `git clone`で`Repository not found` | URLのユーザー名が自分のものになっているか。Forkが済んでいるか |
| `pip install`で`externally-managed-environment` | `source .venv/bin/activate`を実行したか |
| `zensical: command not found` | 仮想環境を有効にしたか（`source .venv/bin/activate`） |
| ブラウザで開けない | `zensical serve`を実行したターミナルを閉じていないか |

!!! essential "ここが大事"

    - リポジトリは、ファイルと変更の記録をまとめて保存する場所
    - Forkは「GitHub上で自分のアカウントへ」、Cloneは「GitHubから自分のパソコンへ」のコピー
    - Forkは公開されるので、個人情報やメモは`progress/`に書く
