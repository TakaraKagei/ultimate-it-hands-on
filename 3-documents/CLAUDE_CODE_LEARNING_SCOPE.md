# Claude / Claude Code 学習範囲（初級 AIDEV章ほか）

## 1. 目的

Claudeを単に質問に答えるAIとして使うだけでなく、学習・調査・コード読解・開発を助ける道具として、自分の目的に合わせて使えるようになる。

ただし、AIに依存して自分で考えなくなることを避ける。AIの出力を読み、検証し、必要なら修正できることを重視する。

本教材はClaudeの有料プラン（Claude Codeを利用できるプラン）を前提とする。

## 2. 教材内での位置づけ

| 場所 | 扱う内容 |
|---|---|
| START章 | Claude Codeの起動、問題IDと自分の考えを渡して答え合わせする作法。仕組みの説明はしない。 |
| AIML章 | LLM、トークン、コンテキスト、ハルシネーション、AIエージェント、MCPの概念。 |
| **AIDEV章** | Claude Codeの仕組み・安全な使い方・設定・拡張機能を体系的に学び、自分好みの環境を作る。 |
| CAP章 | Claude Codeを設計相談・レビュー・エラー調査の相棒として使う。 |

## 3. AIDEV章で学ぶ内容

### A. Claude Codeの基本と安全な使い方

- Claude Codeがローカルのプロジェクトやターミナルと連携するAIエージェントであること。
- リポジトリのルートで起動してプロジェクトを読ませる。
- 良いプロンプト：目的・条件・入力例・期待する形式を伝える。
- ファイル編集・コマンド実行には権限確認があること。権限モードの違い。
- Plan modeで、実行前に計画を確認する。
- 変更内容や差分を確認してから受け入れること。
- 会話を続ける・再開する・新しいセッションを開始する基本。
- 秘密情報や認証情報を入力しない。破壊的なコマンドや外部公開操作を確認せず実行しない。
- Claudeが作ったコードを自分で読み、公式ドキュメントやテスト結果で検証する。

### B. CLAUDE.md

- プロジェクトの目的、構成、開発ルールなど、毎回読み込んでほしい情報を記載する。
- 何でも詰め込まず、常に必要な短い指示だけを置く（公式は200行以内を推奨）。
- プロジェクト用と個人用の適用範囲。
- 長い手順・参照情報はSkillsに、ファイル種類ごとのルールは`.claude/rules/`に分ける考え方。
- 実際に小さな`CLAUDE.md`を作り、応答の違いを確認する。

### C. settings.json

- 設定ファイルがClaude Codeの動作や権限などを変えること。
- ユーザー共通（`~/.claude/settings.json`）、プロジェクト共有（`.claude/settings.json`）、プロジェクトローカル（`.claude/settings.local.json`）の違い。
- 共有してよい設定と個人専用の設定を区別する。
- 権限設定を安易に広げず、変更内容を確認する。
- JSONの構文エラーに注意する。

### D. Skills

- Skillが、再利用できる知識や作業手順をまとめた機能であること。`/名前`で呼び出せる。
- `SKILL.md`を使った基本的な構造。
- Claudeが自動で使う場合と、明示的に呼び出す場合があること（`disable-model-invocation`）。
- 小さなSkill（例：コードを初学者向けに説明する、PRレビューの観点を整理する）を自分で作る。
- Skillが大きくなりすぎないよう、目的を絞る。

### E. Output styles

- Claudeの口調・説明の量・応答形式をセッション全体で切り替える機能。
- 組み込みのLearningスタイル（Claudeが一部のコードを学習者に書かせる）を体験する。
- 自分用の出力スタイル（例：図を先に描く、日本語で簡潔に）を作る。
- CLAUDE.md（何を知っているべきか）とOutput style（どう応答するか）の違い。

### F. Git連携

- Claudeに差分を説明させる、コミットメッセージ案を作らせる、PRのレビューを依頼する。
- Claudeの提案を自分で検証してから採用する。

### G. 拡張機能の全体像（初級は紹介・体験まで）

| 機能 | 初級 | 中級 | 上級 |
|---|---|---|---|
| Rules（`.claude/rules/`） | 役割の紹介、このリポジトリの例を読む | パス別ルールを作る | |
| Hooks | このリポジトリにある完成済みのHookを読む（5分） | 自分で書く | ガードレール設計 |
| Subagents | 組み込みのSubagentを1回使ってみる | 自作する | 複数エージェントの協調・Dynamic workflows |
| MCP | 概念を図解で理解する | 既存のMCPサーバーを接続する | MCPサーバーを構築する |
| Plugins / Marketplaces | 概念のみ | 導入・管理する | 作成・配布する |
| CI/CDからのClaude Code利用 | – | – | 扱う |

### H. 自分好みの学習・開発環境を作る（AIDEV章のまとめ）

- CLAUDE.md＋settings.json＋Skill＋Output styleを組み合わせ、自分の学習スタイルに合う環境を作る。
- このリポジトリの`.claude/`（tutor Skill、authoring Skill、出力スタイル）を分解して読み、設計意図を説明する。

## 4. 初級の実践課題案

1. 曖昧な質問と、目的・条件・入力例を含む質問の結果を比較する。
2. 短いPythonコードを自分で説明してから、Claudeの説明と比較する。
3. Plan modeで計画を確認し、差分を読んでから変更を受け入れる。
4. リポジトリ内に`CLAUDE.md`を作り、説明の長さやコードの書き方の希望を設定する。
5. 共有設定と個人設定の違いを確認する。
6. 簡単なSkillを作り、`/名前`で呼び出す。
7. Learningスタイルを体験し、自分用の出力スタイルを作る。
8. このリポジトリの`.claude/`を読み、tutor Skillが何をしているか説明する。
9. Claudeが提案したコードや説明を公式資料・実行結果で検証する。

## 5. 現行仕様の確認先

Claude Codeの機能は更新が速いため、制作時点で必ず確認し、各ページに確認日とClaude Codeのバージョンを記載する。AIDEV章は四半期ごとに見直す。

以下は2026-12-21に存在を確認したページ。

- Overview: https://code.claude.com/docs/en/overview
- Extend Claude Code: https://code.claude.com/docs/en/features-overview
- CLAUDE.md / Memory / Rules: https://code.claude.com/docs/en/memory
- Settings: https://code.claude.com/docs/en/settings
- Permission modes: https://code.claude.com/docs/en/permission-modes
- Skills: https://code.claude.com/docs/en/skills
- Output styles: https://code.claude.com/docs/en/output-styles
- Hooks: https://code.claude.com/docs/en/hooks-guide
- Subagents: https://code.claude.com/docs/en/sub-agents
- MCP: https://code.claude.com/docs/en/mcp
- Plugins: https://code.claude.com/docs/en/plugins/overview
- CLI reference: https://code.claude.com/docs/en/cli-reference
- VS Code: https://code.claude.com/docs/en/vs-code

URLの有無・名称・内容は制作時に再確認し、古いページや移動済みのリンクを放置しない。
