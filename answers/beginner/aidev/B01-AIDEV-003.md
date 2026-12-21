---
lesson: B01-AIDEV-003
checked: 2026-12-21
---

# B01-AIDEV-003 模範解答・答え合わせ観点

## B01-AIDEV-003-H1

### 確認ポイント

- `~/.claude/skills/explain-simple/SKILL.md`を作り、`/explain-simple`で呼び出せた
- Skillに書いた1〜4の順で説明が返ってきた
- `$ARGUMENTS`にファイル名が入ることを理解している

### よくある誤解

- フォルダ名と`name`を違うものにして混乱する → 「呼び出す名前は、どこで決まっている？」と聞く

## B01-AIDEV-003-H2

### 確認ポイント

- Learningスタイルで、Claudeが`TODO(human)`を付けて、一部を学習者に書かせることを体験した
- 自分で書いた部分について、Claudeから解説（Insight）を受け取った
- スタイルとファイルを元に戻した

## B01-AIDEV-003-Q1

### 模範解答

1. Skill。レビューを頼むときだけ使う手順なので、必要なときだけ読まれるSkillが向いている。いつも読まれるCLAUDE.mdに書くと、関係のない会話でも量（コンテキスト）を使う
2. Output style。すべての応答の形を変えたいので、会話全体に効くOutput styleが向いている
3. Hooks。「必ず」実行したいことは、Claudeへの指示（守るように努力する）ではなく、Claude Codeそのものが決まったタイミングで実行するHooksで行う
4. settings.jsonの`permissions.deny`（例：`"Bash(rm *)"`）。禁止したい操作は、権限で決める

### 必ず押さえる観点

- 「必要なときだけ」→Skill、「いつも」→CLAUDE.mdかOutput style
- 「必ず」→Hooks、「禁止」→settings.json。指示は守られない可能性がある

### よくある誤解

- 3をCLAUDE.mdに「整形して」と書く → 「Claudeが忘れたら、どうなる？必ず実行される仕組みはどれ？」と聞く

### 理解を深める追加質問

- このリポジトリの`tutor`は、なぜCLAUDE.mdに全部書かずにSkillに分けている？
