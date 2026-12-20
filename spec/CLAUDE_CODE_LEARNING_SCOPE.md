# 初級編に含めるClaude / Claude Code学習範囲

## 1. 目的

Claudeを単に質問に答えるAIとして使うだけでなく、学習・調査・コード読解・開発を助ける道具として、自分の目的に合わせて使えるようになる。

ただし、AIに依存して自分で考えなくなることを避ける。AIの出力を読み、検証し、必要なら修正できることを重視する。

## 2. 学習する内容

### A. 生成AI・LLMの基礎

- AI、機械学習、生成AI、LLMの関係。
- プロンプトとは何か。
- コンテキストとは何か。
- 具体的な条件・目的・入力例を渡すと回答が改善しやすいこと。
- ハルシネーションが起きる可能性。
- 回答を公式資料・コード実行・テストで検証すること。
- 機密情報や個人情報を不用意に入力しないこと。

### B. Claude Codeの基本

- Claude Codeがローカルのプロジェクトやターミナルと連携する開発ツールであること。
- リポジトリのルートで起動してプロジェクトを読ませる。
- ファイルの読み取り・編集・コマンド実行には権限確認が関係すること。
- 変更内容や差分を確認してから受け入れること。
- 会話を続ける・再開する・新しいセッションを開始する基本。
- Claudeが実行してよい操作と、ユーザーが確認すべき操作を区別する。

### C. CLAUDE.md

- プロジェクトの目的、構成、開発ルールなど、継続的に参照してほしい情報を記載する。
- 何でも詰め込まず、常に必要な短い指示を置く。
- 長い手順・専門的な参照情報はSkillsなどに分ける考え方を紹介する。
- プロジェクト用と個人用の適用範囲を理解する。
- 実際に小さな`CLAUDE.md`を作成し、Claudeの応答の違いを確認する。

### D. settings.json

- 設定ファイルがClaude Codeの動作や権限などを変えることを学ぶ。
- ユーザー共通設定、プロジェクト共有設定、プロジェクトローカル設定の違いを学ぶ。
- 代表例として`~/.claude/settings.json`、`.claude/settings.json`、`.claude/settings.local.json`の役割を扱う。
- JSONの基本構文と、設定ファイルの構文エラーに注意する。
- 共有してよい設定と個人専用の設定を区別する。
- 権限設定を安易に広げず、変更内容を確認する。
- 制作時点の公式ドキュメントで最新のファイル名・設定項目・優先順位を確認する。

### E. Skills

- Skillが、再利用できる知識や作業手順をまとめた機能であること。
- `SKILL.md`を使った基本的なSkillの構造を知る。
- 小さなSkill（例：コードを初学者向けに説明する、PRレビューの観点を整理する）を自分で作る。
- いつSkillを呼び出すか、Claudeが自動で利用する場合と明示的に呼び出す場合があることを知る。
- Skillが大きくなりすぎないよう、目的を絞る。
- 実際の仕様・frontmatter・配置場所は制作時点の公式ドキュメントで確認する。

### F. AIの安全な利用

- 秘密情報や認証情報を入力しない。
- 破壊的なコマンドや外部公開操作を確認せず実行しない。
- Claudeが作ったコードを自分で読み、動作を確認する。
- 公式ドキュメントやテスト結果を根拠にする。
- Claudeに任せる範囲と、自分が判断する範囲を分ける。

## 3. 初級では深掘りしない機能

以下はIT全体の地図の一部として名称と役割を紹介してもよいが、複雑な実装演習は中級以降に回す。

- Hooks
- Subagents
- MCPサーバーの構築・認証・ツール設計
- Plugins / Marketplacesの開発
- 高度な権限設計・組織ポリシー
- 複数エージェントの協調・大規模自動化
- CI/CDからClaude Codeを呼び出す高度な運用

## 4. 初級の実践課題案

1. 普通の質問と、目的・条件・入力例を含む質問の結果を比較する。
2. Claudeに短いPythonコードを読ませる前に、自分で処理を説明する。
3. Claudeにコードを説明させ、自分の説明と比較する。
4. リポジトリ内に`CLAUDE.md`を作り、説明の長さやコードの書き方の希望を設定する。
5. 共有設定と個人設定の違いを確認する。
6. 簡単なSkillを作り、指定した作業で呼び出す。
7. Claudeが提案したコードや説明を公式資料・実行結果で検証する。

## 5. 現行仕様の確認先

Claude Codeの機能は更新されるため、以下を制作時点で確認する。

- Overview: https://code.claude.com/docs/en/overview
- Extend Claude Code: https://code.claude.com/docs/en/features-overview
- CLAUDE.md / Memory: https://code.claude.com/docs/en/memory
- Settings: https://code.claude.com/docs/en/settings
- Skills: https://code.claude.com/docs/en/skills
- Hooks: https://code.claude.com/docs/en/hooks
- Subagents: https://code.claude.com/docs/en/sub-agents
- MCP: https://code.claude.com/docs/en/mcp
- CLI reference: https://code.claude.com/docs/en/cli-reference
- VS Code: https://code.claude.com/docs/en/vs-code

URLの有無・名称・内容は制作時に再確認し、古いページや移動済みのリンクを放置しない。
