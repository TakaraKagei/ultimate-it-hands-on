---
id: B01-AIDEV-002
title: CLAUDE.mdとsettings.json
level: 初級
area: AI開発ツール
required: true
time_min: 40
cost: 無料（Claudeの有料プランを使用）
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  claude-code: "2.1.353"
sources:
  - title: "Claude Code Docs：CLAUDE.md とメモリ"
    url: "https://code.claude.com/docs/ja/memory"
  - title: "Claude Code Docs：設定"
    url: "https://code.claude.com/docs/ja/settings"
---

# CLAUDE.mdとsettings.json

## このページでできるようになること

- CLAUDE.mdに何を書くか、どこに置くかを説明できる
- settings.jsonの3つの置き場所（設定スコープ）の違いを説明できる
- 自分専用の設定を作り、Gitで共有されないことを確かめられる

## このレッスンで使うファイル

このレッスンでは、作業フォルダ（`1-workspace`）のファイルは使いません。

## まずイメージをつかもう

新しいアルバイトの人へ、毎回同じ説明をするのは大変です。そこで、お店には「お店のルールブック」と「鍵や機械の使用許可のリスト」があります。

- **CLAUDE.md**：Claudeが毎回、最初に読むルールブック（プロジェクトの説明、よく使うコマンド、守るルール）
- **settings.json**：Claude Codeの動き方と、何をしてよいか（権限）の設定

```mermaid
flowchart TB
  S(["Claude Codeを起動"]) --> M["CLAUDE.md を読む<br>何を知っているべきか"]
  S --> J["settings.json を読む<br>何をしてよいか・どう動くか"]
  M --> W["作業する"]
  J --> W
```

このリポジトリにも`CLAUDE.md`があります。だから、問題IDを送るだけで、Claudeが答え合わせの先生役になってくれていたのです。

## 仕組みを知ろう

### CLAUDE.md

| 置き場所 | 誰に効くか | 書くもの |
|---|---|---|
| `~/.claude/CLAUDE.md` | 自分の、すべてのプロジェクト | 自分の好み（「日本語で答えて」など） |
| `./CLAUDE.md`（プロジェクトのフォルダ） | そのプロジェクトの全員（Gitで共有） | プロジェクトの説明、コマンド、ルール |
| `./CLAUDE.local.md` | 自分の、そのプロジェクトだけ（Gitで共有しない） | そのプロジェクトでの自分の好み |

書くときのコツ：

- 毎回必要な、短い指示だけを書く。公式のドキュメントでは、1つのファイルを200行より短くすることをすすめています。長いと、読むための量（コンテキスト）が増え、指示が守られにくくなります
- Claudeが自分で調べれば分かることより、**調べても分からないこと**（チームの決まりなど）を書く
- `/init`を実行すると、Claudeがプロジェクトを調べて、CLAUDE.mdのたたき台を作ってくれます

### settings.jsonと設定スコープ

| 設定スコープ | ファイル | 誰に効くか |
|---|---|---|
| ユーザー | `~/.claude/settings.json` | 自分の、すべてのプロジェクト |
| プロジェクト（共有） | `.claude/settings.json` | そのプロジェクトの全員（Gitで共有） |
| プロジェクト（ローカル） | `.claude/settings.local.json` | 自分の、そのプロジェクトだけ |

同じ項目が複数の場所にあるときは、ローカル → 共有 → ユーザーの順に優先されます（会社が管理する設定は、さらにその上）。`allow`などのリストは、上書きではなく**合わさります**。

```mermaid
flowchart TB
  MG["会社が管理する設定"] -->|"次に強い"| L[".claude/settings.local.json<br>自分・このプロジェクトだけ"]
  L -->|"次に強い"| P[".claude/settings.json<br>プロジェクトの全員"]
  P -->|"次に強い"| U["~/.claude/settings.json<br>自分・すべてのプロジェクト"]
```

設定ファイルは、JSON（WEB-003）で書きます。許可と禁止の設定は、次の形です。

```json title="一般形"
{
  "permissions": {
    "allow": ["ツール名(対象)", "ツール名(対象)"],
    "ask": ["ツール名(対象)"],
    "deny": ["ツール名(対象)"]
  }
}
```

`ツール名(対象)`は、`Bash(git status)`（`git status`のコマンド）や`Read(./.env)`（`.env`を読むこと）のように書きます。`*`は「何でもよい」という意味です（`Bash(python check.py *)`は、`python check.py`で始まるコマンド）。`allow`・`ask`・`deny`は、使うものだけを書けば十分です。

このリポジトリの`.claude/settings.json`の一部です。

```json
{
  "permissions": {
    "allow": [
      "Bash(python check.py *)",
      "Bash(git status)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)"
    ]
  }
}
```

| 項目 | 意味 |
|---|---|
| `allow` | 確認なしで許可する操作（動作確認と`git status`） |
| `ask` | 毎回確認する操作 |
| `deny` | 禁止する操作（`.env`ファイルを読むこと）。どのモードでも禁止される |

settings.jsonはJSON（WEB-003）なので、最後の要素の後ろにカンマを付けたり、`//`のコメントを書いたりすると、エラーになります。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>CLAUDE.md | Claudeが毎回最初に読む、プロジェクトの説明やルールのファイル |
| <span class="term-star">★</span>settings.json | Claude Codeの動き方や権限の設定ファイル |
| <span class="term-star">★</span>設定スコープ | 設定がどの範囲に効くか（ユーザー・プロジェクト共有・プロジェクトローカル） |

!!! question "考えてみよう　`B01-AIDEV-002-Q1`"

    次の4つは、どこに書くのがよいでしょうか。CLAUDE.md・CLAUDE.local.md・`~/.claude/CLAUDE.md`・settings.jsonから選び、理由も答えてください。

    1. このプロジェクトのテストは`pytest`で実行する
    2. 自分は、どのプロジェクトでも、説明を短くしてほしい
    3. このプロジェクトでは、Claudeに`git push`をさせない
    4. このプロジェクトで、自分だけ、コードの説明を図付きにしてほしい

## やってみよう

### STEP 1：CLAUDE.local.mdで応答を変える　`B01-AIDEV-002-H1`

まず、今のままで質問します。

```bash
cd ~/ultimate-it-hands-on
claude
```

```text
1-workspace/15-aidev/sandbox/scores.py の top 関数を説明して
```

答えを読んだら、Claude Codeを終了します（`/exit`）。VS Codeで、リポジトリのいちばん上のフォルダに`CLAUDE.local.md`というファイルを作り、次のように書きます。

```markdown
# 自分用の希望

- コードを説明するときは、最初に3行以内の要約を書いてから、詳しく説明する。
- 説明の最後に、自分で確かめるためのコマンドを1つ付ける。
```

もう一度Claude Codeを起動して、同じ質問をします。

**確認：** 2回目の答えが、要約から始まり、確かめるためのコマンドで終わっていれば成功です。

`CLAUDE.local.md`がGitで記録されないことも確かめます。

```bash
git check-ignore -v CLAUDE.local.md
```

```text
.gitignore:25:CLAUDE.local.md    CLAUDE.local.md
```

`.gitignore`で無視される設定になっているので、自分の好みを書いても、GitHubには送られません。

### STEP 2：自分専用の禁止ルールを作る　`B01-AIDEV-002-H2`

VS Codeで`.claude/settings.local.json`を作り（すでにあれば開き）、次のように書きます。

```json
{
  "permissions": {
    "deny": [
      "Bash(git push *)"
    ]
  }
}
```

Claude Codeで`/status`を実行し、`Setting sources`の行に`Project local settings`が入っていることを確かめます。

```bash
git check-ignore -v .claude/settings.local.json
```

**確認：** `/status`にローカルの設定が表示され、`git check-ignore`で無視されていることが確認できれば成功です。

!!! question "考えてみよう　`B01-AIDEV-002-Q2`"

    `.claude/settings.json`（共有）に、`"allow": ["Bash(*)"]`（すべてのコマンドを確認なしで許可）と書いて、GitHubに公開したとします。このリポジトリをForkして使う人に、どんな危険があるでしょうか。

## Claudeと答え合わせしよう

```text
B01-AIDEV-002-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - CLAUDE.mdは「何を知っているべきか」、settings.jsonは「何をしてよいか・どう動くか」
    - みんなで共有するものと、自分だけのもの（`.local`）を分ける
    - 権限は、必要な分だけ許可する。広く許可しない

## よくあるつまずき

| 症状 | 原因と対処 |
|---|---|
| 起動時に「Settings Error」と出る | JSONの書き方の間違い。カンマやかっこを確認します |
| CLAUDE.local.mdの内容が反映されない | Claude Codeをリポジトリのいちばん上のフォルダで起動したか確認します |

## 片付け

`CLAUDE.local.md`と`.claude/settings.local.json`は、そのまま使い続けてかまいません。いらなければ削除します。

!!! next "次のレベル"

    中級では、`.claude/rules/`でファイルの種類ごとにルールを分ける方法や、チームで共有する設定の設計を学びます。
