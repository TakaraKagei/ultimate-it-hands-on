---
id: B01-AIDEV-003
title: SkillとOutput style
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
  - title: "Claude Code Docs：Skills"
    url: "https://code.claude.com/docs/ja/skills"
  - title: "Claude Code Docs：出力スタイル"
    url: "https://code.claude.com/docs/ja/output-styles"
  - title: "Claude Code Docs：Hooks"
    url: "https://code.claude.com/docs/ja/hooks"
  - title: "Claude Code Docs：Subagents"
    url: "https://code.claude.com/docs/ja/sub-agents"
  - title: "Claude Code Docs：MCP"
    url: "https://code.claude.com/docs/ja/mcp"
  - title: "Claude Code Docs：Plugins"
    url: "https://code.claude.com/docs/ja/plugins/overview"
---

# SkillとOutput style

## このページでできるようになること

- Skillの役割と作り方を説明し、自分でSkillを作って呼び出せる
- Output styleの役割を説明し、組み込みのLearningスタイルを体験できる
- CLAUDE.md・Skill・Output styleなどの使い分けを説明できる

## このレッスンで使うファイル

このレッスンでは、作業フォルダ（`1-workspace`）のファイルは使いません。

## まずイメージをつかもう

料理にたとえると、次のようになります。

- **CLAUDE.md**：お店の基本ルール。いつも頭に入れておく
- **Skill**：料理ごとのレシピ。その料理を作るときだけ開く
- **Output style**：接客のしかた（ていねいに、手短に、など）。すべての会話に効く

```mermaid
flowchart LR
  subgraph いつも
    M["CLAUDE.md<br>何を知っているべきか"]
    O["Output style<br>どう応答するか"]
  end
  subgraph 必要なときだけ
    S["Skill<br>特定の作業の手順"]
  end
  M --> C["Claude"]
  O --> C
  S -. "/名前 で呼ぶ<br>または自動で" .-> C
```

この教材の答え合わせも、`.claude/skills/tutor/SKILL.md`という**Skill**で動いています。

## 仕組みを知ろう

### Skill

Skillは、くり返し使う作業の手順や知識を、1つのフォルダにまとめたものです。

| 置き場所 | 誰に効くか |
|---|---|
| `~/.claude/skills/<名前>/SKILL.md` | 自分の、すべてのプロジェクト |
| `.claude/skills/<名前>/SKILL.md` | そのプロジェクトの全員（Gitで共有） |

`SKILL.md`は、上の`---`で囲んだ部分（フロントマター）に情報を書き、その下に手順を書きます。

```markdown title="一般形"
---
name: スキルの名前
description: 何をするスキルか（Claudeが、使うかどうかを決めるときに読む）
設定の名前: 値
---

手順の文（Markdownで書く。$ARGUMENTS の所に、呼び出したときの引数が入る）
1. 番号付きの手順（数字と . と空白1つ）
2. 番号付きの手順
```

`---`の間は、YAML（DEVOPS-002）の`キー: 値`の形です。たとえば、次のようになります。

```markdown
---
name: explain-simple
description: コードを初学者向けにやさしく説明する。
disable-model-invocation: true
---

指定されたファイル（$ARGUMENTS）のコードを、次の順で説明する。
...
```

| 項目 | 意味 |
|---|---|
| `name` | 呼び出すときの名前（`/explain-simple`） |
| `description` | 何をするSkillか。Claudeは、これを見て自動で使うかどうかを決める |
| `disable-model-invocation: true` | Claudeが自動で使わないようにし、`/名前`で呼んだときだけ使う |
| `$ARGUMENTS` | `/explain-simple scores.py`の`scores.py`の部分に置き換わる |

1つのSkillには、1つの目的だけを持たせます。大きくなりすぎたら分けます。

### Output style

Output styleは、Claudeの口調・説明の量・応答の形を、会話全体で切り替える機能です。

| 組み込みのスタイル | 変わること |
|---|---|
| Default | 標準 |
| Concise | 結果から先に、短く答える |
| Explanatory | 「Insight」という短い解説を加える |
| Learning | 解説に加えて、コードの一部を**あなたに書かせる**（`TODO(human)`という印を付けて待つ） |
| Proactive | 細かいことは聞かずに、作業をどんどん進める |

`/output-style 名前`で切り替えられます（例：`/output-style learning`）。選んだスタイルは`.claude/settings.local.json`に保存されます。

自分用のスタイルは、`~/.claude/output-styles/`にMarkdownのファイルを置いて作ります。スタイルのファイルはClaude Codeの起動時に読まれるので、作ったら起動し直します。

### 使い分け

| やりたいこと | 使うもの |
|---|---|
| プロジェクトの決まり・コマンドを知っていてほしい | CLAUDE.md |
| 特定の作業（レビュー、説明）の手順を、必要なときだけ使いたい | Skill |
| すべての応答の口調や長さを変えたい | Output style |
| 何をしてよいか（権限）を決めたい | settings.json |

### 中級以降で使う機能

| 機能 | 役割 |
|---|---|
| ☆Rules（`.claude/rules/`） | ファイルの種類や場所ごとのルール。関係するファイルを触るときだけ読まれる |
| ☆Hooks | 決まったタイミング（ファイルの編集の後など）で、**必ず**コマンドを実行する仕組み。指示ではなく、Claude Codeそのものが実行する |
| ☆Subagents | 別の会話で、特定の作業を任せる助手。結果の要約だけが戻ってくる |
| ☆MCP | 外部の道具やデータ（データベース、Webサービス）をつなぐ共通の決まり（AIML-004） |
| ☆Plugins | Skill・Hooks・設定などをまとめて配布する仕組み |

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>Skill | くり返し使う作業の手順や知識をまとめたもの。`/名前`で呼べる |
| <span class="term-star">★</span>Output style | 応答の口調・長さ・形を、会話全体で切り替える機能 |
| ☆Rules / Hooks / Subagents / Plugins | 上の表を参照 |

## やってみよう

### STEP 1：自分のSkillを作る　`B01-AIDEV-003-H1`

自分のすべてのプロジェクトで使えるように、ホームフォルダにSkillを作ります。

```bash title="一般形"
code ファイル名   # VS Codeで、そのファイルを開く（なければ、新しいファイルとして開く）
```

```bash
mkdir -p ~/.claude/skills/explain-simple
code ~/.claude/skills/explain-simple/SKILL.md
```

`code`は、VS Codeでファイルを開くコマンドです。`code: command not found`と表示されることがあります。macOSでは、VS Codeで`Cmd`＋`Shift`＋`P`を押し、「Shell Command: Install 'code' command in PATH」を実行します。そのあと、ターミナルを開き直します。WSL2では、WindowsにVS Codeを入れてあれば、そのまま使えます。

VS Codeで、次のように書いて保存します。

```markdown
---
name: explain-simple
description: コードを初学者向けにやさしく説明する。
disable-model-invocation: true
---

指定されたファイル（$ARGUMENTS）のコードを、次の順で説明する。

1. このコードが何をするものか、1文で。
2. 関数ごとに、入力と出力と、している処理を、短く。
3. 初学者がつまずきそうな点を1つ。
4. 自分で動かして確かめるためのコマンドを1つ。

コードは書き換えない。
```

リポジトリのフォルダでClaude Codeを起動して、呼び出します。

```text
/explain-simple 1-workspace/15-aidev/sandbox/scores.py
```

**確認：** Skillに書いた1〜4の順で説明が返ってくれば成功です。

### STEP 2：Learningスタイルを体験する　`B01-AIDEV-003-H2`

作業の前に、今の状態を確認しておきます（`git status`で何も変わっていないこと）。

```text
/output-style learning
```

続けて、次のように頼みます。

```text
1-workspace/15-aidev/sandbox/scores.py の average 関数を、空のリストのときは 0 を返すように直したいです。
```

Claudeが`TODO(human)`の印を付けて、あなたに一部を書くように頼んできたら、そこを自分で書いて、Claudeに伝えます。

終わったら、スタイルを元に戻し、ファイルも元に戻します。

```text
/output-style default
```

```bash
git restore 1-workspace/15-aidev/sandbox/scores.py
```

**確認：** Learningスタイルで、自分でコードの一部を書く体験ができれば成功です。

!!! question "考えてみよう　`B01-AIDEV-003-Q1`"

    次のことをしたいとき、CLAUDE.md・Skill・Output style・settings.json・Hooksのどれを使うのがよいでしょうか。理由も答えてください。

    1. プルリクエストをレビューするときの観点（セキュリティ、テストなど）を、レビューを頼むときだけ使いたい
    2. どの会話でも、まず図で説明してから文章で説明してほしい
    3. Claudeがファイルを書き換えたら、毎回**必ず**自動で整形のコマンドを実行したい
    4. このプロジェクトでは、Claudeに`rm`コマンドを使わせたくない

## やってみよう（任意）：自分のOutput styleを作る

```bash
mkdir -p ~/.claude/output-styles
code ~/.claude/output-styles/diagram-first.md
```

Output styleのファイルも、Skillと同じ形です。

```markdown title="一般形"
---
name: スタイルの名前
description: どんなスタイルか
keep-coding-instructions: true か false
---

Claudeに守ってほしい、返事の書き方
```

たとえば、次のように書いて保存します。

```markdown
---
name: Diagram first
description: 図を先に描いてから、日本語で短く説明する
keep-coding-instructions: true
---

コードや仕組みを説明するときは、最初に Mermaid の図を描き、そのあとで日本語で短く説明する。
1回の返事で説明することは、3つまでにする。
```

`keep-coding-instructions: true`は、Claude Codeが本来持っている「コードを書くときの指示」を残す、という設定です。保存したらClaude Codeを起動し直し、`/output-style`で一覧を表示して、`Diagram first`を選びます。

## Claudeと答え合わせしよう

```text
B01-AIDEV-003-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - CLAUDE.mdは「いつも知っていること」、Skillは「必要なときに開くレシピ」、Output styleは「話し方」
    - Skillは`SKILL.md`に、目的を1つにしぼって書く
    - 「必ず実行したい」ことは、指示ではなくHooksで行う（中級）

## よくあるつまずき

| 症状 | 原因と対処 |
|---|---|
| `/explain-simple`が見つからない | フォルダ名とファイル名（`SKILL.md`は大文字）を確認し、Claude Codeを起動し直します |
| 作ったOutput styleが一覧に出ない | Claude Codeを起動し直します。ファイルの置き場所も確認します |

!!! next "次のレベル"

    中級では、Hooks・Subagents・MCPを実際に設定し、チームで使うSkillを作ります。
