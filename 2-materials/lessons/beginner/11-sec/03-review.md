---
id: B01-SEC-003
title: 安全でないコードをレビューしよう
level: 初級
area: セキュリティ
required: true
time_min: 60
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
sources:
  - title: "Python ドキュメント：sqlite3（プレースホルダの使い方）"
    url: "https://docs.python.org/ja/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries"
  - title: "OWASP Top 10"
    url: "https://owasp.org/Top10/"
---

# 安全でないコードをレビューしよう

## このページでできるようになること

- 平文のパスワード、秘密情報の直書き、ログへの秘密情報の出力を見つけられる
- SQLインジェクションの仕組みと防ぎ方を説明できる
- 自分のリポジトリに秘密情報が含まれていないか確かめられる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `11-sec/03-review/safe_app.py` | 自分で作る（`B01-SEC-003-H2`） |
| `11-sec/03-review/insecure_app.py` | 最初から置いてある。読む・実行する |

## まずイメージをつかもう

GIT-004では、仕様どおりか・分かりやすいかを中心にレビューしました。今度は、**安全かどうか**に絞ってレビューします。

```mermaid
flowchart LR
  I["利用者の入力<br>' OR '1'='1"] --> S["SQLの文に<br>そのままつなげる"]
  S --> Q["SELECT … WHERE password = '' OR '1'='1'"]
  Q --> X["条件がいつも正しくなり<br>ログインできてしまう"]
```

## 仕組みを知ろう

### SQLインジェクション

利用者の入力を、SQLの文にそのままつなげると、入力の中にSQLの一部を混ぜられてしまいます。これを**SQLインジェクション**と呼びます。データを盗まれたり、消されたりする危険があります。

防ぐには、入力をSQLに直接つなげず、**プレースホルダー**（`?`）を使います。

```python
# 危ない：入力を文字列としてつなげている
conn.execute(f"SELECT * FROM users WHERE name = '{name}'")

# 安全：? の場所に、入力を「値」として渡す
conn.execute("SELECT * FROM users WHERE name = ?", (name,))
```

プレースホルダを使うと、入力は必ず「値」として扱われ、SQLの命令の一部にはなりません。

### レビューで見る安全のポイント

| ポイント | 理由 |
|---|---|
| パスワードを平文で保存していないか | 漏れたときに、そのまま使われる（SEC-002） |
| 秘密情報がコードに書かれていないか | GitHubなどで公開される（GIT-004） |
| 秘密情報をログや画面に出していないか | ログは多くの人が見る・長く残る |
| 入力をそのままSQLやコマンドにつなげていないか | インジェクションの危険 |

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>秘密情報 | パスワードやAPIキーなど、他人に知られてはいけない情報 |
| ☆SQLインジェクション | 入力にSQLを混ぜて、データベースを不正に操作する攻撃 |
| ☆プレースホルダー | SQLの中で、あとから値を入れる場所（`?`） |

## コードを読もう　`B01-SEC-003-R1`

`11-sec/03-review/insecure_app.py`は、会員登録とログインをするプログラムです。まず実行してみます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 11-sec/03-review/insecure_app.py
```

```text
登録しました: name=yamada, password=himitsu
正しいパスワード: True
間違ったパスワード: False
おかしな入力: True
```

最後の行に注目してください。パスワードを知らないのに、ログインできてしまっています。

!!! question "レビューしよう　`B01-SEC-003-R1`"

    `insecure_app.py`を読んで、安全でない書き方をできるだけ多く見つけてください。それぞれについて、

    1. 何が危ないのか
    2. どう直せばよいのか

    を説明しましょう。最後の行でログインできてしまった理由も、SQLの文を書き出して説明してください。

## やってみよう　`B01-SEC-003-H1`

```bash title="一般形"
git ls-files                    # Gitが記録しているファイルを一覧表示する
コマンド | grep -E "パターン"   # 出力から、パターンに合う行だけを取り出す
コマンド1 || コマンド2          # コマンド1が失敗したとき（見つからなかったとき）だけ、コマンド2を実行する
```

自分のリポジトリ（Fork）に、秘密情報が入っていないか確かめます。

```bash
cd ~/ultimate-it-hands-on
git check-ignore -v .env
git ls-files | grep -E "(^|/)\.env$" || echo ".env はGitで記録されていません"
git log --all --oneline -- .env
```

`grep -E`は、正規表現（文字の形を表す書き方）で探す指定です。`(^|/)\.env$`は「名前がちょうど`.env`のファイル」を表します。

| コマンド | 確かめること |
|---|---|
| `git check-ignore -v .env` | `.env`が`.gitignore`で記録対象外になっているか |
| `git ls-files`（2つ目） | 記録されているファイルの中に`.env`がないか |
| `git log --all --oneline -- .env` | 過去に一度でも`.env`をコミットしたことがないか（何も表示されなければOK） |

**確認：** 1つ目で`.gitignore`のルールが表示され、2つ目で「.env はGitで記録されていません」と表示され、3つ目で何も表示されなければ成功です。

!!! question "考えてみよう　`B01-SEC-003-Q1`"

    3つ目のコマンドで、過去のコミットが表示されたとします。今の`main`には`.env`がないのに、なぜ問題なのでしょうか。そのとき、まず何をすべきでしょうか。

## 安全な書き方に直そう　`B01-SEC-003-H2`

レビューで見つけた問題を、自分の手で直します。`11-sec/03-review/insecure_app.py`はそのまま残し、直したものを新しいファイルに書きます。

| 問題 | 直し方 |
|---|---|
| SQLに入力をそのまま埋め込んでいる（SQLインジェクション） | `?`の**プレースホルダー**を使う。入力は、SQLの一部ではなく「値」として渡される |
| パスワードをそのまま保存している | **ソルト**（利用者ごとのランダムな値）を混ぜて、ハッシュにして保存する（SEC-002） |
| 秘密情報をコードに書いている | **環境変数**から読む |
| パスワードを画面に出している | 出さない |

パスワードに`' OR '1'='1`と入力されたとき、直す前と後では、`login`の動きが次のように違います。

```mermaid
flowchart TB
  I["入力されたパスワード<br>' OR '1'='1"]
  I -->|"直す前：f文字列で SQL に埋め込む"| U["SQL の文の一部になる<br>… AND password = '' OR '1'='1'<br>→ 正しいことになり、ログインできてしまう"]
  I -->|"直した後：SQL には入れない"| S["? で名前だけを渡し、<br>ソルトとハッシュを取り出す"]
  S --> H["入力を同じソルトでハッシュにして比べる<br>→ 一致しないので False"]
```

**作るファイル：** `11-sec/03-review/safe_app.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 11-sec/03-review
touch 11-sec/03-review/safe_app.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:11-sec/03-review/safe_app.py -->
**`11-sec/03-review/safe_app.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="11-sec/03-review/safe_app.py（ファイル全体の形）"
"""insecure_app.py の問題を直した、会員登録とログインのプログラム。"""
import hashlib
import hmac
import os
import sqlite3

MAIL_API_KEY = os.environ.get("MAIL_API_KEY", "")   # 秘密情報は環境変数から読む


def create_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (name TEXT PRIMARY KEY, salt BLOB, hash BLOB)")
    return conn


def hash_password(password, salt):
    """ソルトを混ぜて、何度も計算した（遅い）ハッシュを返す。"""
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)


def register(conn, name, password):
    """会員を登録する。パスワードはソルト付きのハッシュにして保存する。"""
    ...  # 自分で書く


def login(conn, name, password):
    """名前とパスワードが合っていれば True を返す。"""
    ...  # 自分で書く


if __name__ == "__main__":
    conn = create_db()
    register(conn, "yamada", "himitsu")
    print("正しいパスワード:", login(conn, "yamada", "himitsu"))
    print("間違ったパスワード:", login(conn, "yamada", "machigai"))
    print("おかしな入力:", login(conn, "yamada", "' OR '1'='1"))
    print("保存されている内容:", conn.execute("SELECT name, length(salt), length(hash) FROM users").fetchall())
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""insecure_app.py の問題を直した、会員登録とログインのプログラム。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. 下準備の関数`create_db`・`hash_password`は、形のとおりに打ち込みます。

5. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `register(conn, name, password)` | 会員を登録する。パスワードはソルト付きのハッシュにして保存する。 |
    | `login(conn, name, password)` | 名前とパスワードが合っていれば True を返す。 |

6. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `register`：`salt = os.urandom(16)` で、利用者ごとに違うランダムなソルトを作る
- `register`：? を3つ使って、`name`・`salt`・`hash_password(password, salt)` を保存する。`f`文字列で SQL に値を埋め込んではいけない
- `login`：? を使って、`name` が一致する行の `salt` と `hash` を取り出す（`fetchone`）
- `login`：入力された `password` を同じソルトでハッシュにして、保存したハッシュと比べる（`hmac.compare_digest`）
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-SEC-003-H2
python 11-sec/03-review/insecure_app.py
python 11-sec/03-review/safe_app.py
```

```text
登録しました: name=yamada
正しいパスワード: True
間違ったパスワード: False
おかしな入力: False
保存されている内容: [('yamada', 16, 32)]
```

`insecure_app.py`では「おかしな入力」が`True`（ログインできてしまう）でしたが、直したほうでは`False`になります。データベースには、16バイトのソルトと32バイトのハッシュだけが入っていて、パスワードそのものはどこにもありません。

**確認：** `check.py`で4/4になれば成功です。

!!! question "考えてみよう　`B01-SEC-003-Q2`"

    `?`のプレースホルダーを使うと、なぜ`' OR '1'='1`が効かなくなるのでしょうか。「SQLの文」と「値」という言葉を使って説明してください。

## Claudeと答え合わせしよう

```text
B01-SEC-003-R1
私の考え：
（見つけた問題点と直し方を書く）
```

!!! essential "ここが大事"

    - 利用者の入力は信用しない。SQLにはプレースホルダー（`?`）で渡す
    - パスワードは平文で保存しない。秘密情報はコードやログに書かない
    - 秘密情報は、今だけでなく過去のコミットにも含まれていないか確かめる

!!! next "次のレベル"

    中級では、XSS（クロスサイトスクリプティング）など、Webアプリのほかの代表的な攻撃と対策を学びます。
