---
id: B01-DB-004
title: 第2部 確認問題
level: 初級
area: データベース
required: true
time_min: 50
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
---

# 第2部 確認問題

第2部「作る」（04 プログラミング・05 Git・06 Web・07 データベース）のまとめです。

## ここまでで、できるようになったこと

- Pythonで小さなプログラムを書き、テストで確かめられる
- Gitで変更を記録し、GitHubでPR・レビュー・マージができる
- Webページを作り、PythonでAPIを動かせる
- SQLでデータベースを操作できる

## 問題

1問ずつ、自分の考えを`progress/notes.md`に書いてから、Claudeと答え合わせしましょう。

!!! question "`B01-DB-004-Q1`"

    PROG-004のエラー`TypeError: can only concatenate str (not "int") to str`と、WEB-003の`OSError: Address already in use`。この2つのエラーを解決したときの考え方には、共通点がありました。エラーを読んで原因を探す手順を、自分の言葉でまとめてください。

!!! question "`B01-DB-004-Q2`"

    チームで開発しているとき、「`main`に直接コミットせず、ブランチを作ってPRを出す」ルールにするのはなぜでしょうか。レビューと自動チェックという言葉を使って説明してください。

!!! question "`B01-DB-004-Q3`"

    ネットショップで、ブラウザに商品一覧が表示されるまでの流れを説明してください。「フロントエンド」「API」「JSON」「データベース」「SQL」を使ってください。

!!! question "`B01-DB-004-Q4`"

    WEB-003のAPIサーバーは、果物の一覧をPythonのリスト`ITEMS`に持っていました。これをデータベースに保存するように変えると、どんなよいことがあるでしょうか。

!!! question "`B01-DB-004-Q5`"

    「テストが合格した」「レビューで指摘がなかった」「`WHERE`を付けた」。どれも安全のための工夫ですが、それでも問題が起きることはあります。第2部で学んだことの中から、問題を防ぐ・小さくする仕組みを3つ挙げて、それぞれが何を防ぐのか説明してください。

## 第2部をつなげよう：集計APIを作ろう　`B01-DB-004-H1`

第2部で学んだ「プログラム・データベース・Web API」を1本につなげます。データベースを`JOIN`と`GROUP BY`で集計し、結果をJSONで返すAPIを作ります。多くのWebサービスの裏側は、この形でできています。

`exercises/beginner/db/004/starter/stats_api.py`の`____`を書き換えます。

- TODO 1：カテゴリごとの売上（値段×個数の合計）を、大きい順に取り出すSQL
- TODO 2：1人の客の名前と、注文の合計金額を取り出すSQL
- TODO 3：その客がいなければ404を返す

`GROUP BY`は「同じ値の行をまとめる」、`SUM`は「まとめた行の合計」です。

```bash
cd ~/ultimate-it-hands-on
source .venv/bin/activate
python exercises/beginner/db/data/setup.py
python exercises/beginner/db/004/check.py
python exercises/beginner/db/004/starter/stats_api.py
```

別のターミナルから、APIを呼びます。

```bash
curl http://127.0.0.1:8010/stats/category
curl http://127.0.0.1:8010/stats/customer/1
curl -i http://127.0.0.1:8010/stats/customer/99
```

```text
[{"category": "果物", "sales": 2050}, {"category": "飲み物", "sales": 440}]
{"name": "山田", "total": 650}
HTTP/1.0 404 Not Found
…
{"error": "その客はいません"}
```

終わったら、1つ目のターミナルで`Ctrl+C`を押して止めます。

**確認：** `check.py`で3/3になり、`curl`で3つの結果が返れば成功です。

## Claudeと答え合わせしよう

```text
B01-DB-004-Q3
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - 第2部は「作る」。第3部では、作ったものを動かし、届ける仕組みを学ぶ
    - 分からなかった問題は、該当する章に戻って読み直そう
