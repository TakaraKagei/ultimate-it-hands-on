---
lesson: B01-DEVOPS-002
checked: 2026-12-21
---

# B01-DEVOPS-002 模範解答・答え合わせ観点

## B01-DEVOPS-002-Q1

### 模範解答

手元でのテストは、実行し忘れることがあるし、人によって環境が違う。GitHub Actionsなら、PushやPRのたびに、同じ環境で、必ず自動でテストが実行される。結果がPRに表示されるので、レビューする人も「テストに合格している」ことを確かめてからマージできる。

### 必ず押さえる観点

- 実行し忘れを防ぐ（自動）
- 同じ環境で実行される
- 結果がチームに見える

### よくある誤解

- 「手元より速いから」 → 「手元のテストと比べて、何が『確実』になる？」と聞く

### 理解を深める追加質問

- テストに時間がかかるようになったら、どんな工夫ができる？

## B01-DEVOPS-002-H1

### 模範解答

`answers/beginner/devops/B01-DEVOPS-002/python-tests.yml`を参照。

```yaml
on:
  push:
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      ...
      - run: python -m pytest exercises/beginner/devops/002/app
```

### 確認ポイント

- `check.py`で4/4になった
- 自分のForkの「Actions」タブで、✅と❌の両方を確認した
- ❌のとき、失敗した手順の出力から、どのテストが失敗したか読めた
- `runs-on`を`steps`と同じ字下げに書けている

### よくある誤解

- `runs-on`を`steps`の中に書く → 「`runs-on`は手順の1つ？それともジョブ全体の設定？」と聞く

### 理解を深める追加質問

- テストが❌のPRは、マージできないようにする設定もある。どんなときに役立つ？

## B01-DEVOPS-002-R1

### 模範解答

1. `python-version: "3.14"`が、`with:`と同じ字下げになっているため。YAMLでは、`with:`の中身として扱われず、`with:`は空（`None`）になり、`python-version`は手順そのものの項目になってしまった
2. 正しいワークフローでは、手順2が`{'uses': 'actions/setup-python@v7', 'with': {'python-version': '3.14'}}`のように、`with`の中に`python-version`が入っている
3. `python-version: "3.14"`の行を、`with:`より2つ深く字下げする

### 必ず押さえる観点

- インデントで「何の中にあるか」が決まる
- YAMLとして読み込めても、意味が違うことがある

### よくある誤解

- 「YAMLとして読み込めたから正しい」 → 「`with`の中身は何になっている？それで、どのバージョンのPythonを使うと伝わる？」と聞く

### 理解を深める追加質問

- この間違いを、Pushする前に見つけるには、どんな方法がある？
