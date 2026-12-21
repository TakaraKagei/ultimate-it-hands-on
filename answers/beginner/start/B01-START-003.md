---
lesson: B01-START-003
checked: 2026-12-21
---

# B01-START-003 模範解答・答え合わせ観点

## B01-START-003-H1

課題：教材リポジトリをForkする（手順の課題）。

### 確認ポイント

- 学習者のGitHubに「ユーザー名/ultimate-it-hands-on」ができている
- Cloneしたフォルダで`git remote -v`を実行すると、`origin`が学習者のFork、`upstream`が`TakaraKagei/ultimate-it-hands-on`になっている
- 困っている場合は、どのSTEPで何が表示されたかを聞き、教材の「よくあるつまずき」に沿って確認する

## B01-START-003-Q1

問題：ForkとCloneは、それぞれどこからどこへのコピーか。

### 模範解答

- Fork：GitHub上の元の教材リポジトリ（TakaraKagei/ultimate-it-hands-on）から、GitHub上の自分のアカウントへのコピー
- Clone：GitHub上の自分のFork（自分のアカウントのリポジトリ）から、自分のパソコンへのコピー

### 必ず押さえる観点

- Forkは「GitHubの中」でのコピー、Cloneは「GitHubから手元のパソコン」へのコピー
- Cloneしたのは元の教材ではなく、自分のFork

### よくある誤解

- 「どちらもパソコンにコピーする」 → 「Forkした直後、あなたのパソコンにファイルは増えていた？」と聞く
- 「元の教材を直接Cloneした」 → 「`git clone`のURLには、誰のユーザー名が入っていた？」と聞く

### 理解を深める追加質問

- なぜ、元の教材を直接Cloneせずに、一度Forkしたのだと思う？（ヒント：自分の変更をGitHubに保存したいとき、元の教材に書き込めるだろうか）
