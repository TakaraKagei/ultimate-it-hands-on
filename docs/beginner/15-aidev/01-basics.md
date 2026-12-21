---
id: B01-AIDEV-001
title: Claude Codeの仕組みと安全な使い方
level: 初級
area: AI開発ツール
required: true
time_min: 35
cost: 無料（Claudeの有料プランを使用）
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  claude-code: "2.1.353"
sources:
  - title: "Claude Code Docs：概要"
    url: "https://code.claude.com/docs/ja/overview"
  - title: "Claude Code Docs：Permission modes"
    url: "https://code.claude.com/docs/en/permission-modes"
  - title: "Claude Code Docs：セキュリティ"
    url: "https://code.claude.com/docs/ja/security"
  - title: "Claude Docs：プロンプトエンジニアリングの概要"
    url: "https://platform.claude.com/docs/ja/build-with-claude/prompt-engineering/overview"
---

# Claude Codeの仕組みと安全な使い方

## このページでできるようになること

- Claude CodeがAIエージェントとして動く仕組みを説明できる
- 目的・条件・入力例・期待する形式を入れた、良いプロンプトを書ける
- 権限の確認、Plan mode、差分の確認を使って、安全に作業を任せられる

## まずイメージをつかもう

Claude Codeは、14章で学んだ**AIエージェント**です。ターミナルで動き、あなたのプロジェクトのファイルを読んだり、書き換えたり、コマンドを実行したりしながら、頼まれた作業を進めます。

```mermaid
flowchart LR
  U["あなた<br>プロンプト"] --> C["Claude<br>考える"]
  C --> T["道具を使う<br>ファイルを読む・書く<br>コマンドを実行"]
  T -- "書き換え・実行の前に" --> P{"権限の確認<br>あなたが許可"}
  P -- "許可" --> R["結果を見る"]
  R --> C
  C --> A["答え・変更の報告"]
  A --> U
```

道具を使えるということは、**ファイルを消す、外に送る、といった操作もできてしまう**ということです。そのため、Claude Codeは、書き換えやコマンドの実行の前に、あなたに許可を求めます。

## 仕組みを知ろう

### 良いプロンプト

LLMは、渡された情報（コンテキスト）だけをもとに答えます。あなたの頭の中にある「当たり前」は伝わりません。

| 入れるもの | 例 |
|---|---|
| 目的 | 「平均を計算する関数を、空のリストでも止まらないようにしたい」 |
| 条件 | 「Pythonの標準ライブラリだけで」「既存の関数名は変えない」 |
| 入力例 | 「`average([])`のとき」「`average([70, 80])`のとき」 |
| 期待する形式 | 「変更点を箇条書きで」「コードは変えずに、説明だけ」 |

### 権限モード

| モード | 何を確認なしで行うか |
|---|---|
| `default` | ファイルを読むことなど。書き換えやコマンドの実行の前には、毎回確認する |
| `acceptEdits` | ファイルの書き換えも、確認なしで行う |
| `plan`（**Plan mode**） | 読んで調べて、**計画を提案する**。計画を確認するまで、ファイルは書き換えない |

`Shift+Tab`で、モードを切り替えられます。初級のうちは`default`か`plan`を使い、何をしようとしているかを毎回確認しましょう。

ほかにも、確認をほとんど省くモードがありますが、仕組みをよく理解してから使うものです（初級では使いません）。

### 差分を確認する

Claudeがファイルを書き換えたら、受け入れる前に**差分**（変わったところ）を読みます。05章の`git diff`がそのまま使えます。気に入らなければ、`git restore`で元に戻せます。だからこそ、**作業の前にコミットしておく**と安心です。

### 会話を続ける・やり直す

| 操作 | 意味 |
|---|---|
| `claude -c`（`--continue`） | 直前の会話の続きから始める |
| `claude -r`（`--resume`） | 過去の会話を選んで再開する |
| `/clear` | 会話をリセットして、新しく始める |

話題が変わったら`/clear`で新しく始めると、関係のない過去の話（コンテキスト）に引っぱられにくくなります。

### 絶対にしないこと

- パスワード、APIキー、個人情報をプロンプトに入れない（SEC-004）
- 何をするか分からないコマンドを許可しない。特に、ファイルの削除、`git push`、外部への送信、お金がかかる操作
- Claudeが書いたコードを、読まずに受け入れない

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>Claude Code | ファイルの読み書きやコマンドの実行をしながら作業する、AIエージェント |
| <span class="term-star">★</span>権限（パーミッション） | Claudeが道具を使ってよいかどうかの決まり。書き換えや実行の前に確認する |
| <span class="term-star">★</span>Plan mode | 書き換える前に、調べて計画を提案するモード |

## やってみよう

練習用のファイル`exercises/beginner/aidev/sandbox/scores.py`を使います。まず、自分で読んでおきましょう。

### STEP 1：プロンプトを比べる　`B01-AIDEV-001-H1`

リポジトリのフォルダでClaude Codeを起動し、まず、あいまいな質問をします。

```bash
cd ~/ultimate-it-hands-on
claude
```

```text
scores.py を良くして
```

!!! warning "書き換えの許可を求められたら"

    この STEP では、まだ書き換えを許可しないでください。「No」を選び、何をしようとしたかだけを見ます。

次に`/clear`で会話をリセットし、条件を整えた質問をします。

```text
exercises/beginner/aidev/sandbox/scores.py の average 関数について質問です。
目的：空のリストを渡したときに、どうなるか知りたい。
条件：コードはまだ書き換えないで、説明だけしてください。
入力例：average([]) と average([70, 80])
形式：それぞれの結果と、その理由を箇条書きで。
```

**確認：** 2つの答えを比べて、違いを`progress/notes.md`に1〜2行で書けたら成功です。

!!! question "考えてみよう　`B01-AIDEV-001-Q1`"

    「`scores.py`を良くして」という質問は、なぜ良い答えを得にくいのでしょうか。目的・条件・入力例・期待する形式の4つを使って説明してください。

### STEP 2：Plan modeで計画を確認する　`B01-AIDEV-001-H2`

まず、今の状態を確認します（何も変わっていないこと）。

```bash
git status
```

Claude Codeで`/clear`してから、`Shift+Tab`を何回か押して、画面の下の表示がplan modeになったことを確かめます。そして、次のように頼みます。

```text
exercises/beginner/aidev/sandbox/scores.py の average 関数を、空のリストのときは 0 を返すように直したいです。計画を立ててください。
```

Claudeが計画を示したら、内容を読みます。

- どのファイルの、どこを変える計画か
- ほかの関数まで変えようとしていないか

計画に納得できたら受け入れ、変更を許可します。終わったら、自分で差分を読みます。

```bash
git diff exercises/beginner/aidev/sandbox/scores.py
```

差分を読んだら、元に戻します（このファイルは、次のレッスンでも使います）。

```bash
git restore exercises/beginner/aidev/sandbox/scores.py
git status
```

**確認：** 計画 → 許可 → `git diff`で差分の確認 → `git restore`で元に戻す、までできたら成功です。

!!! question "考えてみよう　`B01-AIDEV-001-Q2`"

    「毎回の確認が面倒なので、すべての操作を確認なしで許可したい」と思ったとします。どんな危険があるでしょうか。具体的な例を2つ挙げてください。

## Claudeと答え合わせしよう

```text
B01-AIDEV-001-Q2
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - Claude Codeは、道具を使って作業するAIエージェント。だから権限の確認がある
    - プロンプトには、目的・条件・入力例・期待する形式を入れる
    - Plan modeで計画を見て、`git diff`で差分を読んでから受け入れる

## よくあるつまずき

| 症状 | 原因と対処 |
|---|---|
| plan modeにならない | `Shift+Tab`を押すたびにモードが順番に変わります。画面の下の表示を見ながら押します |
| 思っていないファイルまで変わった | `git diff`で確認し、`git restore <ファイル名>`で戻します |
| 前の話題に引っぱられた答えが返る | `/clear`で会話をリセットします |

!!! next "次のレベル"

    中級では、テストを先に書いてからClaudeに実装を頼む進め方や、大きな作業を小さく分けて頼む方法を学びます。
