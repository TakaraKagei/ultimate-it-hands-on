---
id: B01-CAP-005
title: GitHubで仕上げよう
level: 初級
area: 総合プロジェクト
required: true
time_min: 35
cost: 無料
env: [macOS, Linux, WSL2, ブラウザ]
checked: 2026-12-21
sources:
  - title: "GitHub Docs：プルリクエストをマージする"
    url: "https://docs.github.com/ja/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request"
---

# GitHubで仕上げよう

## このページでできるようになること

- 作ったアプリを、プルリクエスト・自動テスト・レビューの流れで仕上げられる
- 公開する前に、自分でセキュリティと品質を確かめられる
- 初級全体をふりかえり、自分の言葉で説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `17-cap/app/` | CAP-002〜004で作ったアプリ。GitHubに送る |

!!! mydiagram "今回の構成図"

    17章の最初に描いた自分の構成図（`17-cap/01-design/architecture.drawio`）を開いて、横に置こう。

    - 今回は、図の全体をGitHubに置いて仕上げます
    - 図に、GitHub（リポジトリ）を描き足そう

## まずイメージをつかもう

```mermaid
gitGraph
  commit id: "main"
  branch cap-notes-app
  commit id: "データベースの層"
  commit id: "API"
  commit id: "画面"
  commit id: "README"
  checkout main
  merge cap-notes-app id: "PRをマージ"
```

CAP-002から、`cap-notes-app`ブランチで3つのコミットを重ねてきました。最後に、説明書（README）を書き、プルリクエストで`main`にまとめます。

## やってみよう

### STEP 1：READMEを書く　`B01-CAP-005-H1`

`17-cap/app/README.md`を作り、次の内容を自分の言葉で書きます。

見出しや箇条書きの書き方は、00章04のノートと同じMarkdownです。コマンドは、次のように、3つの`` ` ``（バッククォート）の行ではさんで書くと、そのまま表示されます。

````markdown title="一般形"
```bash
コマンド
```
````

```markdown
# 学習メモアプリ

（何をするアプリか、1〜2文）

## 動かし方

（サーバーの起動のしかたと、開くURL）

## しくみ

（画面・API・データベースの3つの層が、それぞれ何をしているか）

## API

（GET と POST の /api/notes の説明）
```

### STEP 2：公開前のセルフチェック　`B01-CAP-005-R1`

Pushする前に、自分で確かめます。

```bash title="一般形"
git log --oneline ブランチ名..HEAD   # そのブランチになくて、今のブランチにあるコミットだけを表示する
git diff ブランチ名 --stat           # そのブランチと比べて、変わったファイルの名前と、変わった行の数だけを表示する
```

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
git status
git log --oneline main..HEAD
git diff main --stat
```

| 確かめること | 方法 |
|---|---|
| 秘密情報（パスワード・APIキー）が入っていない | 差分を読む（11章） |
| `data/notes.db`がコミットに入っていない | `git diff main --stat`に`.db`がない |
| 3つのチェックがすべて合格 | `002`〜`004`の`check.py`を実行する |
| ブラウザで動く | CAP-004の3つの確認 |

```bash
python check.py B01-CAP-002-H1
python check.py B01-CAP-003-H1
python check.py B01-CAP-004-H1
```

続けて、Claude Codeにレビューを頼みます（AIDEV-004）。

```text
main ブランチとの差分（git diff main）をレビューしてください。
コードは書き換えないでください。
観点：セキュリティ（SQLインジェクション、XSS、秘密情報）、入力の確認、エラーのときの動き。
問題ごとに「どんな入力で」「何が起きるか」を書いてください。
```

指摘は、1つずつ自分で確かめます。直す必要があれば、自分で直してコミットします。

### STEP 3：プルリクエストを作ってマージする　`B01-CAP-005-H2`

```bash
git add 17-cap/app/README.md
git commit -m "Add README for notes app"
git push -u origin cap-notes-app
```

05章と同じように、あなたのForkでプルリクエストを作ります。

!!! warning "宛先を自分のForkに変える"

    「base repository」を、**あなたの名前/ultimate-it-hands-on**に変えてください。

PRの自動チェックで、`17-cap/02-database`〜`004`の`check.py`が実行されます。✅になったら、PRの説明に「セルフチェックで確かめたこと」と「Claudeのレビューで直したこと」を書いてから、マージします。

```bash
git switch main
git pull
```

**確認：** PRの自動チェックが✅になり、マージした後、ローカルの`main`にアプリが入っていれば成功です。

## 初級のふりかえり　`B01-CAP-005-Q1`

!!! question "説明してみよう　`B01-CAP-005-Q1`"

    あなたがブラウザで「記録する」を押してから、一覧に表示されるまでに起きることを、できるだけ詳しく説明してください。次の言葉をなるべく多く使いましょう。

    クライアント、サーバー、HTTP、POST、JSON、ステータスコード、ポート、SQL、トランザクション、プレースホルダー、ファイル、プロセス

## Claudeと答え合わせしよう

```text
B01-CAP-005-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - 公開する前に、秘密情報・不要なファイル・テスト・動作を自分で確かめる
    - プルリクエストで、自動テストとレビューを通してからマージする
    - 1つのアプリの中で、初級で学んだすべての分野がつながっている

!!! next "次のレベル"

    初級はここまでです。おつかれさまでした。中級では、このアプリをクラウドに公開したり、ログイン機能を付けたりしながら、各分野をより深く学びます。
