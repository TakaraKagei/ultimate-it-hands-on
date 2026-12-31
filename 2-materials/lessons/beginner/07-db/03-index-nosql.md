---
id: B01-DB-003
title: インデックス・トランザクション・NoSQL
level: 初級
area: データベース
required: true
time_min: 75
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  sqlite: "3.54"
sources:
  - title: "SQLite：EXPLAIN QUERY PLAN"
    url: "https://www.sqlite.org/eqp.html"
  - title: "SQLite：Transaction"
    url: "https://www.sqlite.org/lang_transaction.html"
---

# インデックス・トランザクション・NoSQL

## このページでできるようになること

- インデックスが何のためにあるか説明できる
- トランザクションで「全部やるか、全部やらないか」を保証できることを説明できる
- RDBとNoSQLの違いと使い分けを説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `07-db/03-index-nosql/index_tx.py` | 自分で作る（`B01-DB-003-H2`） |
| `07-db/data/` | 練習用のデータベースを作るSQL（`setup.sql`）と、作ったデータベース（`shop.db`） |

## まずイメージをつかもう

| 仕組み | たとえ |
|---|---|
| **インデックス** | 本の最後の「索引」。全ページを読まなくても、言葉のページが分かる |
| **トランザクション** | 銀行の振り込み。「Aさんから引く」と「Bさんに足す」は、両方成功するか、両方取り消すか |

## 仕組みを知ろう

### インデックス

データが100万行あると、条件に合う行を探すのに、全部の行を調べる必要があります。**インデックス**を作っておくと、目的の行をすばやく見つけられます。

ただし、インデックスにも保存場所が必要で、データを追加・変更するたびにインデックスも更新されます。よく検索する列にだけ作ります。

```mermaid
flowchart LR
  subgraph S["インデックスなし"]
    S1["1行目"] --> S2["2行目"] --> S3["…"] --> S4["最後の行"]
  end
  subgraph I["インデックスあり"]
    K["福岡"] -->|"索引を1回引く"| L["福岡の行のリスト"]
  end
```

### トランザクション

複数の操作をひとまとまりにして、「全部成功」か「全部取り消し」にする仕組みが**トランザクション**です。

```sql title="一般形"
BEGIN;          -- トランザクションを始める
SQLの文;        -- ひとまとまりにしたい操作（いくつでも）
COMMIT;         -- 確定する（取り消すときは、代わりに ROLLBACK;）
```

たとえば、AさんからBさんへ1000円を移すときは、次のようにします。

```sql
BEGIN;        -- ここから
UPDATE accounts SET balance = balance - 1000 WHERE name = 'A';
UPDATE accounts SET balance = balance + 1000 WHERE name = 'B';
COMMIT;       -- 確定する（取り消すときは ROLLBACK）
```

途中で失敗したら、`ROLLBACK`を実行すると`BEGIN`の前の状態に戻せます。

### NoSQL

表の形にこだわらない、RDB以外のデータベースをまとめて**NoSQL**と呼びます。

| 種類 | 形 | 向いている場面 |
|---|---|---|
| RDB | 表と行・列。表どうしを関係付ける | お金や在庫など、正確さが大事なデータ |
| キー・バリュー型 | キーと値の組（Pythonの辞書のよう） | ログイン状態の一時保存など、とにかく速く読み書きしたい |
| ドキュメント型 | JSONのようなデータをそのまま保存 | 項目がデータごとに違う、変わりやすいデータ |

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>インデックス（Index） | 検索を速くするための索引 |
| <span class="term-star">★</span>トランザクション（Transaction） | 複数の操作を「全部成功か全部取り消し」にする仕組み |
| <span class="term-star">★</span>NoSQL | 表の形にこだわらない、RDB以外のデータベース |
| ☆キー・バリュー型 | キーと値の組で保存するNoSQL |
| ☆ドキュメント型 | JSONのようなデータを保存するNoSQL |

## やってみよう　`B01-DB-003-H1`

### STEP 1：インデックスの効果を見る

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 07-db/01-sql/make_db.py
python -m sqlite3 07-db/data/shop.db
```

`EXPLAIN QUERY PLAN`を前に付けると、データベースがどう探すつもりかを表示します。

```sql title="一般形"
EXPLAIN QUERY PLAN SELECT文;                   -- どう探すつもりかを表示する（実行はしない）
CREATE INDEX インデックス名 ON 表名(列名);     -- その列のインデックスを作る
```

```sql
EXPLAIN QUERY PLAN SELECT * FROM customers WHERE city = '東京';
CREATE INDEX idx_customers_city ON customers(city);
EXPLAIN QUERY PLAN SELECT * FROM customers WHERE city = '東京';
```

**確認：** インデックスを作る前は`SCAN`（全部の行を調べる）、作った後は`SEARCH … USING INDEX`（索引で探す）に変われば成功です。

```text
(2, 0, 216, 'SCAN customers')
(3, 0, 62, 'SEARCH customers USING INDEX idx_customers_city (city=?)')
```

### STEP 2：トランザクションを取り消す

```sql
BEGIN;
DELETE FROM orders;
SELECT COUNT(*) FROM orders;
ROLLBACK;
SELECT COUNT(*) FROM orders;
```

**確認：** `DELETE`の直後は`(0,)`、`ROLLBACK`の後は`(6,)`に戻れば成功です。

!!! question "考えてみよう　`B01-DB-003-Q1`"

    ネットショップで「注文を受け付ける」とき、データベースでは「在庫を1減らす」と「注文を1件追加する」の2つを行います。

    トランザクションを使わずに、1つ目の操作の直後にサーバーが止まったら、どうなるでしょうか。

!!! question "考えてみよう　`B01-DB-003-Q2`"

    次のデータを保存するなら、RDBとキー・バリュー型のどちらが向いているでしょうか。理由も考えてください。

    1. 銀行口座の残高
    2. 「このユーザーは今ログインしている」という一時的な情報

終わったら`.quit`で終了し、`make_db.py`でデータを元に戻しておきましょう。

## インデックスとトランザクションをコードで確かめよう　`B01-DB-003-H2`

H1では、`EXPLAIN`の表示が`SCAN`から`SEARCH`に変わることを見ました。なぜインデックスがあると速いのか、そして`ROLLBACK`で何が守られるのかを、コードで確かめます。

`build_index`は、行を1回だけ全部見て、「値 → 行のリスト」の辞書を作ります。

```mermaid
flowchart TD
  R["rows<br>id=0 福岡<br>id=1 東京<br>id=2 福岡<br>…"] -->|"build_index(rows, city)"| X["index<br>福岡 → id=0, id=2, …<br>東京 → id=1, …"]
  X -->|"search(index, 福岡)<br>1回で取り出す"| F["福岡の行"]
```

`transfer`では、`with conn:`の中が1つのトランザクションになります。

```mermaid
flowchart TD
  B["with conn: に入る"] --> U1["送る人の残高から引く"]
  U1 --> U2["受け取る人の残高に足す"]
  U2 --> Q{"送る人の残高が<br>0未満になった？"}
  Q -->|"いいえ"| C["with を抜ける<br>COMMIT：2つとも確定"]
  Q -->|"はい"| E["ValueError を起こす"]
  E --> RB["ROLLBACK<br>2つの UPDATE を両方取り消す"]
```

### 設計で使う書き方を小さく試そう

**これから何をするか：** このあと`index_tx.py`で書く関数は、2種類です。

- **インデックスの関数**（`build_index`・`search`）：辞書を使います。辞書の`setdefault`と`get`は、04章03で試しました。
- **振り込みの関数**（`transfer`）：データベースの口座の表で、「送る人の残高から引く」「受け取る人の残高に足す」を行います。残高が足りなければ、2つとも取り消します。

`transfer`には、まだ使ったことのない書き方が2つ要ります。1つは、PythonからSQLを実行して、結果を受け取る書き方です。もう1つは、いくつかの変更をまとめて取り消す書き方です。また、最後の「動かして確かめる部分」にも、新しい書き方が3つあります。そこで、次の順に試します。

| 順 | 試すこと | 設計のどこで使うか |
|---|---|---|
| 1 | 練習用の口座の表を作る | `setup_accounts`（下準備として打ち込む関数）と同じことを、手で行う |
| 2 | SQLに値を入れて実行し、結果の行を取り出す | `transfer`で、残高を引く・足す（UPDATE）、残高を調べる（SELECT） |
| 3 | `with conn:`で、変更をまとめて確定する・取り消す | `transfer`で、残高が足りないとき、2つのUPDATEを両方取り消す |
| 4 | でたらめに選ぶ・大きな数を読みやすく書く | 最後の部分で、10万行の試しのデータを作り、調べた回数を表示する |

ターミナルで対話モードを始めます。1から4まで、同じ対話モードのまま続けて試します（1で作った表を、2と3でも使うためです）。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

#### 1. 練習用の口座の表を作る

**目的：** 2と3で試すための、口座の表を用意します。中身は、`setup_accounts`が作る表と同じ「山田さん1000円・佐藤さん500円」です。

```python title="一般形"
接続 = sqlite3.connect(":memory:")   # メモリの中だけに、データベースを作る
接続.execute("SQL")                  # SQLを1つ実行する
接続.executemany("SQL", リスト)        # リストの要素ごとに、同じSQLを実行する
接続.commit()                        # ここまでの変更を確定する
```

```pycon
>>> import sqlite3
>>> conn = sqlite3.connect(":memory:")
>>> conn.execute("CREATE TABLE accounts (name TEXT, balance INTEGER)")
<sqlite3.Cursor object at 0x109a45bc0>
>>> conn.executemany("INSERT INTO accounts VALUES (?, ?)", [("山田", 1000), ("佐藤", 500)])
<sqlite3.Cursor object at 0x109a45c40>
>>> conn.commit()
```
上から順に、次のことをしています。

| 行 | すること |
|---|---|
| `import sqlite3` | SQLiteをPythonから使うモジュールを読み込む |
| `sqlite3.connect(":memory:")` | データベースに接続する。`":memory:"`は「ファイルを作らず、メモリの中だけに作る」という意味。対話モードを終わると消えるので、試すのに向いている |
| `conn.execute("CREATE TABLE …")` | 口座の表`accounts`（名前と残高）を作る |
| `conn.executemany(…)` | リストの2つの組で、`INSERT`を2回実行する。`?`には、組の値が順に入る（`?`は2で説明します） |
| `conn.commit()` | ここまでの変更を確定する |

`<sqlite3.Cursor object at 0x…>`は、`execute`が返した**カーソル**（実行の結果を受け取るもの）の表示です。対話モードでは、返した値が表示されるだけなので、気にしなくてかまいません（`0x…`の数字は、毎回変わります）。

#### 2. SQLに値を入れて実行し、結果の行を取り出す

**目的：** `transfer`では、「`sender`さんの残高から`amount`円を引く」のように、SQLの中に変数の値を入れます。また、引いたあとの残高を調べて、0未満かどうかを確かめます。そのための書き方を試します。

```python title="一般形"
接続.execute("… ? … ? …", (値, 値))   # ? の所に、タプルの値が順に入る
接続.execute("… ? …", (値,))          # 値が1つでも、タプルにする（, が要る）
カーソル.fetchone()                    # 結果の行を1つ、タプルで返す（ないときは None）
```

まず、山田さんの残高を調べます（SELECT）。

```pycon
>>> row = conn.execute("SELECT balance FROM accounts WHERE name = ?", ("山田",)).fetchone()
>>> row
(1000,)
>>> row[0]
1000
```
| 行 | すること |
|---|---|
| `conn.execute("SELECT … WHERE name = ?", ("山田",))` | `?`の所に`"山田"`を入れて、SELECTを実行する。値が1つでも`("山田",)`とタプルにする（`,`がないと、ただの文字列になる） |
| `.fetchone()` | 結果の最初の1行を、タプルで受け取る。ここでは`(1000,)`（残高の列だけのタプル） |
| `row[0]` | タプルの0番目で、残高の数`1000`を取り出す |

次に、残高を変えます（UPDATE）。`balance = balance - ?`は「今の残高から、`?`の値を引いた値にする」という意味です。`?`が2つあるので、値も2つのタプルで渡します。`transfer`では、`100`と`"山田"`の所に、引数の`amount`と`sender`を入れることになります。

```pycon
>>> conn.execute("UPDATE accounts SET balance = balance - ? WHERE name = ?", (100, "山田"))
<sqlite3.Cursor object at 0x109a45c40>
>>> conn.execute("SELECT name, balance FROM accounts").fetchall()
[('山田', 900), ('佐藤', 500)]
```
| 行 | すること |
|---|---|
| `conn.execute("UPDATE … - ? WHERE name = ?", (100, "山田"))` | 1つ目の`?`に`100`、2つ目の`?`に`"山田"`が入る。山田さんの残高から100円を引く |
| `.fetchall()` | 結果の行を全部、リストで受け取る。山田さんが900円になっている |

ここではまだ`commit()`をしていないので、この変更は確定していません。3で、確定と取り消しを試します。

#### 3. `with conn:`で、変更をまとめて確定する・取り消す

**目的：** `transfer`の「引く」と「足す」は、2つで1つの仕事です。片方だけが行われると、お金が消えたり増えたりします。そこで、`with conn:`を使って、「途中でエラーが起きたら、中の変更を全部取り消す」ようにします。その動きを、成功する場合と、失敗する場合の両方で確かめます。

```python title="一般形"
with 接続:            # この中の変更が、1つのトランザクションになる
    接続.execute(…)   # 最後までエラーがなければ、抜けるときに確定（コミット）
    接続.execute(…)   # 途中でエラーが起きたら、中の変更を全部取り消し（ロールバック）
```

**成功する場合：** エラーが起きなければ、`with`を抜けるときに確定します。2で引いた100円も、ここで一緒に確定します。

```pycon
>>> with conn:
...     conn.execute("UPDATE accounts SET balance = balance + ? WHERE name = ?", (100, "佐藤"))
...
<sqlite3.Cursor object at 0x109a45bc0>
>>> conn.execute("SELECT name, balance FROM accounts").fetchall()
[('山田', 900), ('佐藤', 600)]
```
佐藤さんに100円が足され、山田さん900円・佐藤さん600円で確定しました。

**失敗する場合：** `with`の中でエラーを起こします。`raise ValueError("説明")`は、わざとエラーを起こす書き方です。エラーで止まらないように、全体を`try`と`except`で囲みます。

```pycon
>>> try:
...     with conn:
...         conn.execute("UPDATE accounts SET balance = balance - ? WHERE name = ?", (300, "山田"))
...         raise ValueError("ここで失敗した")
... except ValueError as error:
...     print(error)
...
<sqlite3.Cursor object at 0x109a45dc0>
ここで失敗した
>>> conn.execute("SELECT name, balance FROM accounts").fetchall()
[('山田', 900), ('佐藤', 600)]
```
| 行 | すること |
|---|---|
| `with conn:` | ここからトランザクションを始める |
| `conn.execute("UPDATE … - ? …", (300, "山田"))` | 山田さんの残高から300円を引く（カーソルの表示が出る） |
| `raise ValueError("ここで失敗した")` | わざとエラーを起こす。この時点で`with`の中の変更は取り消される |
| `except ValueError as error:`・`print(error)` | エラーを受け止めて、その説明（`ここで失敗した`）を表示する |
| 最後の`SELECT` | 山田さんは900円のまま。300円を引いた変更は、取り消された |

`transfer`では、この`raise`を、「引いたあとの`sender`さんの残高が0未満なら`raise ValueError(…)`」という形で書きます。残高の調べ方は、2で試した`SELECT`と`fetchone()`です。

#### 4. でたらめに選ぶ・大きな数を読みやすく書く

**目的：** 最後の「動かして確かめる部分」は、形のとおりに打ち込みます。そこに出てくる新しい書き方を、意味が分かるように試しておきます。この部分では、10万行の試しのデータを作り、それぞれの探し方で調べた回数を表示します。

```python title="一般形"
random.seed(数)           # でたらめの選び方を、毎回同じにする
random.choice(リスト)      # リストから、1つをでたらめに選ぶ
100_000                   # 数の中の _ は区切り。100000 と同じ
f"{数:,}"                 # 3けたごとに , を入れて表示する
```

```pycon
>>> import random
>>> random.seed(0)
>>> random.choice(["東京", "大阪", "福岡"])
'大阪'
>>> 100_000
100000
>>> f"{100000:,}回"
'100,000回'
```
| 行 | すること | 設計のどこで使うか |
|---|---|---|
| `random.seed(0)`・`random.choice(…)` | 毎回同じ並びで、都市を1つでたらめに選ぶ（03章01） | 10万行の、それぞれの行の都市を決める |
| `100_000` | 10万を、けたを読みやすく書く | 作る行の数 |
| `f"{100000:,}回"` | `100,000回`のように、`,`を入れて表示する | 「インデックスなし」で調べた回数の表示 |

試し終わったら、`exit()`で対話モードを終わります。

### 書いてみよう

**作るファイル：** `07-db/03-index-nosql/index_tx.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 07-db/03-index-nosql
touch 07-db/03-index-nosql/index_tx.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:07-db/03-index-nosql/index_tx.py -->
**`07-db/03-index-nosql/index_tx.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="07-db/03-index-nosql/index_tx.py（ファイル全体の形）"
"""インデックスが速い理由と、トランザクションの「全部やるか、全部やらないか」をコードで確かめる。"""
import random
import sqlite3


# ---------- インデックス ----------
def scan(rows, city):
    """インデックスなし：全部の行を1つずつ調べる。(見つかった行, 調べた回数) を返す。"""
    found = []
    checks = 0
    for row in rows:
        checks += 1
        if row["city"] == city:
            found.append(row)
    return found, checks


def build_index(rows, column):
    """インデックスを作る：値 → その値を持つ行のリスト、という辞書。"""
    ...  # 自分で書く


def search(index, city):
    """インデックスあり：辞書で一度に探す。(見つかった行, 調べた回数) を返す。"""
    ...  # 自分で書く


# ---------- トランザクション ----------
def setup_accounts():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE accounts (name TEXT PRIMARY KEY, balance INTEGER NOT NULL)")
    conn.executemany("INSERT INTO accounts VALUES (?, ?)", [("山田", 1000), ("佐藤", 500)])
    conn.commit()
    return conn


def transfer(conn, sender, receiver, amount):
    """sender から receiver へ amount 円を振り込む。残高が足りなければ、何も変えずに ValueError。"""
    ...  # 自分で書く


def balances(conn):
    result = {}
    for name, balance in conn.execute("SELECT name, balance FROM accounts ORDER BY name").fetchall():
        result[name] = balance
    return result


if __name__ == "__main__":
    random.seed(0)
    cities = ["東京", "大阪", "名古屋", "福岡", "札幌"] + [f"町{i}" for i in range(995)]
    rows = [{"id": i, "city": random.choice(cities)} for i in range(100_000)]
    found, checks = scan(rows, "福岡")
    print(f"インデックスなし：{len(found)}行見つけるのに {checks:,} 回調べた")
    index = build_index(rows, "city")
    found, checks = search(index, "福岡")
    print(f"インデックスあり：{len(found)}行見つけるのに {checks} 回調べた")

    conn = setup_accounts()
    print(f"\n最初の残高        {balances(conn)}")
    transfer(conn, "山田", "佐藤", 300)
    print(f"300円振り込んだ後 {balances(conn)}")
    try:
        transfer(conn, "佐藤", "山田", 5000)
    except ValueError as error:
        print(f"5000円は失敗：{error}")
    print(f"失敗した後        {balances(conn)}")
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""インデックスが速い理由と、トランザクションの「全部やるか、全部やらないか」をコードで確かめる。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 下準備の関数`scan`は、形のとおりに打ち込みます。

4. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `build_index(rows, column)` | インデックスを作る：値 → その値を持つ行のリスト、という辞書。 |
    | `search(index, city)` | インデックスあり：辞書で一度に探す。(見つかった行, 調べた回数) を返す。 |

5. 下準備の関数`setup_accounts`は、形のとおりに打ち込みます。

6. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `transfer(conn, sender, receiver, amount)` | `sender` から `receiver` へ `amount` 円を振り込む。残高が足りなければ、何も変えずに ValueError。 |

7. 下準備の関数`balances`は、形のとおりに打ち込みます。

8. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `build_index`：`index[row[column]]` のリストに `row` を足す（まだなければ空のリストから）
- `search`：`index` から `city` の行のリストを取り出す（なければ空のリスト）。調べた回数は 1
- `transfer`：「`with conn:`」の中に、2つの UPDATE と残高のチェックを入れる。`with conn:` の中でエラーが起きると、中で行った変更はすべて取り消される（ロールバック）
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-DB-003-H2
python 07-db/03-index-nosql/index_tx.py
```

```text
インデックスなし：95行見つけるのに 100,000 回調べた
インデックスあり：95行見つけるのに 1 回調べた

最初の残高        {'佐藤': 500, '山田': 1000}
300円振り込んだ後 {'佐藤': 800, '山田': 700}
5000円は失敗：佐藤さんの残高が足りません
失敗した後        {'佐藤': 800, '山田': 700}
```

インデックスは、本の後ろにある「索引」と同じです。作るのに手間と場所がかかりますが、探すのは速くなります。本物のデータベースは、辞書ではなく**B木**という、並び順を保ったまま速く探せる形を使っています。

5000円の振り込みは、「佐藤さんから引く」と「山田さんに足す」の2つで1つの仕事です。残高が足りないと分かったとき、`with conn:`の中の変更は両方とも取り消されました。

**確認：** `check.py`で4/4になれば成功です。

!!! question "考えてみよう　`B01-DB-003-Q3`"

    `transfer`から`with conn:`をなくし、エラーのときに何も取り消さないようにしたら、5000円の振り込みが失敗した後、残高はどうなるでしょうか。予想してから、コードを変えて試してください（試した後は元に戻します）。

## Claudeと答え合わせしよう

```text
B01-DB-003-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - インデックスは検索を速くする索引。ただし保存場所と更新の手間がかかる
    - トランザクションで、複数の操作を「全部成功か全部取り消し」にできる
    - 正確さが大事ならRDB、速さや柔軟さが大事ならNoSQLも選択肢になる

!!! next "次のレベル"

    中級では、トランザクションの分離レベルや、データベースのバックアップ・レプリケーションを学びます。
