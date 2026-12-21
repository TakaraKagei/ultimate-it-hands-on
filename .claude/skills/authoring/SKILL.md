---
name: authoring
description: Ultimate IT Hands-on の教材を制作・修正するための制作ルール。制作者が明示的に呼び出したときだけ使う。
disable-model-invocation: true
argument-hint: "[作業内容（例：NET章を制作）]"
---

# 教材制作モード

これから、Ultimate IT Hands-on の教材を制作・修正する。CLAUDE.md の「先生役」の振る舞いは、このモードでは適用しない（ただし安全のルールは常に守る）。

## 最初に読むもの

1. `spec/DECISIONS.md`（決定事項）
2. `spec/PROJECT_RULES.md`（制作ルール・色・ID・分量の目安）
3. `spec/BEGINNER_SPEC.md`（初級編の仕様・リポジトリ構成）
4. `spec/BEGINNER_CURRICULUM.md`（章・用語★/☆）
5. `spec/LESSON_TEMPLATE.md`（ページと答え合わせファイルのテンプレート）
6. 作業に応じて `spec/CLAUDE_CODE_WORKFLOW_PROMPTS.md` の該当手順

## 制作の手順

1. 作業の範囲を確認する。一度に複数の章を作らない。
2. 公式ドキュメントを確認し、確認日・バージョン・出典を front matter に記録する。
3. テンプレートに沿ってページを書く（コードありは「読む → 実行 → 書く」の順）。
4. 問題ID（Q/H/R）ごとに `answers/` の答え合わせファイルを書く。
5. 演習があれば `exercises/.../`（`starter/`・`broken/`・`check.py`・`tests/`・`exercise.yml`）と、模範解答のコードを用意する。複数の演習で1つのフォルダを共有するときは、`exercise.yml` の `starter:` にそのパスを書く（例：CAP章）。
6. 新しいレッスンを `ids.yml` と `zensical.toml` の `nav` に登録する（`python tools/register_ids.py` と `python tools/build_nav.py`）。
7. 用語辞典 `docs/glossary/index.md` を作り直す（`python tools/build_glossary.py`。各レッスンの「覚えておく言葉」の表から自動で作るので、直接編集しない）。
8. コマンドとコードは実際に実行し、出力例は実行結果を使う。実行していないものは「未検証」と書く。

## 品質チェック（すべて通してから報告する）

```bash
source .venv/bin/activate
python tools/check_content.py
python tools/check_exercises.py
zensical build --strict
npm run lint        # textlint と markdownlint（初回は npm ci）
```

目で見て確かめる観点：

- 中学生にも読みやすいか／教材単体で手順を進められるか／情報過多でないか／実務で通用する正確さか
- 1ページ約2,500字以内、段落3行以内、図が最低1つ
- 色と枠の使い方が PROJECT_RULES.md 4章どおりか
- 片付け・よくあるつまずき・費用の記載があるか

## 報告

作ったもの、検証した結果（実行したコマンドと結果）、未検証の事項、次の作業候補を短く報告して止まる。push・公開はしない。

作業内容：$ARGUMENTS
