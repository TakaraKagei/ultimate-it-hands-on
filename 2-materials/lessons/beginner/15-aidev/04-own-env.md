---
id: B01-AIDEV-004
title: 自分好みの環境を作ろう
level: 初級
area: AI開発ツール
required: false
time_min: 60
cost: 無料（Claudeの有料プランを使用）
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  claude-code: "2.1.353"
sources:
  - title: "Claude Code Docs：よくあるワークフロー"
    url: "https://code.claude.com/docs/ja/common-workflows"
  - title: "Claude Code Docs：Skills"
    url: "https://code.claude.com/docs/ja/skills"
---

# 自分好みの環境を作ろう

## このページでできるようになること

- このリポジトリの`.claude/`を読み、それぞれの設計の意図を説明できる
- Claudeにコードレビューを頼み、指摘が正しいか自分で確かめられる
- Claudeを使って、差分の説明やコミットメッセージの案を作り、自分で判断して使える

## このレッスンで使うファイル

このレッスンでは、作業フォルダ（`1-workspace`）のファイルは使いません。

## まずイメージをつかもう

ここまで使ってきた答え合わせの仕組みは、次のファイルの組み合わせでできています。

```mermaid
flowchart TB
  M["CLAUDE.md<br>問題IDがあれば tutor の手順に従う"] --> T["skills/tutor/SKILL.md<br>答え合わせの進め方"]
  T --> A["2-materials/answers/…/B01-XXX-000.md<br>模範解答と観点"]
  S["settings.json<br>check.py は確認なし、.env は禁止"]
  O["output-styles/tutor.md<br>先生役の話し方"]
  AU["skills/authoring/SKILL.md<br>教材を作るときだけ"]
```

## 分解して読もう　`B01-AIDEV-004-Q1`

VS Codeで、次のファイルを読みます。

- `CLAUDE.md`
- `.claude/skills/tutor/SKILL.md`
- `.claude/skills/authoring/SKILL.md`
- `.claude/output-styles/tutor.md`
- `.claude/settings.json`

!!! question "読んで説明しよう　`B01-AIDEV-004-Q1`"

    1. `authoring`のSkillには`disable-model-invocation: true`があり、`tutor`のSkillにはありません。なぜこのように分けているのでしょうか。
    2. `tutor`のSkillは「正解をいきなり全文で示さない」と決めています。学習の教材として、なぜこの決まりが大事なのでしょうか。
    3. `settings.json`で`check.py`の実行を`allow`にしているのはなぜでしょうか。

## Claudeにレビューを頼もう　`B01-AIDEV-004-R1`

Claude Codeで、次のように頼みます。

```text
1-workspace/15-aidev/sandbox/scores.py をレビューしてください。
コードは書き換えないでください。
問題点ごとに、「どんな入力で」「何が起きるか」を書いてください。
```

Claudeの指摘を、**1つずつ自分で確かめます**。たとえば空のリストについての指摘は、次のコマンドを動かして確かめます。

```bash
cd ~/ultimate-it-hands-on
python -c "import sys; sys.path.insert(0, '1-workspace/15-aidev/sandbox'); import scores; print(scores.average([]))"
```

ファイルをそのまま実行して、出力も読みます。

```bash
python 1-workspace/15-aidev/sandbox/scores.py
```

```text
平均: 76.25
上位2つ: [95, 80]
元のデータ: [95, 80, 72, 58]
80点の評価: B
```

**確認：** Claudeの指摘それぞれについて、「確かめた方法」と「正しかったか」をこの章のノート（`progress/note_15.md`）に表で書けたら成功です。

| 指摘 | 確かめた方法 | 正しかった？ |
|---|---|---|
| （例）空のリストでエラー | `average([])`を実行 | ZeroDivisionErrorが出た |

## Git連携を試そう　`B01-AIDEV-004-H1`

1. 自分のブランチを作り（`git switch -c aidev-practice`）、`scores.py`の問題を1つ、**自分で**直します
2. Claudeに「今の差分を説明して」と頼み、自分の変更が正しく説明されるか確かめます
3. Claudeに「この変更のコミットメッセージの案を3つ出して」と頼みます
4. 案を読んで、自分の言葉に直してからコミットします

リポジトリのフォルダ（`~/ultimate-it-hands-on`）で作業するので、パスは`1-workspace/`から書きます。

```bash
cd ~/ultimate-it-hands-on
git switch -c aidev-practice
git add 1-workspace/15-aidev/sandbox/scores.py
git commit -m "（自分の言葉で決めたメッセージ）"
```

**確認：** コミットメッセージが、変更の内容を正しく表していれば成功です。終わったら`git switch main`で戻ります。

## 自分の環境をまとめよう　`B01-AIDEV-004-H2`

この章で作ったものを、この章のノート（`progress/note_15.md`）に表でまとめます。

| 作ったもの | 置き場所 | 目的 |
|---|---|---|
| CLAUDE.local.md | リポジトリのいちばん上 | 説明を要約から始めてもらう |
| … | … | … |

**確認：** 4つ以上の設定（CLAUDE.md・settings.json・Skill・Output styleのいずれか）について、置き場所と目的を書けたら成功です。

## Claudeと答え合わせしよう

```text
B01-AIDEV-004-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - 設定は、目的ごとに置き場所と仕組みを選ぶ
    - Claudeのレビューは「候補」。1つずつ実行して確かめる
    - コミットメッセージの案は、自分で読んで、自分の言葉で決める

!!! next "次のレベル"

    中級では、テストとHooksを組み合わせて、Claudeの変更を自動で確かめる仕組みを作ります。
