---
id: B01-GIT-001
title: Gitで変更を記録しよう
level: 初級
area: Git・GitHub
required: true
time_min: 75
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

```bash title="一般形"
git config --global 設定の名前 "値"   # このパソコンのすべてのリポジトリで使う設定をする
```

コミットには、誰が変更したかとして名前とメールアドレスが記録されます。GitHubに公開すると、誰でも見られます。

```bash
git config --global user.name "あなたのGitHubのユーザー名"
git config --global user.email "GitHubのnoreplyメールアドレス"
```

`--global`は、このパソコンのすべてのリポジトリで使う設定にする指定です。

!!! warning "個人のメールアドレスを公開しない"

    GitHubの「Settings」→「Emails」で「Keep my email addresses private」をオンにすると、`12345678+ユーザー名@users.noreply.github.com`のような公開用のアドレスが表示されます。これを設定すると、個人のメールアドレスが公開されません。

### STEP 2：リポジトリを作る

```bash title="一般形"
git init -b ブランチ名   # 今いるフォルダを、Gitのリポジトリにする（最初のブランチの名前を決める）
```

```bash
mkdir ~/git-practice
cd ~/git-practice
git init -b main
```

`-b main`は、最初のブランチ（次のレッスンで学びます）の名前を`main`にするオプションです。

**確認：** `Initialized empty Git repository in …/git-practice/.git/`と表示されれば成功です。

### STEP 3：ファイルを作ってコミットする

```bash title="一般形"
printf "文字" > ファイル名      # 文字をファイルに書く（\n は改行。ファイルは上書きされる）
git status                      # 変更されたファイルや、まだ記録していないファイルを表示する
git add ファイル名              # 次のコミットに入れるファイルを選ぶ
git commit -m "メッセージ"      # 選んだ変更を、メッセージを付けて記録する
```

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

```bash title="一般形"
git diff              # まだ git add していない変更（差分）を表示する
git log [--oneline]   # コミットの記録を、新しい順に表示する（--oneline は1行ずつ）
```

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

`git add`をすると、Gitはファイルの中身を**blob**（ブロブ）というデータにして、`.git/objects`に保存します。blobの名前は、中身から計算した**ハッシュ**です。この計算を自分で書き、Gitと同じ答えになるかを確かめます。

`blob_hash`と`read_object`がすることを図にすると、次のようになります。

```mermaid
flowchart TD
  C["ファイルの中身<br># 買い物メモ…"] --> H["見出しを付ける<br>blob ＋ バイト数 ＋ 区切り ＋ 中身"]
  H -->|"SHA-1"| S["ハッシュ 40文字<br>27d2270c…"]
  S -->|"最初の2文字がフォルダ名"| P[".git/objects/27/d2270c…<br>zlib で圧縮して保存"]
  P -->|"read_object<br>zlib.decompress"| R["種類 blob と 中身"]
```

### 設計で使う書き方を小さく試そう

設計と「書き方のヒント」には、初めて使うモジュールが出てきます。書き始める前に、対話モードで試しておきます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

`pathlib`モジュールの`Path`は、ファイルやフォルダの場所（パス）を扱う道具です。`Path("文字列")`でパスを作り、`/`でつなげて、下のフォルダやファイルのパスを作れます（割り算ではありません）。

| 書き方 | 意味 |
|---|---|
| `Path("~/git-practice").expanduser()` | `~`をホームフォルダに置きかえたパス |
| `パス / "名前"` | そのパスの下の「名前」のパス |
| `パス.iterdir()` | フォルダの中のファイルとフォルダを、1つずつ取り出す |
| `パス.is_file()` | ファイルなら`True` |
| `パス.name` | パスの最後の部分（ファイル名） |
| `パス.read_bytes()` | ファイルの中身を、バイト列で読む |

```pycon
>>> from pathlib import Path
>>> p = Path("02-os") / "sandbox" / "school"
>>> p
PosixPath('02-os/sandbox/school')
>>> for item in sorted(p.iterdir()):
...     print(item.name, item.is_file())
...
README.md True
class-a False
class-b False
>>> (p / "README.md").read_bytes().decode("utf-8")
'# 学校のファイル置き場\nclass-a と class-b の名簿があります。\n'
>>> sha = "27d2270c7810790e8de30f841b886d578bed90c2"
>>> Path(".git") / "objects" / sha[:2] / sha[2:]
PosixPath('.git/objects/27/d2270c7810790e8de30f841b886d578bed90c2')
```

`PosixPath(...)`は「パス」を表す表示です。`sha[:2]`は最初の2文字、`sha[2:]`は3文字目から最後までです。

`hashlib`モジュールは、ハッシュを計算します。`hashlib.sha1(バイト列).hexdigest()`で、SHA-1のハッシュを16進数40文字の文字列で返します。中身が1文字でも違うと、まったく違うハッシュになります。

```pycon
>>> import hashlib
>>> hashlib.sha1(b"hello").hexdigest()
'aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d'
>>> hashlib.sha1(b"hellp").hexdigest()
'd4baaad7a68a379b1e133e0fea0603051b0124ca'
```

文字列の中の`\0`は、「番号0の文字」（何もない印）を表す1文字です。Gitは、見出しと中身の区切りにこの文字を使います。

```pycon
>>> len("blob 6\0")
7
>>> f"blob {len(b'abcdef')}\0".encode()
b'blob 6\x00'
```

```python title="一般形"
zlib.compress(バイト列)     # 圧縮したバイト列を返す
zlib.decompress(バイト列)   # 圧縮したバイト列を、元に戻す
```

`zlib`モジュールは、データを圧縮します。`zlib.compress`で圧縮し、`zlib.decompress`で元に戻します。

```pycon
>>> import zlib
>>> packed = zlib.compress(b"hello hello hello hello")
>>> len(packed)
16
>>> zlib.decompress(packed)
b'hello hello hello hello'
```

`subprocess.run`の引数として`capture_output=True, text=True`を足すと、子プロセスが表示する文字を、画面へ出さないで受け取ります。受け取った文字は、結果の`.stdout`に文字列で入ります。

```pycon
>>> import subprocess
>>> result = subprocess.run(["echo", "hi"], capture_output=True, text=True)
>>> result.stdout
'hi\n'
>>> result.stdout.strip()
'hi'
```

f文字列で`{値!r}`と書くと、改行などを`\n`の形のまま（Pythonで書くときの形で）表示します。

```pycon
>>> text = "りんご\nみかん\n"
>>> print(f"中身={text}")
中身=りんご
みかん
>>> print(f"中身={text!r}")
中身='りんご\nみかん\n'
```

試し終わったら、`exit()`で対話モードを終わります。

### 書いてみよう

**作るファイル：** `05-git/01-commit/git_objects.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 05-git/01-commit
touch 05-git/01-commit/git_objects.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:05-git/01-commit/git_objects.py -->
**`05-git/01-commit/git_objects.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="05-git/01-commit/git_objects.py（ファイル全体の形）"
"""Git がファイルをどう保存しているかを、自分で確かめるプログラム。"""
import hashlib
import subprocess
import sys
import zlib
from pathlib import Path


def blob_hash(content):
    """ファイルの中身（バイト列）から、Git の blob の名前（40文字のハッシュ）を計算する。"""
    ...  # 自分で書く


def read_object(repo, sha):
    """.git/objects からオブジェクトを読み、(種類, 中身) を返す。"""
    ...  # 自分で書く


if __name__ == "__main__":
    repo = Path("~/git-practice").expanduser()
    if len(sys.argv) > 1:                       # 調べるフォルダを指定されたら、そこにする
        repo = Path(sys.argv[1]).expanduser()
    for file in sorted(repo.iterdir()):
        if not file.is_file():
            continue
        mine = blob_hash(file.read_bytes())
        result = subprocess.run(["git", "-C", str(repo), "hash-object", file.name],
                                capture_output=True, text=True)
        real = result.stdout.strip()
        print(file.name)
        print(f"  自分の計算    {mine}")
        print(f"  git の計算    {real}")
        try:
            kind, content = read_object(repo, mine)
            text = content.decode(errors="replace")
            print(f"  .git から読む 種類={kind} 中身={text!r}")
        except FileNotFoundError:
            print("  .git から読む まだ保存されていません（git add すると保存されます）")
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""Git がファイルをどう保存しているかを、自分で確かめるプログラム。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `blob_hash(content)` | ファイルの中身（バイト列）から、Git の `blob` の名前（40文字のハッシュ）を計算する。 |
    | `read_object(repo, sha)` | `.git/objects` からオブジェクトを読み、(種類, 中身) を返す。 |

4. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `blob_hash`：先頭に付ける「見出し」を作る。例：中身が6バイトなら `b"blob 6\0"`
- `read_object`：ファイルの場所は `Path(repo) / ".git" / "objects" / sha[:2] / sha[2:]`（ハッシュの最初の2文字がフォルダ名、残りがファイル名）
- `read_object`：ファイルは `zlib` で圧縮されている。`read_bytes()` で読み込んで `zlib.decompress` で元に戻す
- `read_object`：戻したものは「見出し\0中身」の形。`partition(b"\0")` で見出しと中身に分ける。見出しは「種類 バイト数」なので、空白で分けた最初が種類（`decode()` で文字列にする）
<!-- /design -->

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

    中級では、コミットを取り消す・まとめる方法（`git reset`、`git revert`など）を学びます。
