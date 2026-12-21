---
id: B01-CAP-002
title: データベースの層を作ろう
level: 初級
area: 総合プロジェクト
required: true
time_min: 40
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
sources:
  - title: "Python ドキュメント：sqlite3"
    url: "https://docs.python.org/ja/3/library/sqlite3.html"
---

# データベースの層を作ろう

## このページでできるようになること

- PythonからSQLiteにデータを追加・取り出し・集計できる
- `?`（プレースホルダー）で値を渡して、SQLインジェクションを防げる

## まずイメージをつかもう

データベースの層は、「SQLを知っている係」です。APIの層は、この係に「メモを追加して」「一覧をちょうだい」と頼むだけで、SQLの細かいことを知らなくて済みます。

```mermaid
flowchart LR
  S["server.py<br>API"] -- "add_note(conn, title, minutes)" --> D["notes_db.py"]
  D -- "INSERT ... VALUES (?, ?)" --> DB[("data/notes.db")]
  S -- "list_notes(conn)" --> D
  S -- "total_minutes(conn)" --> D
```

## 準備：作業用のブランチを作る

これから`app/`のファイルを書き換えていきます。05章で学んだように、ブランチを作ってから始めます。

```bash
cd ~/ultimate-it-hands-on
git switch -c cap-notes-app
```

## 仕組みを知ろう

| 書き方 | 意味 |
|---|---|
| `conn.execute(SQL, (値1, 値2))` | SQLを実行する。SQLの中の`?`に、値が順番に入る |
| `conn.commit()` | 変更（INSERTなど）を確定する（07章のトランザクション） |
| `cursor.lastrowid` | 最後にINSERTした行の`id` |
| `.fetchall()` / `.fetchone()` | 結果を全部 / 1行だけ取り出す |
| `dict(row)` | 1行を辞書にする（`connect`で`row_factory`を設定しているので使える） |
| `COALESCE(値, 0)` | 値がNULL（空）なら0にする |

!!! warning "SQLに値を直接つなげない"

    `f"INSERT INTO notes (title) VALUES ('{title}')"`のように書くと、メモに`'`などが入ったときにSQLが壊れ、11章で学んだSQLインジェクションの原因になります。値は必ず`?`で渡します。

## コードを読もう

`exercises/beginner/cap/app/notes_db.py`の`connect`関数と`SCHEMA`を読みます。

!!! question "読んで説明しよう　`B01-CAP-002-Q1`"

    1. `connect`関数は、データベースのファイルがまだないときに、何をしていますか。
    2. `SCHEMA`の`CHECK (minutes > 0)`と`DEFAULT (datetime('now', 'localtime'))`は、それぞれ何のためにあるでしょうか。

## 自分で書いてみよう　`B01-CAP-002-H1`

`notes_db.py`の3つの`____`を書き換えます。

- TODO 1：`add_note`　INSERTして、`commit`して、`lastrowid`を返す
- TODO 2：`list_notes`　新しい順にSELECTして、辞書のリストにして返す
- TODO 3：`total_minutes`　`COALESCE(SUM(minutes), 0)`で合計を返す

```bash
python exercises/beginner/cap/002/check.py
```

## 結果を確認しよう

```text
✅ 1 メモを追加する
✅ 2 メモを新しい順に取り出す
✅ 3 合計時間を求める
✅ 4 SQLインジェクションに強い

合格：4/4。Claudeと答え合わせをしてみよう。
```

合格したら、実際にデータベースを使ってみます。

```bash
cd exercises/beginner/cap/app
python -c "
import notes_db
conn = notes_db.connect()
print(notes_db.add_note(conn, 'SQLのJOIN', 30))
print(notes_db.list_notes(conn))
print(notes_db.total_minutes(conn))
"
python -m sqlite3 data/notes.db "SELECT * FROM notes"
cd ~/ultimate-it-hands-on
```

```text
1
[{'id': 1, 'title': 'SQLのJOIN', 'minutes': 30, 'created_at': '2026-12-21 11:21:02'}]
30
(1, 'SQLのJOIN', 30, '2026-12-21 11:21:02')
```

日時は、実行したときのものになります。`data/`フォルダはGitで記録しない設定になっています。

ここまでできたら、コミットしておきます。

```bash
git add exercises/beginner/cap/app/notes_db.py
git commit -m "Add database layer for notes app"
```

!!! question "考えてみよう　`B01-CAP-002-Q2`"

    `add_note`で`conn.commit()`を書き忘れると、どんなことが起きるでしょうか。07章のトランザクションを思い出して考えてください。

## Claudeと答え合わせしよう

```text
B01-CAP-002-Q2
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - SQLは、データベースの層にまとめる
    - 値は`?`で渡す。文字列をつなげてSQLを作らない
    - 変更は`commit`で確定する

## よくあるつまずき

| 症状 | 原因と対処 |
|---|---|
| `sqlite3.IntegrityError: CHECK constraint failed` | `minutes`に0以下の値を入れています。テーブルのルールで防がれています |
| 一覧が古い順に並ぶ | `ORDER BY id DESC`の`DESC`を確認します |
| `TypeError: 'NoneType' ...` | 関数が`return`していません |

!!! next "次のレベル"

    中級では、ORM（SQLAlchemyなど）でSQLを直接書かずにデータベースを扱う方法や、マイグレーション（テーブルの変更の管理）を学びます。
