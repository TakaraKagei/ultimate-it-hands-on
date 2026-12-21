---
id: B01-SEC-003
title: 安全でないコードをレビューしよう
level: 初級
area: セキュリティ
required: true
time_min: 30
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
