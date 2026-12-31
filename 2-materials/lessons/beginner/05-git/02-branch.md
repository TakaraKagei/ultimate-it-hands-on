---
id: B01-GIT-002
title: ブランチとマージ
level: 初級
area: Git・GitHub
required: true
time_min: 70
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  git: "2.54"
sources:
  - title: "Pro Git（日本語版）：Git のブランチ機能"
    url: "https://git-scm.com/book/ja/v2"
  - title: "GitHub Docs：コマンド ラインを使用してマージ コンフリクトを解決する"
    url: "https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-using-the-command-line"
---

# ブランチとマージ

## このページでできるようになること

- ブランチが何のためにあるか説明できる
- ブランチを作って切り替え、マージできる
- コンフリクトを解消できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `05-git/02-branch/git_peek.py` | 自分で作る（`B01-GIT-002-H2`） |
| `~/git-practice/`（作業フォルダの外） | GIT-001で作った練習用のフォルダ |

## まずイメージをつかもう

ゲームで、「セーブデータをコピーして、別のルートを試す」ことがあります。うまくいかなくても、元のセーブデータは無事です。

Gitの**ブランチ**も同じです。`main`ブランチから枝分かれして、別の作業を進められます。うまくいったら、`main`に合流させます。合流させることを**マージ**と呼びます。

```mermaid
gitGraph
  commit id: "メモを作る"
  commit id: "みかん"
  branch add-banana
  checkout add-banana
  commit id: "バナナ"
  checkout main
  merge add-banana
```

図の見方：左から右へ時間が進みます。丸の1つ1つがコミット（変更の記録）、横の線の1本1本がブランチです。下の`add-banana`の線で「バナナ」を記録し、最後に上の`main`の線に合流（マージ）しています。

## 仕組みを知ろう

### なぜブランチを使うのか

- `main`はいつでも動く状態に保ち、作業中の変更はブランチで進める
- 複数の作業（機能追加と不具合修正など）を、混ぜずに同時に進められる
- チーム開発では、ブランチごとにプルリクエストを作ってレビューする（次のレッスン）

### コンフリクト

2つのブランチで、**同じファイルの同じ場所**を別々に変えると、Gitはどちらを残すか決められません。これを**コンフリクト**（衝突）と呼びます。人間がどちらを残すか決めて、直します。

### よく使うコマンド

| コマンド | 意味 |
|---|---|
| `git switch -c 名前` | 新しいブランチを作って切り替える |
| `git switch 名前` | ブランチを切り替える |
| `git branch` | ブランチの一覧（今いるブランチに`*`） |
| `git merge 名前` | 指定したブランチを、今のブランチに合流させる |

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>ブランチ（Branch） | 履歴を枝分かれさせて、別の作業を進める仕組み |
| <span class="term-star">★</span>マージ（Merge） | ブランチの変更を合流させること |
| <span class="term-star">★</span>コンフリクト（Conflict） | 同じ場所を別々に変えたために、自動で合流できない状態 |

## やってみよう　`B01-GIT-002-H1`

前のレッスンの`~/git-practice`を使います。

### STEP 1：ブランチで作業する

```bash
cd ~/git-practice
git switch -c add-banana
```

`memo.md`の最後に`- バナナ`を足して保存し、コミットします。

```bash
git add memo.md
git commit -m "バナナを追加"
```

### STEP 2：mainに戻って確かめる

```bash
git switch main
cat memo.md
```

!!! question "考えてみよう　`B01-GIT-002-Q1`"

    `main`に戻って`memo.md`を表示すると、「バナナ」の行はありましたか。

    ファイルは1つしかないのに、なぜ中身が変わったのでしょうか。

### STEP 3：マージする

```bash
git merge add-banana
cat memo.md
```

**確認：** `Fast-forward`と表示され、`memo.md`に「バナナ」の行が入っていれば成功です。`add-banana`の変更が`main`に合流しました。

!!! info "補足：Fast-forward"

    `main`に新しいコミットがない場合、Gitは`main`の位置を`add-banana`の先まで進めるだけで合流を終えます。これをFast-forward（早送り）と呼びます。

## コンフリクトを解消してみよう　`B01-GIT-002-R1`

わざとコンフリクトを起こします。

### STEP 1：2つのブランチで同じ場所を変える

```bash
git switch -c add-grape
```

`memo.md`の最後に`- ぶどう`を足して保存し、コミットします。

```bash
git commit -am "ぶどうを追加"
git switch main
```

`main`でも、`memo.md`の最後に`- もも`を足して保存し、コミットします。

```bash
git commit -am "ももを追加"
git merge add-grape
```

`-am`は「変更したファイルをまとめてステージしてコミットする」オプションです（新しいファイルには使えません）。

**確認：** 次のように表示されます。

```text
Auto-merging memo.md
CONFLICT (content): Merge conflict in memo.md
Automatic merge failed; fix conflicts and then commit the result.
```

### STEP 2：中身を見る

VS Codeで`memo.md`を開くと、次のようになっています。

```text
<<<<<<< HEAD
- もも
=======
- ぶどう
>>>>>>> add-grape
```

| 記号 | 意味 |
|---|---|
| `<<<<<<< HEAD`〜`=======` | 今いるブランチ（`main`）の内容 |
| `=======`〜`>>>>>>> add-grape` | マージしようとしたブランチの内容 |

!!! question "調べてみよう　`B01-GIT-002-R1`"

    1. このコンフリクトは、なぜ起きたのでしょうか。
    2. 「もも」と「ぶどう」の両方を残すには、どう直せばよいでしょうか。
    3. 直したあと、どのコマンドでマージを完了させればよいでしょうか。`git status`の表示をヒントにしてください。

### STEP 3：解消する

記号の行（`<<<<<<<`、`=======`、`>>>>>>>`）を消して、残したい内容だけにして保存します。

```bash
git add memo.md
git commit -m "add-grapeをマージ"
git log --oneline --graph
```

**確認：** `--graph`で、枝分かれして合流した線が表示されれば成功です。

## ブランチの正体を確かめよう　`B01-GIT-002-H2`

ブランチは、どこに保存されているのでしょうか。正体は、`.git/refs/heads/`の中にある小さなファイルで、中身はコミットのハッシュ1行だけです。`git`コマンドを使わずに、`.git`の中を直接読んで、`git log`のようなものを作ります。

`.git`の中では、ファイルが次のようにつながっています。作る関数は、この矢印を1つずつたどります。

```mermaid
flowchart TD
  H[".git/HEAD<br>ref: refs/heads/main"] -->|"current_branch"| B[".git/refs/heads/main<br>d3fdea3…"]
  B -->|"branch_commit"| C1["コミット d3fdea3<br>バナナを追加"]
  C1 -->|"read_commit の parent"| C2["コミット bf89a79<br>みかんを追加"]
  C2 -->|"parent"| C3["コミット b55731d<br>買い物メモを作る"]
  C3 -->|"parent なし"| E["log はここで終わる"]
```

### 設計で使う書き方を小さく試そう

01の`git_objects.py`で試した`Path`と`zlib`も使います。新しく使うものだけ、先に対話モードで試しておきます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

`パス.read_text()`は、ファイルの中身を文字列で読みます（`read_bytes()`はバイト列でした）。

```pycon
>>> from pathlib import Path
>>> (Path("02-os") / "sandbox" / "school" / "README.md").read_text()
'# 学校のファイル置き場\nclass-a と class-b の名簿があります。\n'
```

`文字列.removeprefix(前の部分)`は、文字列がその前の部分で始まっていれば、それを取り除いた文字列を返します。`文字列.splitlines()`は、文字列を1行ずつのリストに分けます。

```pycon
>>> "ref: refs/heads/main".removeprefix("ref: refs/heads/")
'main'
>>> "tree 1234\nparent abcd\nauthor taro".splitlines()
['tree 1234', 'parent abcd', 'author taro']
```

`partition`の結果はタプルなので、`[2]`で3つ目（区切りの後ろ）だけを取り出せます。

```pycon
>>> b"commit 180\0tree 1234".partition(b"\0")[2]
b'tree 1234'
```

f文字列で`{値:<10}`と書くと、10文字分の幅で左にそろえて表示します（`>`は右、`<`は左）。

```pycon
>>> f"[{'main':<10}]"
'[main      ]'
>>> f"[{'add-banana':<10}]"
'[add-banana]'
```

試し終わったら、`exit()`で対話モードを終わります。

### 書いてみよう

**作るファイル：** `05-git/02-branch/git_peek.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 05-git/02-branch
touch 05-git/02-branch/git_peek.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:05-git/02-branch/git_peek.py -->
**`05-git/02-branch/git_peek.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="05-git/02-branch/git_peek.py（ファイル全体の形）"
"""git コマンドを使わずに、.git フォルダを直接読んで、ブランチと履歴を表示するプログラム。"""
import sys
import zlib
from pathlib import Path


def current_branch(repo):
    """今いるブランチの名前を返す。"""
    ...  # 自分で書く


def branch_commit(repo, branch):
    """ブランチが指しているコミットのハッシュを返す。"""
    ...  # 自分で書く


def read_commit(repo, sha):
    """コミットを読み、(1つ前のコミットのハッシュ or None, メッセージ) を返す。"""
    ...  # 自分で書く


def log(repo, branch):
    """ブランチのコミットを、新しい順に (ハッシュ, メッセージ) のリストで返す（完成済み）。"""
    result = []
    sha = branch_commit(repo, branch)
    while sha:
        parent, message = read_commit(repo, sha)
        result.append((sha, message))
        sha = parent
    return result


if __name__ == "__main__":
    repo = Path("~/git-practice").expanduser()
    if len(sys.argv) > 1:                       # 調べるフォルダを指定されたら、そこにする
        repo = Path(sys.argv[1]).expanduser()
    branch = current_branch(repo)
    print(f"今いるブランチ：{branch}")
    for p in sorted((repo / ".git" / "refs" / "heads").iterdir()):
        print(f"  {p.name:<10} → {branch_commit(repo, p.name)[:7]}")
    print()
    print(f"{branch} の履歴：")
    for sha, message in log(repo, branch):
        print(f"  {sha[:7]} {message}")
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""git コマンドを使わずに、.git フォルダを直接読んで、ブランチと履歴を表示するプログラム。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `current_branch(repo)` | 今いるブランチの名前を返す。 |
    | `branch_commit(repo, branch)` | ブランチが指しているコミットのハッシュを返す。 |
    | `read_commit(repo, sha)` | コミットを読み、(1つ前のコミットのハッシュ（なければ `None`）, メッセージ) を返す。 |

4. 下準備の関数`log`は、形のとおりに打ち込みます。

5. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `current_branch`：`.git/HEAD` のファイルを読み、前後の空白・改行を取った文字を `head` とする
- `current_branch`：`head` は `"ref: refs/heads/main"` のような文字。最後の `"main"` の部分を返す（`removeprefix` が使える）
- `branch_commit`：`.git/refs/heads/<ブランチ名>` のファイルを読み、前後の空白・改行を取って返す
- `read_commit`：`.git/objects/<最初の2文字>/<残り>` のファイルを読み、`zlib.decompress` で戻す。`partition(b"\0")` で見出しを除いた後ろを `decode()` して文字列にする
- `read_commit`：その文字列は、空の行（`"\n\n"`）の前が見出しの行、後ろがメッセージ。`partition("\n\n")` で分ける
- `read_commit`：見出しの行のうち、`"parent "` で始まる行があれば、その後ろのハッシュを `parent` にする（なければ None のまま）。メッセージは前後の空白を取って返す
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-GIT-002-H2
python 05-git/02-branch/git_peek.py ~/git-practice
```

```text
今いるブランチ：main
  add-banana → d3fdea3
  main       → d3fdea3

main の履歴：
  d3fdea3 バナナを追加
  bf89a79 みかんを追加
  b55731d 買い物メモを作る
```

ハッシュは人によって違います。R1でコンフリクトを解消した人は、マージのコミットも表示されます。マージのコミットには`parent`が2つありますが、このプログラムは1つ目だけをたどります。`git log --oneline`と比べてみましょう。

コミットは「1つ前のコミット」を指していて、それをたどると最初のコミットまで戻れます。ブランチは、その列の先頭を指す「しおり」にすぎません。だから、ブランチを作るのは一瞬で終わります。

**確認：** `check.py`で3/3になり、`git log --oneline`と同じ履歴が表示されれば成功です。

## Claudeと答え合わせしよう

```text
B01-GIT-002-R1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - ブランチで作業を分ければ、`main`を壊さずに変更を試せる
    - マージで、ブランチの変更を合流させる
    - コンフリクトは「同じ場所を別々に変えた」知らせ。人間がどちらを残すか決めて直す

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| ブランチを切り替えられない | まだコミットしていない変更がないか。`git status`で確かめる |
| コンフリクトの直し方が分からなくなった | `git merge --abort`で、マージする前の状態に戻せる |

## 片付け

練習用のフォルダは、このあと使いません。残しておいても、消してもかまいません。

```bash
cd ~
rm -rf ~/git-practice
```

`rm -rf`は、フォルダを中身ごと（`-r`）、確かめずに（`-f`）消します。消したものはゴミ箱に入らず、戻せません。消す場所をよく確かめてから実行します。

!!! next "次のレベル"

    中級では、`git rebase`で履歴を整える方法や、チームでのブランチの運用ルールを学びます。
