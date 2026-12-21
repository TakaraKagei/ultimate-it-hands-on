---
id: B01-DB-003
title: インデックス・トランザクション・NoSQL
level: 初級
area: データベース
required: true
time_min: 30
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

## まずイメージをつかもう

| 仕組み | たとえ |
|---|---|
| **インデックス** | 本の最後の「索引」。全ページを読まなくても、言葉のページが分かる |
| **トランザクション** | 銀行の振り込み。「Aさんから引く」と「Bさんに足す」は、両方成功するか、両方取り消すか |

## 仕組みを知ろう

### インデックス

データが100万行あると、条件に合う行を探すのに、全部の行を調べる必要があります。**インデックス**を作っておくと、目的の行をすばやく見つけられます。

ただし、インデックスにも保存場所が必要で、データを追加・変更するたびにインデックスも更新されます。よく検索する列にだけ作ります。

### トランザクション

複数の操作をひとまとまりにして、「全部成功」か「全部取り消し」にする仕組みが**トランザクション**です。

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
cd ~/ultimate-it-hands-on
source .venv/bin/activate
python exercises/beginner/db/data/setup.py
python -m sqlite3 exercises/beginner/db/data/shop.db
```

`EXPLAIN QUERY PLAN`を前に付けると、データベースがどう探すつもりかを表示します。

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

終わったら`.quit`で終了し、`setup.py`でデータを元に戻しておきましょう。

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
