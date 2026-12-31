---
id: B01-DB-002
title: データを変更する・表をつなぐ
level: 初級
area: データベース
required: true
time_min: 40
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
  sqlite: "3.54"
sources:
  - title: "SQLite：SQL As Understood By SQLite"
    url: "https://www.sqlite.org/lang.html"
---

# データを変更する・表をつなぐ

## このページでできるようになること

- `INSERT`・`UPDATE`・`DELETE`でデータを変更できる
- `JOIN`で、複数の表を組み合わせて取り出せる
- `WHERE`を付け忘れる危険を説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `07-db/02-crud-join/queries.py` | 自分で作る（`B01-DB-002-H1`） |
| `07-db/data/` | 練習用のデータベースを作るSQL（`setup.sql`）と、作ったデータベース（`shop.db`） |
| `07-db/02-crud-join/broken/` | 不具合を調べる演習で使うプログラム |

## まずイメージをつかもう

データの操作は、基本の4つ（**CRUD**）でできています。

| 操作 | 意味 | SQL |
|---|---|---|
| Create | 追加する | `INSERT` |
| Read | 読む | `SELECT` |
| Update | 変える | `UPDATE` |
| Delete | 消す | `DELETE` |

注文の表`orders`には、客や商品の名前ではなく、番号（`customer_id`、`product_id`）だけが入っています。名前を知るには、ほかの表と番号で**つなぐ**必要があります。

```mermaid
flowchart LR
  O["orders<br>customer_id: 1<br>product_id: 4<br>quantity: 1"] -- "customer_id = id" --> C["customers<br>id: 1<br>name: 山田"]
  O -- "product_id = id" --> P["products<br>id: 4<br>name: 牛乳"]
```

## 仕組みを知ろう

### 追加・変更・削除

```sql title="一般形"
INSERT INTO 表名 (列名, 列名) VALUES (値, 値);    -- 行を追加する（列と値は、同じ順番で並べる）
UPDATE 表名 SET 列名 = 値 WHERE 条件;           -- 条件に合う行の値を変える
DELETE FROM 表名 WHERE 条件;                    -- 条件に合う行を消す
```

たとえば、次のようになります。

```sql
INSERT INTO products (name, price, category) VALUES ('ぶどう', 300, '果物');
UPDATE products SET price = 280 WHERE name = 'ぶどう';
DELETE FROM products WHERE name = 'ぶどう';
```

`UPDATE`と`DELETE`の`WHERE`は、「どの行を」変えるか・消すかの条件です。**`WHERE`がないと、すべての行が対象になります。**

### JOIN

```sql title="一般形"
SELECT 表名.列名, 表名.列名
FROM 表名
JOIN つなぐ表名 ON 表名.列名 = つなぐ表名.列名;   -- 条件に合う行どうしをつなぐ（JOIN は何回でも書ける）
```

たとえば、注文（orders）に、客（customers）と商品（products）をつなぎます。

```sql
SELECT customers.name, products.name, orders.quantity
FROM orders
JOIN customers ON orders.customer_id = customers.id
JOIN products ON orders.product_id = products.id;
```

```mermaid
flowchart LR
  O["orders の id=3 の行<br>customer_id = 2<br>product_id = 2<br>quantity = 5"]
  O -->|"customer_id = customers.id"| C["customers の id=2<br>佐藤"]
  O -->|"product_id = products.id"| P["products の id=2<br>バナナ"]
  C --> R["結果の1行<br>佐藤、バナナ、5"]
  P --> R
```

`JOIN 表 ON 条件`で、条件に合う行どうしをつなぎます。同じ名前の列（`name`）があるので、`表.列`の形で書き分けます。

番号でつなぐのは、同じ情報をあちこちに書かないためです。客の名前が変わっても、`customers`の1か所を直すだけで済みます。`orders.customer_id`のように、別の表の主キーを指す列を**外部キー**と呼びます。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>CRUD | データの基本操作。追加・読み取り・更新・削除 |
| <span class="term-star">★</span>JOIN | 複数の表を、条件でつないで取り出すこと |
| ☆外部キー（Foreign Key） | 別の表の主キーを指す列 |

## やってみよう

練習用のデータベースを最初の状態にしてから接続して、試します。`shop.db`がまだない人も、`make_db.py`で作れます（作り方は`B01-DB-001`のH1）。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 07-db/01-sql/make_db.py
python -m sqlite3 07-db/data/shop.db
```

```sql
INSERT INTO products (name, price, category) VALUES ('ぶどう', 300, '果物');
SELECT * FROM products WHERE name = 'ぶどう';
```

**確認：** `(6, 'ぶどう', 300, '果物')`と表示されれば成功です。`id`は自動で6になりました。

行の数を数えるには、`COUNT(*)`を使います。

```sql title="一般形"
SELECT COUNT(*) FROM 表名 [WHERE 条件];   -- 行の数を数える
```

```sql
DELETE FROM products WHERE name = 'ぶどう';
SELECT COUNT(*) FROM products;
```

**確認：** `(5,)`と表示されれば、ぶどうが削除されています。`COUNT(*)`は行の数を数えます。

!!! question "考えてみよう　`B01-DB-002-Q1`"

    `orders`の表だけを`SELECT * FROM orders;`で見ると、`(2, 1, 4, 1)`という行があります。

    これは「誰が・何を・いくつ」注文したものでしょうか。`customers`と`products`を見て調べてください。

調べ終わったら、`.quit`で`sqlite>`を終了します。

## 自分で書いてみよう　`B01-DB-002-H1`

**作るファイル：** `07-db/02-crud-join/queries.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 07-db/02-crud-join
touch 07-db/02-crud-join/queries.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="07-db/02-crud-join/queries.py"
# SQLを書いて、データベースから情報を取り出そう
# データの中身は 07-db/data/setup.sql を見てください

# TODO 1: 値段が100円以上の商品の「名前」と「値段」を、値段の高い順に取り出そう
# ヒント：SELECT 列 FROM 表 WHERE 条件 ORDER BY 列 DESC
Q1 = """
...
"""

# TODO 2: 注文ごとに「客の名前」「商品名」「個数」を、注文のid順に取り出そう
# ヒント：orders に customers と products を JOIN する
#   SELECT customers.name, products.name, orders.quantity
#   FROM orders
#   JOIN customers ON orders.customer_id = customers.id
#   JOIN ...
Q2 = """
...
"""

# TODO 3: 「みかん」の値段だけを 90 円に変えよう
# 注意：WHERE を忘れると、すべての商品の値段が変わってしまう
Q3 = """
...
"""
```

3つのSQLを書きます。

TODO 3の`UPDATE`は、`WHERE`があるかないかで、変わる行の数が大きく違います。

```mermaid
flowchart LR
  U1["UPDATE products SET price = 90<br>WHERE name = みかん"] --> R1["みかんの1行だけ変わる"]
  U2["UPDATE products SET price = 90<br>（WHERE なし）"] --> R2["5行すべてが90円になる"]
```

- TODO 1：100円以上の商品の名前と値段を、高い順に
- TODO 2：注文ごとに、客の名前・商品名・個数を（JOIN）
- TODO 3：みかんの値段だけを90円に

`sqlite>`で試しながら書くと、書きやすくなります（試した後は`make_db.py`で元に戻せます）。

```bash
python check.py B01-DB-002-H1
```

## 結果を確認しよう

```text
✅ 1 100円以上の商品を高い順に
✅ 2 JOINで注文の一覧
✅ 3 みかんだけ値段を変える

合格：3/3。Claudeと答え合わせをしてみよう。
```

`check.py`は、毎回メモリ上に最初の状態のデータベースを作ってから試すので、`shop.db`は変わりません。

## エラーを読んでみよう　`B01-DB-002-R1`

`broken/update_bug.py`は、みかんを90円に値上げするはずのプログラムです。練習用のデータで実行してみます。

```bash
python 07-db/02-crud-join/broken/update_bug.py
```

```text
りんご 90 円
バナナ 90 円
みかん 90 円
牛乳 90 円
お茶 90 円
```

エラーは出ませんが、結果がおかしいです。

!!! question "調べてみよう　`B01-DB-002-R1`"

    1. 何が起きたのでしょうか。`update_bug.py`のSQLを読んで、原因を説明してください。
    2. どう直せばよいでしょうか。
    3. 本物のお店のデータベースでこれが起きたら、どんな困ったことになるでしょうか。防ぐ工夫も考えてください。

## Claudeと答え合わせしよう

```text
B01-DB-002-R1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - データの基本操作はCRUD（`INSERT`・`SELECT`・`UPDATE`・`DELETE`）
    - `JOIN`で、番号（外部キー）を使って表をつなぐ
    - `UPDATE`と`DELETE`は、`WHERE`を付け忘れるとすべての行が変わる

## 片付け

データを最初の状態に戻します。

```bash
python 07-db/01-sql/make_db.py
```

!!! next "次のレベル"

    中級では、`LEFT JOIN`など、つなぎ方の種類や、集計を学びます。
