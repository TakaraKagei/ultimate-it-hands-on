---
id: B01-DB-001
title: データベースとSQLの基本
level: 初級
area: データベース
required: true
time_min: 30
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

## まずイメージをつかもう

学校の名簿や、お店の商品リストを、表計算ソフトの表で管理することがあります。データが増え、何人もが同時に使うようになると、表計算ソフトでは大変になります。

**データベース**は、たくさんのデータを整理して保存し、すばやく正確に取り出すための仕組みです。データを表の形で管理するものを**リレーショナルデータベース**（RDB）と呼びます。

```mermaid
erDiagram
  customers ||--o{ orders : "注文する"
  products ||--o{ orders : "注文される"
  customers {
    int id PK
    text name
    text city
  }
  products {
    int id PK
    text name
    int price
    text category
  }
  orders {
    int id PK
    int customer_id FK
    int product_id FK
    int quantity
  }
```

## 仕組みを知ろう

### 表・行・列

`products`（商品）の表は、次のようになっています。

| id | name | price | category |
|---|---|---|---|
| 1 | りんご | 150 | 果物 |
| 2 | バナナ | 100 | 果物 |
| 3 | みかん | 80 | 果物 |

| 用語 | 意味 | この表では |
|---|---|---|
| 表（テーブル） | 同じ種類のデータの集まり | 商品の表 |
| 行（レコード） | 1件分のデータ | りんごの行 |
| 列（カラム） | データの項目 | name、price など |
| 主キー | 行を1つに決めるための列。同じ値は入らない | id |

### SQL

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

```bash
cd ~/ultimate-it-hands-on
source .venv/bin/activate
python exercises/beginner/db/data/setup.py
```

**確認：** `✅ exercises/beginner/db/data/shop.db を作りました（最初の状態）`と表示されれば成功です。このコマンドを使えば、いつでもデータを最初の状態に戻せます。

### STEP 2：データベースに接続する

```bash
python -m sqlite3 exercises/beginner/db/data/shop.db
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

## Claudeと答え合わせしよう

```text
B01-DB-001-Q2
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - RDBは、データを表（行と列）で管理する。主キーで行を1つに決める
    - データを取り出すのは`SELECT 列 FROM 表 WHERE 条件 ORDER BY 列`
    - データを最初に戻したいときは、`setup.py`を実行する

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `no such table: product` | 表の名前のつづり。`products`（最後に`s`） |
| 何も表示されない | 最後に`;`を付けたか。条件の文字が正しいか（`'果物'`） |
| `sqlite>`から抜けられない | `.quit`と打つ。または`Ctrl`＋`D` |

!!! next "次のレベル"

    中級では、`GROUP BY`での集計や、表の設計（正規化）を学びます。
