---
id: B01-CAP-002
title: データベースの層を作ろう
level: 初級
area: 総合プロジェクト
required: true
time_min: 50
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

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `17-cap/app/notes_db.py` | 自分で作る（`B01-CAP-002-H1`） |

!!! mydiagram "今回の構成図"

    17章の最初に描いた自分の構成図（`17-cap/01-design/architecture.drawio`）を開いて、横に置こう。

    - 今回作るのは、図のデータベースの層（notes_db.py）と、データベースのファイルです
    - 図の矢印に、作る関数（add_note・list_notes・total_minutes）を書きこもう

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

表を作るSQL（`SCHEMA`）では、07章で見た形に加えて、次の書き方を使います。

```sql title="一般形"
CREATE TABLE IF NOT EXISTS 表名 (               -- 表がまだなければ作る（あれば何もしない）
    列名 INTEGER PRIMARY KEY AUTOINCREMENT,     -- 行を追加するたびに、番号を自動で付ける
    列名 型 NOT NULL CHECK (条件),              -- 条件に合わない値は、入れられない
    列名 型 NOT NULL DEFAULT (値)               -- 値を指定せずに追加したら、この値が入る
)
```

!!! warning "SQLに値を直接つなげない"

    `f"INSERT INTO notes (title) VALUES ('{title}')"`のように書くと、メモに`'`などが入ったときにSQLが壊れ、11章で学んだSQLインジェクションの原因になります。値は必ず`?`で渡します。

## コードを読もう

**作るファイル：** `17-cap/app/notes_db.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 17-cap/app
touch 17-cap/app/notes_db.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:17-cap/app/notes_db.py -->
**`17-cap/app/notes_db.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="17-cap/app/notes_db.py（ファイル全体の形）"
"""学習メモをSQLiteに保存・取り出しする部分（データベースの層）。"""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "data" / "notes.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS notes (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    title      TEXT    NOT NULL,
    minutes    INTEGER NOT NULL CHECK (minutes > 0),
    created_at TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
)
"""


def connect(path=DB_PATH):
    """データベースに接続し、表がなければ作る。"""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row  # 列の名前で値を取り出せるようにする
    conn.execute(SCHEMA)
    return conn


def add_note(conn, title, minutes):
    """メモを1件追加し、追加した行の id を返す。"""
    ...  # 自分で書く


def list_notes(conn):
    """メモを新しい順（id の大きい順）に、辞書のリストで返す。"""
    ...  # 自分で書く


def total_minutes(conn):
    """勉強時間（minutes）の合計を返す。メモが0件なら 0。"""
    ...  # 自分で書く
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""学習メモをSQLiteに保存・取り出しする部分（データベースの層）。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. 下準備の関数`connect`は、形のとおりに打ち込みます。

5. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `add_note(conn, title, minutes)` | メモを1件追加し、追加した行の `id` を返す。 |
    | `list_notes(conn)` | メモを新しい順（`id` の大きい順）に、辞書のリストで返す。 |
    | `total_minutes(conn)` | 勉強時間（`minutes`）の合計を返す。メモが0件なら 0。 |

**書き方のヒント**（迷ったときに読みます）

- `add_note`：INSERT 文でメモを追加する。値は ? で渡す（SQLインジェクション対策、SEC-003）。追加したら `conn.commit()` で確定し、`cursor.lastrowid` を返す
- `list_notes`：SELECT 文で `id, title, minutes, created_at` を `id` の大きい順に取り出し、1行ずつ `dict(row)` で辞書にしたリストを返す
- `total_minutes`：SUM で合計を求める。0件のとき SUM は NULL（None）になるので、`COALESCE(SUM(minutes), 0)` を使う
<!-- /design -->

`17-cap/app/notes_db.py`の`connect`関数と`SCHEMA`を読みます。

!!! question "読んで説明しよう　`B01-CAP-002-Q1`"

    1. `connect`関数は、データベースのファイルがまだないときに、何をしていますか。
    2. `SCHEMA`の`CHECK (minutes > 0)`があると、`minutes`が`0`のメモを追加しようとしたとき、どうなるでしょうか。また、`created_at`を指定せずにメモを追加すると、`DEFAULT (datetime('now', 'localtime'))`によって、どんな値が入るでしょうか。

## 自分で書いてみよう　`B01-CAP-002-H1`

```bash
python check.py B01-CAP-002-H1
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
cd 17-cap/app
python -c "
import notes_db
conn = notes_db.connect()
print(notes_db.add_note(conn, 'SQLのJOIN', 30))
print(notes_db.list_notes(conn))
print(notes_db.total_minutes(conn))
"
python -m sqlite3 data/notes.db "SELECT * FROM notes"
cd ~/ultimate-it-hands-on/1-workspace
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
git add 17-cap/app/notes_db.py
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
