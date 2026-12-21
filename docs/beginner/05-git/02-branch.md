---
id: B01-GIT-002
title: ブランチとマージ
level: 初級
area: Git・GitHub
required: true
time_min: 55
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

`exercises/beginner/git/002/starter/git_peek.py`の`____`を書き換えます。

- TODO 1：`current_branch`　`.git/HEAD`から、今いるブランチの名前を取り出す
- TODO 2：`branch_commit`　ブランチのファイルから、コミットのハッシュを読む
- TODO 3：`read_commit`　コミットの`parent`（1つ前のコミット）を取り出す

```bash
cd ~/ultimate-it-hands-on
source .venv/bin/activate
python exercises/beginner/git/002/check.py
python exercises/beginner/git/002/starter/git_peek.py ~/git-practice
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

!!! next "次のレベル"

    中級では、`git rebase`で履歴を整える方法や、チームでのブランチの運用ルールを学びます。
