---
id: B01-GIT-001
title: Gitで変更を記録しよう
level: 初級
area: Git・GitHub
required: true
time_min: 55
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  git: "2.54"
sources:
  - title: "Pro Git（日本語版）"
    url: "https://git-scm.com/book/ja/v2"
  - title: "GitHub Docs：コミットメールアドレスを設定する"
    url: "https://docs.github.com/ja/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-email-preferences/setting-your-commit-email-address"
---

# Gitで変更を記録しよう

## このページでできるようになること

- Gitが何のための道具か説明できる
- 変更をステージしてコミットできる
- 履歴と差分を確かめられる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `05-git/01-commit/git_objects.py` | 自分で作る（`B01-GIT-001-H2`） |
| `~/git-practice/`（作業フォルダの外） | Gitの練習用に、自分で作るフォルダ（STEP 2） |

## まずイメージをつかもう

ゲームの「セーブ」を思い浮かべてください。セーブしておけば、失敗してもその時点に戻れます。

**Git**は、ファイルの変更を、セーブポイントのように記録していく道具です。このセーブポイントを**コミット**と呼びます。「いつ・誰が・何を・なぜ変えたか」が残るので、前の状態に戻したり、変更の理由を後から調べたりできます。

```mermaid
flowchart LR
  W["作業ツリー<br>ファイルを編集する場所"] -- "git add" --> S["ステージ<br>次のコミットに入れるものを選ぶ"]
  S -- "git commit" --> R["リポジトリ<br>コミットの記録"]
```

## 仕組みを知ろう

### 3つの場所

| 場所 | 意味 | たとえ |
|---|---|---|
| 作業ツリー（Working Tree） | 今、編集しているファイル | 机の上 |
| ステージ（Staging Area） | 次のコミットに入れる変更を置く場所 | 写真を撮る前に並べる台 |
| リポジトリ（Repository） | コミットの記録 | アルバム |

`git add`で変更をステージに並べ、`git commit`でまとめて記録します。ステージがあるので、「関係のある変更だけを1つのコミットにする」ことができます。

### GitとGitHub

| | Git | GitHub |
|---|---|---|
| 何か | 変更を記録する道具 | Gitのリポジトリを預けて共有するWebサービス |
| どこで動く | 自分のパソコン（**ローカル**） | インターネット上（**リモート**） |

### よく使うコマンド

| コマンド | 意味 |
|---|---|
| `git init` | 今いるフォルダでGitを使い始める |
| `git status` | 今の状態を表示する |
| `git add ファイル` | 変更をステージに置く |
| `git commit -m "メッセージ"` | ステージの変更を記録する |
| `git log --oneline` | コミットの履歴を1行ずつ表示する |
| `git diff` | まだステージしていない変更を表示する |

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>Git | ファイルの変更を記録する道具 |
| <span class="term-star">★</span>GitHub | Gitのリポジトリを預けて共有するWebサービス |
| <span class="term-star">★</span>コミット（Commit） | 変更を1つの記録として保存すること・その記録 |
| <span class="term-star">★</span>ローカル / リモート | 自分のパソコン / インターネット上のサーバー |
| ☆作業ツリー（Working Tree） | 今、編集しているファイル |
| ☆ステージ（Staging Area） | 次のコミットに入れる変更を置く場所 |

!!! question "考えてみよう　`B01-GIT-001-Q1`"

    レポートを書くとき、「レポート_最終.docx」「レポート_最終2.docx」「レポート_本当に最終.docx」のように、ファイルをコピーして残す人がいます。

    この方法と比べて、Gitで変更を記録するとどんなよいことがあるでしょうか。2つ以上挙げてください。

## やってみよう　`B01-GIT-001-H1`

教材のフォルダとは別に、練習用のフォルダを作って試します。

### STEP 1：名前とメールアドレスを設定する（最初の1回だけ）

コミットには、誰が変更したかとして名前とメールアドレスが記録されます。GitHubに公開すると、誰でも見られます。

```bash
git config --global user.name "あなたのGitHubのユーザー名"
git config --global user.email "GitHubのnoreplyメールアドレス"
```

!!! warning "個人のメールアドレスを公開しない"

    GitHubの「Settings」→「Emails」で「Keep my email addresses private」をオンにすると、`12345678+ユーザー名@users.noreply.github.com`のような公開用のアドレスが表示されます。これを設定すると、個人のメールアドレスが公開されません。

### STEP 2：リポジトリを作る

```bash
mkdir ~/git-practice
cd ~/git-practice
git init -b main
```

`-b main`は、最初のブランチ（次のレッスンで学びます）の名前を`main`にするオプションです。

**確認：** `Initialized empty Git repository in …/git-practice/.git/`と表示されれば成功です。

### STEP 3：ファイルを作ってコミットする

```bash
printf "# 買い物メモ\n- りんご\n" > memo.md
git status
```

**確認：** `Untracked files:`の下に`memo.md`が表示されます。「まだGitが記録していない新しいファイル」という意味です。

```bash
git add memo.md
git commit -m "買い物メモを作る"
```

**確認：** 次のように表示されれば成功です（英数字の部分は毎回違います）。

```text
[main (root-commit) eeac995] 買い物メモを作る
 1 file changed, 2 insertions(+)
 create mode 100644 memo.md
```

### STEP 4：変更して、差分を見る

VS Codeで`memo.md`を開き、最後に`- みかん`の行を足して保存します。

```bash
git diff
```

**確認：** 足した行に`+`が付いて表示されれば成功です。

```text
@@ -1,2 +1,3 @@
 # 買い物メモ
 - りんご
+- みかん
```

```bash
git add memo.md
git commit -m "みかんを追加"
git log --oneline
```

**確認：** コミットが2つ、新しい順に表示されれば成功です。

```text
f380f73 みかんを追加
eeac995 買い物メモを作る
```

!!! question "考えてみよう　`B01-GIT-001-Q2`"

    コミットメッセージを「更新」や「修正」だけにすると、後で困ることがあります。どんなときに困るでしょうか。

    よいコミットメッセージにするには、何を書けばよいでしょうか。

## Gitの中身をのぞこう　`B01-GIT-001-H2`

`git add`をすると、Gitはファイルの中身を**blob（ブロブ）**というデータにして、`.git/objects`に保存します。blobの名前は、中身から計算した**ハッシュ**です。この計算を自分で書き、Gitと同じ答えになるかを確かめます。

**作るファイル：** `05-git/01-commit/git_objects.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 05-git/01-commit
touch 05-git/01-commit/git_objects.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="05-git/01-commit/git_objects.py"
"""Git がファイルをどう保存しているかを、自分で確かめるプログラム。

Git は、ファイルの中身を「blob（ブロブ）」というオブジェクトにして、.git/objects に保存します。
オブジェクトの名前は、中身から計算したハッシュ（SHA-1）です。
  名前 = SHA-1( "blob " + 中身のバイト数 + "\0" + 中身 )
"""
import hashlib
import subprocess
import sys
import zlib
from pathlib import Path


def blob_hash(content):
    """ファイルの中身（バイト列）から、Git の blob の名前（40文字のハッシュ）を計算する。"""
    # TODO 1: 先頭に付ける「見出し」を作ろう。例：中身が6バイトなら b"blob 6\0"
    header = ...
    return hashlib.sha1(header + content).hexdigest()


def read_object(repo, sha):
    """.git/objects からオブジェクトを読み、(種類, 中身) を返す。"""
    path = Path(repo) / ".git" / "objects" / sha[:2] / sha[2:]   # 最初の2文字がフォルダ名
    # TODO 2: ファイルは zlib で圧縮されている。読み込んで zlib.decompress で元に戻そう
    raw = ...
    header, _, content = raw.partition(b"\0")   # 「見出し\0中身」に分ける
    kind = header.split(b" ")[0].decode()       # 見出しは「種類 バイト数」
    return kind, content


if __name__ == "__main__":
    repo = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else Path("~/git-practice").expanduser()
    for file in sorted(p for p in repo.iterdir() if p.is_file()):
        mine = blob_hash(file.read_bytes())
        real = subprocess.run(["git", "-C", str(repo), "hash-object", file.name],
                              capture_output=True, text=True).stdout.strip()
        print(f"{file.name}")
        print(f"  自分の計算    {mine}")
        print(f"  git の計算    {real}")
        try:
            kind, content = read_object(repo, mine)
            print(f"  .git から読む 種類={kind} 中身={content.decode(errors='replace')!r}")
        except FileNotFoundError:
            print("  .git から読む まだ保存されていません（git add すると保存されます）")
```

骨組みの`...`の部分を、自分で書きます。

- TODO 1：`blob_hash`　中身の前に付ける見出し（`blob 中身のバイト数\0`）を作る
- TODO 2：`read_object`　`.git/objects`のファイルは圧縮されているので、`zlib`で元に戻す

H1で作った`~/git-practice`を調べます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-GIT-001-H2
python 05-git/01-commit/git_objects.py ~/git-practice
```

```text
memo.md
  自分の計算    27d2270c7810790e8de30f841b886d578bed90c2
  git の計算    27d2270c7810790e8de30f841b886d578bed90c2
  .git から読む 種類=blob 中身='# 買い物メモ\n- りんご\n- みかん\n'
```

H1と同じ中身なら、ハッシュも上と同じ`27d2270…`になります。ハッシュは中身だけで決まるので、誰のパソコンで計算しても同じです。1文字でも変えると、まったく違うハッシュになります。`memo.md`に1行足して、もう一度実行してみましょう。

```text
memo.md
  自分の計算    1fe9e6c33f564921a0788fa9790571741136dd45
  git の計算    1fe9e6c33f564921a0788fa9790571741136dd45
  .git から読む まだ保存されていません（git add すると保存されます）
```

`git add memo.md`をしてから実行すると、`.git`から読めるようになります。確かめたら、`git restore --staged memo.md`と`git restore memo.md`で元に戻しておきます。

**確認：** `check.py`で3/3になり、自分の計算とGitの計算が同じになれば成功です。

!!! question "考えてみよう　`B01-GIT-001-Q3`"

    中身がまったく同じファイルが、フォルダの中に100個あったとします。Gitは、blobをいくつ保存するでしょうか。ハッシュの仕組みから考えてください。

## Claudeと答え合わせしよう

```text
B01-GIT-001-Q2
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - Gitは変更をコミットとして記録する。いつ・誰が・何を・なぜ変えたかが残る
    - `git add`でステージに置き、`git commit`で記録する
    - 困ったら、まず`git status`で今の状態を確かめる

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `Please tell me who you are` | STEP 1の名前とメールアドレスを設定したか |
| `nothing to commit` | ファイルを保存したか。`git add`したか |
| `git commit`で画面が切り替わって戻れない | `-m "メッセージ"`を付け忘れるとエディタが開く。`Esc`を押して`:q!`と打ち、`Enter`で戻れる |

!!! next "次のレベル"

    中級では、コミットを取り消す・まとめる方法（`git restore`、`git revert`など）を学びます。
