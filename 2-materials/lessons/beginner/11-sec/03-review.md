---
id: B01-SEC-003
title: 安全でないコードをレビューしよう
level: 初級
area: セキュリティ
required: true
time_min: 50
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

防ぐには、入力をSQLに直接つなげず、**プレースホルダ**（`?`）を使います。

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
| ☆プレースホルダ | SQLの中で、あとから値を入れる場所（`?`） |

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

自分のリポジトリ（Fork）に、秘密情報が入っていないか確かめます。

```bash
cd ~/ultimate-it-hands-on
git check-ignore -v .env
git ls-files | grep -E "(^|/)\.env$" || echo ".env はGitで記録されていません"
git log --all --oneline -- .env
```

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

**作るファイル：** `11-sec/03-review/safe_app.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 11-sec/03-review
touch 11-sec/03-review/safe_app.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`や「ここを自分で書く」の部分は、説明を読んで自分で考えて書きます。

```python title="11-sec/03-review/safe_app.py"
"""insecure_app.py の問題を直した、会員登録とログインのプログラム。

直したところ：
  1. SQL は ? のプレースホルダーを使い、入力を SQL の一部として扱わない（SQLインジェクション対策）
  2. パスワードはそのまま保存せず、ソルト付きでハッシュにして保存する（11章 SEC-002）
  3. 秘密情報はコードに書かず、環境変数から読む
  4. パスワードを画面（ログ）に出さない
"""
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
    salt = os.urandom(16)     # 利用者ごとに違う、ランダムなソルト
    # TODO 1: ? を2つではなく3つ使って、name・salt・hash_password(password, salt) を保存しよう。
    #         f文字列で SQL に値を埋め込んではいけない
    ...
    print(f"登録しました: name={name}")   # パスワードは表示しない


def login(conn, name, password):
    """名前とパスワードが合っていれば True を返す。"""
    # TODO 2: ? を使って、name が一致する行の salt と hash を取り出そう（fetchone）
    row = ...
    if row is None:
        return False
    salt, saved = row
    # TODO 3: 入力された password を同じソルトでハッシュにして、保存したハッシュと比べよう（hmac.compare_digest）
    return ...


if __name__ == "__main__":
    conn = create_db()
    register(conn, "yamada", "himitsu")
    print("正しいパスワード:", login(conn, "yamada", "himitsu"))
    print("間違ったパスワード:", login(conn, "yamada", "machigai"))
    print("おかしな入力:", login(conn, "yamada", "' OR '1'='1"))
    print("保存されている内容:", conn.execute("SELECT name, length(salt), length(hash) FROM users").fetchall())
```

骨組みの`...`の部分を、自分で書きます。

- TODO 1：`?`を3つ使って、名前・ソルト・ハッシュを保存する
- TODO 2：`?`を使って、名前が一致する行のソルトとハッシュを取り出す
- TODO 3：入力されたパスワードを同じソルトでハッシュにして、保存したものと比べる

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

    - 利用者の入力は信用しない。SQLにはプレースホルダ（`?`）で渡す
    - パスワードは平文で保存しない。秘密情報はコードやログに書かない
    - 秘密情報は、今だけでなく過去のコミットにも含まれていないか確かめる

!!! next "次のレベル"

    中級では、XSS（クロスサイトスクリプティング）など、Webアプリのほかの代表的な攻撃と対策を学びます。
