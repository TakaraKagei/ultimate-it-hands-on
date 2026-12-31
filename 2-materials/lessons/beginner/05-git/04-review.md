---
id: B01-GIT-004
title: コードレビューと最初のセキュリティ
level: 初級
area: Git・GitHub
required: true
time_min: 50
cost: 無料
env: [macOS, Linux, WSL2, ブラウザ]
checked: 2026-12-21
versions:
  git: "2.54"
sources:
  - title: "GitHub Docs：プルリクエストで提案された変更をレビューする"
    url: "https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/reviewing-proposed-changes-in-a-pull-request"
  - title: "Git Documentation：gitignore"
    url: "https://git-scm.com/docs/gitignore"
  - title: "GitHub Docs：コマンド ラインからのプッシュ保護の操作"
    url: "https://docs.github.com/ja/code-security/secret-scanning/working-with-secret-scanning-and-push-protection/working-with-push-protection-from-the-command-line"
---

# コードレビューと最初のセキュリティ

## このページでできるようになること

- PRの差分を読んで、変更の内容を説明できる
- 不具合・分かりにくさ・テスト不足を見つけて、レビューコメントを書ける
- レビューを受けて修正し、再チェックしてマージできる
- 秘密情報をGitHubに上げないための基本を説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `05-git/04-review/shopping.py` | 最初から置いてある。読む・実行する |

## まずイメージをつかもう

作文を提出する前に、友達に読んでもらうと、自分では気づかなかった誤字や分かりにくいところが見つかります。

**コードレビュー**は、変更をほかの人に読んでもらい、問題がないか確かめることです。この演習では、1人で2つの役を交代で演じます。

```mermaid
flowchart LR
  A["修正者役<br>変更をPushしてPRを作る"] --> B["レビュアー役<br>差分を読んでコメント"]
  B --> C["修正者役<br>直して再Push"]
  C --> D["レビュアー役<br>確かめてマージ"]
```

## 仕組みを知ろう

### レビューで見るところ

| 観点 | 例 |
|---|---|
| 仕様どおりに動くか | 「5000円以上」なのに、5000円ちょうどが対象外になっていないか |
| 分かりやすいか | 変数名が`t`や`x`だけで、意味が分からなくないか |
| テストがあるか | 新しい機能を確かめるテストが足りているか |
| 安全か | パスワードやキーがコードに書かれていないか |

### よいレビューコメント

- 問題の場所と理由を書く（「`>`だと5000円ちょうどが割引されません。仕様は5000円以上です」）
- 直し方の提案があれば添える
- 人ではなく、コードについて書く

## 最初のセキュリティ

パスワードやAPIキー（サービスを使うための秘密の鍵）などの**秘密情報**を、GitHubに上げてはいけません。公開リポジトリは世界中の誰でも見られます。悪い人は、公開されたキーを自動で探しています。

### 秘密情報の置き場所

| やり方 | 説明 |
|---|---|
| `.env`ファイルに書く | 秘密情報は、コードとは別の`.env`ファイルに書く |
| `.gitignore`に書く | Gitで記録しないファイルを`.gitignore`に書く。この教材では`.env`が登録済み |
| コードでは環境変数から読む | `os.environ.get("COUPON_API_KEY")`のように読む（02章の環境変数） |

```mermaid
flowchart LR
  E[".env<br>COUPON_API_KEY=…"] -->|".gitignore で除外"| X["コミットされない<br>GitHub に上がらない"]
  C["コード<br>os.environ.get で読む"] -->|"git push"| G["GitHub"]
  E -.->|"実行するときに<br>環境変数として渡す"| C
```

```bash title="一般形"
git check-ignore -v ファイル名   # そのファイルが記録対象外か、どの設定の何行目で外れているかを表示する
```

この教材で、`.env`がGitの記録対象外になっているか確かめてみましょう。

```bash
cd ~/ultimate-it-hands-on
git check-ignore -v .env
```

**確認：** 次のように表示されれば、`.gitignore`の15行目のルールで、`.env`は記録されません。

```text
.gitignore:15:.env    .env
```

### もしPushしてしまったら

1. **すぐにそのキーを無効にする**（サービスの管理画面で削除し、新しいキーを作る）
2. コードから消して、`.env`と環境変数に移す

コミットを消しても、履歴やコピーに残っている可能性があります。いちばん大事なのは、漏れたキーを使えなくすることです。

GitHubには、よく知られたサービスのキーの形をPushの前に見つけて止める仕組み（プッシュ保護）もあります。ただし、すべてを見つけてくれるわけではありません。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>レビュー（Review） | 変更をほかの人が読んで、問題がないか確かめること |
| <span class="term-star">★</span>秘密情報 | パスワードやAPIキーなど、他人に知られてはいけない情報 |
| ☆.gitignore | Gitで記録しないファイルを書いておくファイル |
| ☆.env | 秘密情報などの設定を書いておくファイル。Gitには記録しない |

## やってみよう　`B01-GIT-004-H1`

### STEP 1：レビュー用のブランチを作り、変更を適用する（修正者役）

```bash
cd ~/ultimate-it-hands-on
git switch main
git pull
git switch -c review/B01-GIT-004
python 1-workspace/05-git/04-review/apply.py
```

`apply.py`は、「クーポン割引を追加する」という変更を、`1-workspace/05-git/04-review/shopping.py`に加えます。

**確認：** `✅ レビューしてもらう変更を適用しました。`と表示されれば成功です。

```bash
git diff
git commit -am "5000円以上で10%引きのクーポンを追加"
git push -u origin review/B01-GIT-004
```

前のレッスンと同じ手順で、PRを作ります（**宛先は自分のFork**）。テンプレートの「今の役割」は「修正者」にチェックします。

### STEP 2：差分を読んでレビューする（レビュアー役）

PRの「Files changed」タブを開きます。

!!! question "レビューしよう　`B01-GIT-004-R1`"

    この変更の仕様は「合計が5000円以上なら10%引き」です。差分を読んで、問題点をできるだけ多く見つけてください。

    見つけた問題は、問題のある行の左の`+`ボタンを押して、レビューコメントとして書き込みます。

自動チェックの結果（❌）と、「Details」の`check.py`の出力も見てみましょう。

!!! info "補足"

    GitHubでは、自分のPRを「Approve（承認）」できません。1人で練習するときは、コメントだけで進めます。

### STEP 3：修正して再Pushする（修正者役）

VS Codeで`05-git/04-review/shopping.py`を開き、レビューコメントに沿って直します。直したら、作業フォルダに移動して確かめます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-GIT-004-H1
```

**確認：** 次のように表示されれば成功です。

```text
✅ 1 合計金額
✅ 2 5000円以上は10パーセント引き
✅ 3 5000円未満は割引なし
✅ 4 キーをコードに書いていない

合格：4/4。Claudeと答え合わせをしてみよう。
```

```bash
git commit -am "レビューの指摘を修正"
git push
```

### STEP 4：再レビューしてマージする（レビュアー役）

PRの画面を開き直すと、新しいコミットが追加され、自動チェックがもう一度実行されます。✅になり、コメントの指摘が直っていることを確かめたら、マージします。

!!! question "考えてみよう　`B01-GIT-004-Q1`"

    今回の演習のキーはダミーです。もし本物のAPIキーを書いたままPushしていたら、どうなる可能性があるでしょうか。

    その場合、まず何をすべきでしょうか。「コミットを消せば大丈夫」ではない理由も考えてください。

## Claudeと答え合わせしよう

```text
B01-GIT-004-R1
私の考え：
（見つけた問題点を書く）
```

!!! essential "ここが大事"

    - レビューでは、仕様どおりか・分かりやすいか・テストがあるか・安全かを見る
    - 秘密情報はコードに書かない。`.env`に書き、`.gitignore`で記録対象外にする
    - 秘密情報をPushしてしまったら、まずそのキーを無効にする

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `apply.py`で「main では作業しません」 | `git switch -c review/B01-GIT-004`でブランチを作ったか |
| `apply.py`で「適用できませんでした」 | すでに適用済みかもしれない。`git diff main`で確かめる |
| レビューコメントの`+`ボタンが出ない | 「Files changed」タブを開き、行番号の上にマウスを乗せる |

!!! next "次のレベル"

    中級では、チームで決めるレビューの基準や、秘密情報を管理する専用のサービスを学びます。
