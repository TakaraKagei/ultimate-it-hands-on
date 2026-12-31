---
id: B01-DB-001
title: データベースとSQLの基本
level: 初級
area: データベース
required: true
time_min: 70
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
  sqlite: "3.54"
sources:
  - title: "SQLite：SQL As Understood By SQLite"
    url: "https://www.sqlite.org/lang.html"
  - title: "Python ドキュメント：sqlite3"
    url: "https://docs.python.org/ja/3/library/sqlite3.html"
---

# データベースとSQLの基本

## このページでできるようになること

- データベースが何のためにあるか説明できる
- 表・行・列・主キーを説明できる
- SQLの`SELECT`で、条件や並び順を指定してデータを取り出せる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `07-db/01-sql/make_db.py` | 自分で作る（`B01-DB-001-H1`） |
| `07-db/01-sql/mini_select.py` | 自分で作る（`B01-DB-001-H2`） |
| `07-db/data/` | 練習用のデータベースを作るSQL（`setup.sql`）と、作ったデータベース（`shop.db`） |

## まずイメージをつかもう

学校の名簿や、お店の商品リストを、表計算ソフトの表で管理することがあります。データが増え、何人もが同時に使うようになると、表計算ソフトでは大変になります。

**データベース**は、たくさんのデータを整理して保存し、すばやく正確に取り出すための仕組みです。データを表の形で管理するものを**リレーショナルデータベース**（RDB）と呼びます。

このあとの練習では、小さなお店のデータベースを使います。中には、次の3つの表が入っています。

`customers`（客）の表：

| id | name | city |
|---|---|---|
| 1 | 山田 | 東京 |
| 2 | 佐藤 | 大阪 |
| 3 | 鈴木 | 東京 |

`products`（商品）の表：

| id | name | price | category |
|---|---|---|---|
| 1 | りんご | 150 | 果物 |
| 2 | バナナ | 100 | 果物 |
| 3 | みかん | 80 | 果物 |
| 4 | 牛乳 | 200 | 飲み物 |
| 5 | お茶 | 120 | 飲み物 |

`orders`（注文）の表：

| id | customer_id | product_id | quantity |
|---|---|---|---|
| 1 | 1 | 1 | 3 |
| 2 | 1 | 4 | 1 |
| 3 | 2 | 2 | 5 |
| 4 | 3 | 3 | 10 |
| 5 | 3 | 1 | 2 |
| 6 | 2 | 5 | 2 |

`orders`の表には、客や商品の名前が書いてありません。代わりに、客の番号（`customer_id`）と商品の番号（`product_id`）が入っています。番号は、`customers`と`products`の`id`のことです。たとえば、注文の1行目は、次のように読みます。

```mermaid
flowchart LR
  O["orders の1行目<br>customer_id = 1<br>product_id = 1<br>quantity = 3"] -->|"客の番号 1 は"| C["customers の id 1<br>山田（東京）"]
  O -->|"商品の番号 1 は"| P["products の id 1<br>りんご（150円）"]
```

つまり、「山田さんが、りんごを3個注文した」という意味です。名前を注文のたびに書かず、番号で指しておけば、名前や値段が変わっても、`customers`や`products`の1か所を直すだけで済みます。このように、表どうしを番号でつないで使うのが、リレーショナルデータベースの特徴です。表をつないで取り出す方法は、次のレッスンで学びます。

## 仕組みを知ろう

### 表・行・列

上の`products`（商品）の表を例に、言葉を確かめます。

| 用語 | 意味 | この表では |
|---|---|---|
| 表（テーブル） | 同じ種類のデータの集まり | 商品の表 |
| 行（レコード） | 1件分のデータ | りんごの行 |
| 列（カラム） | データの項目 | name、price など |
| 主キー | 行を1つに決めるための列。同じ値は入らない | id |

### SQL

```sql title="一般形"
SELECT 列名, 列名     -- どの列を（* はすべての列）
FROM 表名             -- どの表から
WHERE 条件            -- どんな条件で（なくてもよい）
ORDER BY 列名 [DESC]  -- どの順番で（なくてもよい。DESC は大きい順、書かなければ小さい順）
;                     -- 文の終わり
```

英語の所（`SELECT`など）はそのまま書き、日本語の所を、表や列の名前に置きかえます。`[ ]`で囲んだ所は、なくてもよい部分です。`--`から後ろは、説明のメモ（コメント）です。条件は、`列名 = 値`・`列名 < 値`のように書きます。たとえば、次のようになります。

データベースに命令する言葉が**SQL**です。データを取り出すには`SELECT`を使います。

```sql
SELECT name, price        -- どの列を
FROM products             -- どの表から
WHERE category = '果物'   -- どんな条件で
ORDER BY price DESC;      -- どの順番で（DESC は大きい順）
```

`*`は「すべての列」という意味です。文字は`'`で囲みます。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>データベース（Database） | データを整理して保存し、取り出すための仕組み |
| <span class="term-star">★</span>リレーショナルデータベース（RDB） | データを表で管理し、表どうしを関係付けるデータベース |
| <span class="term-star">★</span>テーブル・行（レコード）・列（カラム） | 表 / 1件分のデータ / データの項目 |
| <span class="term-star">★</span>主キー（Primary Key） | 行を1つに決めるための列 |
| <span class="term-star">★</span>SQL | データベースに命令する言葉 |

!!! question "考えてみよう　`B01-DB-001-Q1`"

    `customers`（客）の表には、`山田`さんが2人いるかもしれません。

    名前ではなく、`id`という主キーで行を区別するのはなぜでしょうか。

## やってみよう　`B01-DB-001-H1`

### STEP 1：練習用のデータベースを作る

表を作るSQLは、次の形です。

```sql title="一般形"
CREATE TABLE 表名 (
    列名 型 PRIMARY KEY,                 -- 主キーの列
    列名 型 NOT NULL,                    -- 空（NULL）を入れられない列
    列名 型 REFERENCES 別の表名(列名)    -- 別の表の列を指す列（外部キー。次のレッスンで学びます）
);                                       -- 型は、整数なら INTEGER、文字なら TEXT
DROP TABLE IF EXISTS 表名;               -- 表があれば消す
INSERT INTO 表名 (列名, 列名) VALUES (値, 値), (値, 値);   -- 行を追加する（次のレッスンで学びます）
```

作業フォルダの`07-db/data/setup.sql`に、表を作ってデータを入れるSQLが書いてあります。VS Codeで開いて、中身を眺めてみましょう。このSQLを実行して、データベースのファイルを作るプログラムを、自分で書きます。

**作るファイル：** `07-db/01-sql/make_db.py`（作業フォルダ`1-workspace`の中）

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 07-db/01-sql
touch 07-db/01-sql/make_db.py
```

VS Codeで`make_db.py`を開き、次のコードを打ち込みます。

```python title="07-db/01-sql/make_db.py"
"""練習用のデータベース 07-db/data/shop.db を作る（何度実行しても、最初の状態に戻る）。

使い方（作業フォルダ 1-workspace で実行）:
    python 07-db/01-sql/make_db.py
"""
import sqlite3

SQL_FILE = "07-db/data/setup.sql"   # 表を作り、データを入れる SQL が書いてあるファイル
DB_FILE = "07-db/data/shop.db"      # 作るデータベースのファイル

with open(SQL_FILE, encoding="utf-8") as f:
    sql = f.read()

with sqlite3.connect(DB_FILE) as conn:   # ファイルがなければ、新しく作られる
    conn.executescript(sql)              # SQL を上から順に全部実行する

print(f"✅ {DB_FILE} を作りました（最初の状態）")
```

| 行 | 意味 |
|---|---|
| `f.read()` | 開いたファイルの中身を、全部まとめて1つの文字列で読む |
| `with sqlite3.connect(DB_FILE) as conn:` | データベースのファイルにつなぎ、`conn`（つながり）を作る。ファイルがなければ新しく作る。`with`の中が終わると、変更が保存される |
| `conn.executescript(sql)` | 複数のSQLを、上から順に実行する |

打ち込んだら、実行します。

```bash
source ../.venv/bin/activate
python 07-db/01-sql/make_db.py
```

**確認：** `✅ 07-db/data/shop.db を作りました（最初の状態）`と表示されれば成功です。このコマンドを使えば、いつでもデータを最初の状態に戻せます。

### STEP 2：データベースに接続する

```bash title="一般形"
python -m sqlite3 データベースのファイル   # データベースにつなぎ、SQLを打てる状態にする（.quit で終わる）
```

```bash
python -m sqlite3 07-db/data/shop.db
```

**確認：** `sqlite>`と表示されれば、SQLを打てる状態です。

### STEP 3：SQLを打つ

次のSQLを1行ずつ打ち、`Enter`で実行します。最後の`;`を忘れないようにしましょう。

```sql
SELECT * FROM products;
```

**確認：** 次のように、5つの商品が表示されれば成功です。この道具では、1行が`( )`で囲まれて表示されます。

```text
(1, 'りんご', 150, '果物')
(2, 'バナナ', 100, '果物')
(3, 'みかん', 80, '果物')
(4, '牛乳', 200, '飲み物')
(5, 'お茶', 120, '飲み物')
```

続けて、条件と並び順を指定します。

```sql
SELECT name, price FROM products WHERE category = '果物';
SELECT name, price FROM products ORDER BY price DESC;
```

**確認：** 1つ目は果物の3件、2つ目は値段の高い順（牛乳が最初）に表示されれば成功です。

!!! question "考えてみよう　`B01-DB-001-Q2`"

    次の2つを取り出すSQLを考えて、実際に打って確かめてください。

    1. 飲み物の名前と値段
    2. 値段が100円より安い商品の名前

終わったら、`.quit`と打って終了します。

## SELECTの裏側を自分で書こう　`B01-DB-001-H2`

SQLは「何がほしいか」を書く言葉で、「どうやって探すか」はデータベースが考えます。データベースの中では、`SELECT`が次の順番で処理されています。

1. `FROM`：表の行を用意する
2. `WHERE`：条件に合う行だけを残す
3. `ORDER BY`：並べ替える
4. `SELECT`：必要な列だけを取り出す

書く順番（`SELECT`が最初）と、処理される順番が違うことに注意しましょう。この流れをPythonで書いて、SQLの結果と比べます。

飲み物の名前と値段を安い順に取り出すとき、行は次のように減っていきます。

```mermaid
flowchart TD
  F["① FROM<br>products の5行"] -->|"where"| W["② WHERE<br>飲み物の2行"]
  W -->|"order_by"| O["③ ORDER BY<br>お茶、牛乳の順"]
  O -->|"select"| S["④ SELECT<br>(お茶, 120)<br>(牛乳, 200)"]
```

### 設計で使う書き方を小さく試そう

**これから何をするか：** このあと`mini_select.py`で、データベースが`SELECT`の裏でしていることを、Pythonで再現します。流れは次の4段階です。

1. `load_table`（完成済み）：表の行を全部読んで、「列の名前 → 値」の辞書のリストにする（`FROM`にあたる）
2. `where`：条件に合う行だけを残す（`WHERE`）
3. `order_by`：列の値で並べ替える（`ORDER BY`）
4. `select`：必要な列だけを取り出す（`SELECT 列名`）

最後に、同じ結果になるSQLを自分で書き、本物のデータベースの答えと比べます。`where`・`order_by`・`select`は、リスト内包表記（04章03）や`sorted`の`key`（04章04）で書けます。新しいのは、PythonからSQLを実行して結果を受け取る書き方です。完成済みの`load_table`と、最後の答え合わせで使うので、対話モードで試します。STEP 1で`shop.db`を作ってあることが前提です。

| 順 | 試すこと | 設計のどこで使うか |
|---|---|---|
| 1 | PythonからSQLを実行して、結果を受け取る | 最後の部分で、自分の書いたSQLを実行して、本物の答えを表示する |
| 2 | 結果の行を「列の名前 → 値」の辞書にする | `load_table`で、表の行を辞書のリストにする |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

#### 1. PythonからSQLを実行して、結果を受け取る

**目的：** 最後の部分では、自分で書いたSQL（`SQL = """…"""`）を、Pythonからデータベースに送って実行し、結果を表示します。`load_table`でも、同じ書き方で表を読みます。その「つなぐ → 実行する → 結果を受け取る」を試します。

```python title="一般形"
import sqlite3
接続 = sqlite3.connect("データベースのファイル")   # データベースにつなぐ
カーソル = 接続.execute("SQL")                     # SQLを実行する
カーソル.fetchall()                                # 結果の行を全部、タプルのリストで返す
```

```pycon
>>> import sqlite3
>>> conn = sqlite3.connect("07-db/data/shop.db")
>>> cursor = conn.execute("SELECT name, price FROM products WHERE category = '飲み物'")
>>> cursor.fetchall()
[('牛乳', 200), ('お茶', 120)]
```

| 行 | すること |
|---|---|
| `import sqlite3` | SQLiteのデータベースをPythonから使うモジュールを読み込む |
| `sqlite3.connect("07-db/data/shop.db")` | STEP 1で作った`shop.db`につなぐ。つないだものを`conn`に入れる |
| `conn.execute("SELECT …")` | SQLを実行する。結果を指す**カーソル**が返ってくる |
| `cursor.fetchall()` | 結果の行を全部受け取る。1行が1つのタプルで、`('牛乳', 200)`は「名前と値段」の1行 |

#### 2. 結果の行を「列の名前 → 値」の辞書にする

**目的：** `fetchall()`の1行は`(1, 'りんご', 150, '果物')`のようなタプルで、どれが何の列か分かりません。`load_table`は、これを`{"id": 1, "name": "りんご", …}`の辞書にして、`where`などで`row["category"]`のように列の名前で値を取り出せるようにします。

```python title="一般形"
カーソル.description                   # 列の情報。1列ごとのタプルの [0] が列の名前
dict(zip(列の名前のリスト, 1行))       # 「列の名前 → 値」の辞書にする（04章03）
```

```pycon
>>> cursor = conn.execute("SELECT * FROM products")
>>> columns = [c[0] for c in cursor.description]
>>> columns
['id', 'name', 'price', 'category']
>>> row = cursor.fetchall()[0]
>>> row
(1, 'りんご', 150, '果物')
>>> dict(zip(columns, row))
{'id': 1, 'name': 'りんご', 'price': 150, 'category': '果物'}
```

| 行 | すること |
|---|---|
| `conn.execute("SELECT * FROM products")` | 表の全部の列を読む |
| `[c[0] for c in cursor.description]` | 列の情報から、列の名前だけを集める |
| `cursor.fetchall()[0]` | 結果の最初の1行を取り出す |
| `dict(zip(columns, row))` | 列の名前と値を組にして、辞書にする。`load_table`は、これを全部の行で行う |

試し終わったら、`exit()`で対話モードを終わります。

### 書いてみよう

**作るファイル：** `07-db/01-sql/mini_select.py`（作業フォルダ`1-workspace`の中）

空のファイルを作ります。`07-db/01-sql`は、H1で作りました。まだない人（前の演習を飛ばした人など）は、先に`mkdir -p 07-db/01-sql`でフォルダを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
touch 07-db/01-sql/mini_select.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:07-db/01-sql/mini_select.py -->
**`07-db/01-sql/mini_select.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="07-db/01-sql/mini_select.py（ファイル全体の形）"
"""データベースが SELECT の裏でしていることを、Python で再現するプログラム。"""
import sqlite3

DB = "07-db/data/shop.db"


def load_table(conn, table):
    """① 表の行を、辞書のリストにする（完成済み）。"""
    cursor = conn.execute(f"SELECT * FROM {table}")
    columns = [c[0] for c in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]


def where(rows, column, value):
    """② column の値が value と同じ行だけを残す。"""
    ...  # 自分で書く


def order_by(rows, column, desc=False):
    """③ column の値で並べ替える。desc=True なら大きい順。"""
    ...  # 自分で書く


def select(rows, columns):
    """④ 必要な列だけを、タプルのリストにして取り出す。"""
    ...  # 自分で書く


SQL = ...  # 自分で書く（SQL を、3つの " で囲んだ文字列で）


if __name__ == "__main__":
    conn = sqlite3.connect(DB)
    rows = load_table(conn, "products")
    print(f"① FROM     {len(rows)}行")
    rows = where(rows, "category", "飲み物")
    print(f"② WHERE    {len(rows)}行")
    rows = order_by(rows, "price")
    print(f"③ ORDER BY {[r['name'] for r in rows]}")
    result = select(rows, ["name", "price"])
    print(f"④ SELECT   {result}")
    print(f"\nSQL の結果 {conn.execute(SQL).fetchall()}")
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""データベースが SELECT の裏でしていることを、Python で再現するプログラム。"""`
2. 使うモジュールを読み込みます：`import sqlite3`
3. 決まった値を、形のとおりに書きます。

4. 下準備の関数`load_table`は、形のとおりに打ち込みます。

5. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `where(rows, column, value)` | ② `column` の値が `value` と同じ行だけを残す。 |
    | `order_by(rows, column, desc=False)` | ③ `column` の値で並べ替える。`desc=True` なら大きい順。 |
    | `select(rows, columns)` | ④ 必要な列だけを、タプルのリストにして取り出す。 |

6. 次の値を、**自分で考えて**書きます：`SQL`（SQLを、3つの`"`で囲んだ文字列として書きます。中身は「書き方のヒント」を見ます）
7. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `where`：`rows` のうち、`row[column] == value` の行だけのリストを返す
- `order_by`：`sorted` と `key=lambda row: row[column]` を使い、`desc` なら `reverse=True` にする
- `select`：1行ごとに、`columns` の順に値を並べたタプルを作る
- `SQL`：上の Python と同じ結果になる SQL を書く。飲み物（`category = '飲み物'`）の名前と値段を、値段の安い順に
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 07-db/01-sql/make_db.py
python check.py B01-DB-001-H2
python 07-db/01-sql/mini_select.py
```

```text
① FROM     5行
② WHERE    2行
③ ORDER BY ['お茶', '牛乳']
④ SELECT   [('お茶', 120), ('牛乳', 200)]

SQL の結果 [('お茶', 120), ('牛乳', 200)]
```

**確認：** `check.py`で4/4になり、Pythonの結果とSQLの結果が同じなら成功です。

!!! question "考えてみよう　`B01-DB-001-Q3`"

    商品が1000万件ある表で、`WHERE`と`ORDER BY`のどちらを先に処理するほうが速いでしょうか。自分の書いた関数を、どの順番で呼ぶかで考えてください。

## Claudeと答え合わせしよう

```text
B01-DB-001-Q2
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - RDBは、データを表（行と列）で管理する。主キーで行を1つに決める
    - データを取り出すのは`SELECT 列 FROM 表 WHERE 条件 ORDER BY 列`
    - データを最初に戻したいときは、`make_db.py`を実行する

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `no such table: product` | 表の名前のつづり。`products`（最後に`s`） |
| 何も表示されない | 最後に`;`を付けたか。条件の文字が正しいか（`'果物'`） |
| `sqlite>`から抜けられない | `.quit`と打つ。または`Ctrl`＋`D` |

!!! next "次のレベル"

    中級では、`GROUP BY`での集計や、表の設計（正規化）を学びます。
