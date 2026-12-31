---
id: B01-START-002
title: 学習に使う道具をそろえよう
level: 初級
area: 学習の始め方
required: true
time_min: 20
cost: Claudeの有料プランが必要（それ以外は無料）
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
  claude-code: "2.1.353"
sources:
  - title: "Visual Studio Code"
    url: "https://code.visualstudio.com/"
  - title: "Python Downloads"
    url: "https://www.python.org/downloads/"
  - title: "Claude Code: Advanced setup"
    url: "https://code.claude.com/docs/en/setup"
---

# 学習に使う道具をそろえよう

!!! warning "Windowsを使っている人へ"

    このページの前に、付録の[WindowsでWSL2を準備する](05-windows-wsl.md)（`B01-START-005`）を済ませてください。このページのコマンドは、すべてWSL2のターミナルで実行します。

## このページでできるようになること

- ファイル・フォルダ・拡張子・ターミナルが何か説明できる
- 学習に使う5つの道具をインストールできる
- ターミナルで、今いる場所を確かめられる

## このレッスンで使うファイル

このレッスンでは、作業フォルダ（`1-workspace`）のファイルは使いません。

## まずイメージをつかもう

学習の道具は、5つだけです。

```mermaid
flowchart LR
  V["VS Code<br>ファイルを書く"] --- T["ターミナル<br>命令を打つ"]
  T --- G["Git / GitHub<br>変更を記録・共有する"]
  T --- P["Python<br>プログラムを動かす"]
  T --- C["Claude Code<br>相談相手"]
```

真ん中にいるのは**ターミナル**です。ほかの道具の多くは、ターミナルから動かします。

## 仕組みを知ろう

### ファイル・フォルダ・拡張子

パソコンの中のデータは、**ファイル**という単位で保存されます。文章、画像、プログラムは、どれもファイルです。

ファイルは**フォルダ**に入れて整理します。フォルダの中に、さらにフォルダを入れることもできます。ターミナルでは、フォルダを**ディレクトリ**と呼ぶことが多いです。

ファイル名の最後の`.`より後ろを**拡張子**と呼びます。`hello.py`の`.py`はPythonのプログラム、`notes.md`の`.md`はMarkdownの文章、という意味です。

### ターミナル

**ターミナル**は、文字で命令（コマンド）を打ってパソコンを操作する画面です。

ボタンを押す操作より難しく見えますが、正確で速く、同じ操作を何度でもくり返せます。サーバーやクラウドの操作では、ターミナルが主役です。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>ファイル（File） | データをひとまとまりで保存したもの |
| <span class="term-star">★</span>フォルダ / ディレクトリ | ファイルを入れる入れ物 |
| <span class="term-star">★</span>拡張子（Extension） | ファイルの種類を表す、名前の最後の部分 |
| <span class="term-star">★</span>ターミナル（Terminal） | 文字の命令でパソコンを操作する画面 |

## やってみよう

### STEP 1：VS Codeを入れる

[Visual Studio Codeの公式サイト](https://code.visualstudio.com/)からダウンロードして、インストールします。

**確認：** VS Codeを起動できれば成功です。

### STEP 2：ターミナルを開く

VS Codeのメニューから「ターミナル」→「新しいターミナル」を選びます。画面の下にターミナルが開きます。

!!! info "Windowsの人"

    VS Codeの左下から「WSLへの接続」を選んでから、ターミナルを開きます。ターミナルの先頭に`ユーザー名@...:~$`のような表示が出れば、WSL2の中にいます。

!!! question "考えてみよう　`B01-START-002-Q1`"

    これから`pwd`というコマンドを打ちます。`pwd`は「print working directory」の略です。

    何が表示されると思いますか。予想をメモしてから、次へ進みましょう。

### STEP 3：今いる場所を確かめる

この教材では、新しいコマンドを使う前に、**一般形**（そのコマンドの決まった形）を示します。英語や記号の所はそのまま打ち、日本語の所（`ディレクトリ名`など）を、自分の名前や値に置きかえます。`[ ]`で囲んだ所は、なくてもよい部分です（`[ ]`は打ちません）。`#`から後ろは説明のメモで、打ちません。

```bash title="一般形"
pwd                    # 今いるディレクトリの場所を表示する
ls [ディレクトリ名]    # ディレクトリの中身を一覧表示する（省くと、今いるディレクトリ）
mkdir ディレクトリ名   # ディレクトリを作る
```

ターミナルに次の3つのコマンドを、1行ずつ打って`Enter`を押します。

```bash
pwd
ls
mkdir uitho-test
```

| コマンド | 意味 |
|---|---|
| `pwd` | 今いるディレクトリの場所を表示する |
| `ls` | 今いるディレクトリの中身を一覧表示する |
| `mkdir uitho-test` | `uitho-test`という名前のディレクトリを作る |

もう一度`ls`を打ってみましょう。

**確認：** 一覧に`uitho-test`が増えていれば成功です。`pwd`の結果は、パソコンによって違います（例：`/Users/あなたの名前`）。

### STEP 4：Git と Python を入れる

```bash title="一般形"
コマンド名 --version   # そのコマンドのバージョンを表示する（入っているかの確認にも使う）
git --version          # Gitのバージョン
python3 --version      # Pythonのバージョン
```

ターミナルで、次のコマンドを打ちます。

```bash
git --version
python3 --version
```

バージョン番号が表示されれば、すでに入っています。表示されない場合は、次の方法でインストールします。

=== "macOS"

    - Git：`xcode-select --install`を実行し、表示される画面の指示に従う
    - Python：[Python公式サイト](https://www.python.org/downloads/)からインストーラーをダウンロードして実行する

=== "WSL2（Ubuntu）"

    ```bash title="一般形"
    sudo コマンド                   # 管理者の権限で実行する（パスワードを聞かれる）
    apt update                      # 入れられるソフトウェアの一覧を新しくする
    apt install -y パッケージ名     # ソフトウェアを入れる（-y は、確認に自動で「はい」と答える）
    ```

    ```bash
    sudo apt update
    sudo apt install -y git python3 python3-venv python3-pip
    ```

**確認：** `python3 --version`で`Python 3.12`以上が表示されれば成功です（この教材は3.14で確認しています）。

### STEP 5：GitHubのアカウントを作る

[GitHub](https://github.com/)で、無料のアカウントを作ります。

!!! warning "注意"

    GitHubのユーザー名は公開されます。本名や個人が特定できる名前は避けましょう。

### STEP 6：Claude Code を入れる

Claude Codeを使うには、Claudeの**有料プラン**（Pro以上）が必要です。無料プランでは使えません。

```bash title="一般形"
curl [オプション] URL       # URLの中身を取ってきて、表示する
コマンド1 | コマンド2      # パイプ：コマンド1の出力を、コマンド2に渡す
bash                       # 受け取ったスクリプトを実行する
```

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

`-fsSL`は、`curl`の4つの指定をまとめて書いたものです。失敗したら止まる（`-f`）、進み具合を表示しない（`-s`）、それでもエラーは表示する（`-S`）、移動先があればついていく（`-L`）、という意味です。

このコマンドは、`curl`でインストール用のプログラム（スクリプト）をインターネットから取ってきて、`|`（パイプ）で`bash`に渡して実行します。インターネットから取ってきたスクリプトを実行するのは、配っている相手を信頼できるときだけにしましょう。ここでは、Claude Codeの公式サイトに書かれている方法を使っています。

```bash title="一般形"
claude --version   # Claude Codeのバージョン
```

インストールが終わったら、**ターミナルを開き直して**、次を実行します。

```bash
claude --version
```

**確認：** `2.1.353 (Claude Code)`のようにバージョン番号が表示されれば成功です（数字は時期によって変わります）。ログインは、`B01-START-004`で初めて起動するときに行います。

## 片付け

```bash title="一般形"
rmdir ディレクトリ名   # 空のディレクトリを削除する
```

STEP 3で作った練習用ディレクトリを削除します。

```bash
rmdir uitho-test
```

`rmdir`は、空のディレクトリを削除するコマンドです。

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `command not found`と表示される | インストールした後に、ターミナルを開き直したか |
| `claude`が見つからない | [Claude Code公式のトラブルシューティング](https://code.claude.com/docs/en/troubleshoot-install)を見る |
| `python3 --version`が3.12より古い | macOSはPython公式サイトから新しいバージョンを入れる。WSL2は、Ubuntu 24.04以降を使う（`wsl --install`で入るUbuntuは24.04以降） |

!!! essential "ここが大事"

    - ファイルはデータのまとまり、フォルダ（ディレクトリ）はその入れ物、拡張子はファイルの種類
    - ターミナルは、文字の命令でパソコンを操作する画面
    - `pwd`で今いる場所、`ls`で中身が分かる
