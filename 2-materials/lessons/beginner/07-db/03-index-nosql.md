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

下準備の関数と`transfer`で使う書き方を、対話モードで試しておきます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

`sqlite3.connect(":memory:")`は、ファイルを作らず、メモリの中だけにデータベースを作ります。プログラムが終わると消えるので、試すのに便利です。

```python title="一般形"
接続.execute("… ? … ? …", (値, 値))   # ? の所に、タプルの値が順に入る
接続.executemany("SQL", リスト)        # リストの要素ごとに、同じSQLを実行する
接続.commit()                          # ここまでの変更を確定する
カーソル.fetchone()                    # 結果の行を1つだけ返す（ないときは None）
```

SQLの中の`?`は、あとから値を入れる場所です。`conn.execute(SQL, (値, 値))`のように、値をタプルで渡します。値が1つのときも`(値,)`とタプルにします（`,`がないとタプルになりません）。`conn.executemany(SQL, リスト)`は、リストの要素1つずつで、同じSQLを何回も実行します。`conn.commit()`は、ここまでの変更を確定します。

```pycon
>>> import sqlite3
>>> conn = sqlite3.connect(":memory:")
>>> conn.execute("CREATE TABLE accounts (name TEXT, balance INTEGER)")
<sqlite3.Cursor object at 0x109dbadc0>
>>> conn.executemany("INSERT INTO accounts VALUES (?, ?)", [("山田", 1000), ("佐藤", 500)])
<sqlite3.Cursor object at 0x109dbae40>
>>> conn.commit()
>>> conn.execute("SELECT balance FROM accounts WHERE name = ?", ("山田",)).fetchone()
(1000,)
>>> row = conn.execute("SELECT balance FROM accounts WHERE name = ?", ("山田",)).fetchone()
>>> row[0]
1000
```

`<sqlite3.Cursor object at 0x…>`は、`execute`が返したカーソルの表示です。対話モードでは表示されますが、気にしなくてかまいません。`カーソル.fetchone()`は、結果の最初の1行だけをタプルで返します。

`with conn:`と書くと、その中の変更が1つのトランザクションになります。中でエラーが起きなければ確定（コミット）、エラーが起きれば全部取り消し（ロールバック）です。

```pycon
>>> try:
...     with conn:
...         conn.execute("UPDATE accounts SET balance = balance - 300 WHERE name = ?", ("山田",))
...         raise ValueError("ここで失敗した")
... except ValueError as error:
...     print(error)
...
<sqlite3.Cursor object at 0x109dbabc0>
ここで失敗した
>>> conn.execute("SELECT name, balance FROM accounts").fetchall()
[('山田', 1000), ('佐藤', 500)]
```

`try`の中のカーソルの表示のあとに、`except`の`print`が表示されています。`with`の中で300円を引きましたが、そのあとのエラーで取り消されたので、山田さんは1000円のままです。

`random.choice(リスト)`は、リストから1つをでたらめに選びます。`random.seed(0)`で、毎回同じ選び方になります（03章01）。数の中の`_`は読みやすくするための区切りで、`100_000`は`100000`と同じです。

f文字列で`{数:,}`と書くと、3けたごとに`,`を入れて表示します。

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
