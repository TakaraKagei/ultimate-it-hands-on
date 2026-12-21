---
id: B01-CAP-003
title: APIを作ろう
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
  - title: "Python ドキュメント：http.server"
    url: "https://docs.python.org/ja/3/library/http.server.html"
  - title: "MDN：HTTP リクエストメソッド"
    url: "https://developer.mozilla.org/ja/docs/Web/HTTP/Reference/Methods"
---

# APIを作ろう

## このページでできるようになること

- 送られてきたデータを、サーバーで確かめられる
- GETとPOSTのAPIを作り、データベースの層とつなげられる
- 正しいステータスコード（200・201・400・404）を返せる

## まずイメージをつかもう

APIの層は、お店の受付です。注文（リクエスト）を受け取り、中身を確かめ、問題なければ奥（データベースの層）に回し、結果を返します。

```mermaid
flowchart TB
  R["POST /api/notes"] --> J{"JSONとして<br>読める？"}
  J -- "いいえ" --> E1["400<br>JSONの形が正しくありません"]
  J -- "はい" --> V{"validate<br>ルールに合う？"}
  V -- "いいえ" --> E2["400<br>エラーの文"]
  V -- "はい" --> A["add_note"] --> OK["201<br>追加した id を返す"]
```

## 仕組みを知ろう

### validate関数

`validate`は、問題があれば**エラーの文**を、なければ`None`を返します。

| 書き方 | 意味 |
|---|---|
| `isinstance(x, str)` | `x`が文字列かどうか |
| `isinstance(x, int)` | `x`が整数かどうか |
| `len(title.strip())` | 前後の空白を除いた文字数 |
| `1 <= n <= 100` | `n`が1以上100以下かどうか |

注意：Pythonでは`True`と`False`も`int`の仲間です（`isinstance(True, int)`は`True`）。`"minutes": true`のようなJSONを防ぐため、`bool`を先に除きます。

### サーバーとデータベースの層をつなぐ

```python
conn = notes_db.connect(self.db_path)
try:
    ...  # notes_db の関数を使う
finally:
    conn.close()  # エラーが起きても、必ず接続を閉じる
```

`try`と`finally`を使うと、途中でエラーが起きても、`finally`の中は必ず実行されます。

## コードを読もう

`exercises/beginner/cap/app/server.py`の`do_GET`の最初の部分（`FILES`を配るところ）と、`do_POST`の最初の部分を読みます。

!!! question "読んで説明しよう　`B01-CAP-003-Q1`"

    1. `do_POST`の`length = int(self.headers.get("Content-Length", 0))`は、何のためにあるでしょうか。
    2. JSONとして読めないデータが送られてきたとき、サーバーはどうしていますか。もしこの部分がなかったら、どうなるでしょうか。

## 自分で書いてみよう　`B01-CAP-003-H1`

`server.py`の4つの`____`を書き換えます。

- TODO 4・5：`validate`で、`title`と`minutes`のルールを確かめる
- TODO 6：`GET /api/notes`で、一覧と合計を返す
- TODO 7：`POST /api/notes`で、確かめてから追加し、`201`を返す

```bash
python exercises/beginner/cap/003/check.py
```

## 結果を確認しよう

```text
✅ 1 入力を確かめる
✅ 2 一覧を返す
✅ 3 メモを追加する
✅ 4 おかしな入力は400

合格：4/4。Claudeと答え合わせをしてみよう。
```

合格したら、サーバーを起動して、06章と同じように`curl`で試します。

```bash
python exercises/beginner/cap/app/server.py
```

別のターミナルで実行します。

```bash
curl -i -X POST http://127.0.0.1:8005/api/notes -H "Content-Type: application/json" -d '{"title": "SQLのJOIN", "minutes": 30}'
curl -X POST http://127.0.0.1:8005/api/notes -H "Content-Type: application/json" -d '{"title": "", "minutes": 30}'
curl http://127.0.0.1:8005/api/notes
```

```text
HTTP/1.0 201 Created
…
{"error": "title は1〜100文字で入力してください"}
{"notes": [{"id": 1, "title": "SQLのJOIN", "minutes": 30, "created_at": "2026-12-21 11:19:41"}], "total_minutes": 30}
```

CAP-002で試したメモが残っていれば、それも一覧に出ます。確かめたら、サーバーを`Ctrl + C`で止めて、コミットします。

```bash
git add exercises/beginner/cap/app/server.py
git commit -m "Add notes API with input validation"
```

!!! question "考えてみよう　`B01-CAP-003-Q2`"

    おかしな入力に`400`ではなく`500`を返したり、エラーで止まって何も返さなかったりすると、APIを使う側（画面を作る人）は、どんなことに困るでしょうか。

## Claudeと答え合わせしよう

```text
B01-CAP-003-Q2
私の考え：
（ここに書く）
```

エラーが出て分からないときは、Claude Codeにエラー調査の相棒になってもらいましょう。

```text
B01-CAP-003-H1 の check.py で、次のエラーが出ました：（エラーを貼る）
私は、原因は（自分の考え）だと思います。
答えのコードは書かずに、どこを確かめればよいか、ヒントをください。
```

!!! essential "ここが大事"

    - サーバーは、受け取ったデータを必ず確かめてから使う
    - 結果に合ったステータスコードを返す（成功201、入力の間違い400）
    - 接続は`finally`で必ず閉じる

## よくあるつまずき

| 症状 | 原因と対処 |
|---|---|
| `Address already in use` | 前に起動したサーバーが残っています。`Ctrl + C`で止めるか、06章の`lsof`で探します |
| `ModuleNotFoundError: No module named 'notes_db'` | `server.py`は、`app`フォルダの`notes_db.py`を読みます。ファイルの場所を確認します |
| 日本語が`\u5b66`のように表示される | `json.dumps`の`ensure_ascii=False`を確認します（`send_json`は設定済み） |

!!! next "次のレベル"

    中級では、FastAPIなどのフレームワークで、入力の確認やAPIの説明書（OpenAPI）を自動で作る方法を学びます。
