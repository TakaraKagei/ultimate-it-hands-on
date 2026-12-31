---
id: B01-PROG-006
title: テストと開発の流れ
level: 初級
area: プログラミング・CS
required: true
time_min: 50
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
  pytest: "9.2"
sources:
  - title: "pytest documentation：Get Started"
    url: "https://docs.pytest.org/en/stable/getting-started.html"
---

# テストと開発の流れ

## このページでできるようになること

- テストが何のためにあるか説明できる
- pytestでテストを書いて実行できる
- 境目の値を確かめる大切さを説明できる
- ソフトウェア開発の大まかな流れを説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `04-prog/06-test/grade.py` | 自分で作る（`B01-PROG-006-H1`） |
| `04-prog/06-test/test_grade.py` | 自分で作る（`B01-PROG-006-H1`） |

## まずイメージをつかもう

ここまでの演習で使ってきた`check.py`は、「プログラムが正しく動くか」を自動で確かめるプログラムでした。このように、プログラムを確かめるためのプログラムを**テスト**と呼びます。

テストがあれば、プログラムを直したあとでも、ボタン1つで「前に動いていたところが壊れていないか」を確かめられます。

```mermaid
flowchart LR
  R["要件<br>何を作るか決める"] --> D["設計<br>どう作るか考える"]
  D --> I["実装<br>コードを書く"]
  I --> T["テスト<br>正しく動くか確かめる"]
  T --> L["リリース<br>使ってもらう"]
  L -- "改善の要望" --> R
  T -- "不具合" --> I
```

## 仕組みを知ろう

### テストの書き方（pytest）

**pytest**は、Pythonでよく使われるテストの道具です。

```python
def test_add():
    assert add(2, 3) == 5
```

- 関数名を`test_`で始めると、pytestがテストとして見つけて実行する
- `assert 条件`は「この条件が正しいはず」と確かめる文。正しくなければテストが失敗する
- 関数名は、半角の英字・数字・`_`で付けるのがふつうです（`test_boundaries`など）。日本語の名前も動きますが、ほかの人やツールが扱いにくくなるので使いません

```python title="一般形"
assert 条件   # 条件が正しくなければ、AssertionError になる
```

`assert`は、対話モードでも試せます。条件が正しければ何も起きず、正しくなければ`AssertionError`というエラーになります。pytestは、このエラーが起きたテストを「失敗」と数えます。

```pycon
>>> assert 2 + 3 == 5
>>> assert 2 + 3 == 6
Traceback (most recent call last):
  ...
AssertionError
```

「エラーが起きること」を確かめたいときは、`with pytest.raises(エラーの名前):`を使います。字下げした中でそのエラーが起きれば合格、起きなければ失敗です。

```python
def test_negative_price():
    with pytest.raises(ValueError):
        price_with_tax(-100)
```

このように、関数などの小さな部品を1つずつ確かめるテストを**単体テスト**（ユニットテスト）と呼びます。部品を組み合わせた全体を確かめるテストもあります（中級）。

### 境目を確かめる

不具合は、境目でよく起きます。「80点以上はA」なら、80点と79点を確かめます。`>=`を`>`と書き間違えても、95点のテストだけでは見つけられないからです。

`grade`の境目を数の線に並べると、確かめるべき点数が見えてきます。

```mermaid
flowchart TD
  X1["-1<br>エラー"] --- D["0〜59<br>D"] --- C["60〜69<br>C"] --- B["70〜79<br>B"] --- A["80〜100<br>A"] --- X2["101<br>エラー"]
```

### デバッグ

テストが失敗したら、原因を探して直します。この作業を**デバッグ**と呼びます。エラーメッセージを読む、`print`で途中の値を表示する、などの方法があります。

### 開発の流れ

実際の開発では、上の図のように「要件 → 設計 → 実装 → テスト → リリース」の流れを、何度もくり返して改善していきます。チームで開発するときは、次の章で学ぶGitを使って変更を管理します。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>テスト（Test） | プログラムが正しく動くかを確かめること・そのプログラム |
| <span class="term-star">★</span>単体テスト（Unit test） | 関数などの小さな部品を1つずつ確かめるテスト |
| <span class="term-star">★</span>デバッグ（Debug） | 不具合の原因を探して直すこと |
| <span class="term-star">★</span>要件 | 作るものに求められること |
| ☆assert | 「この条件が正しいはず」と確かめる命令 |
| ☆リリース（Release） | 作ったものを公開して使ってもらうこと |

## コードを読もう

```python
# 04-prog/06-test/grade.py
def grade(score):
    if score < 0 or score > 100:
        raise ValueError("点数は0〜100にしてください")
    if score >= 80:
        return "A"
    if score >= 70:
        return "B"
    if score >= 60:
        return "C"
    return "D"
```

`or`は「どちらかが正しければ」という意味です。

!!! question "読んで説明しよう　`B01-PROG-006-Q1`"

    - `grade(80)`、`grade(79)`、`grade(101)`は、それぞれどうなりますか。
    - この関数をテストするなら、どんな点数を確かめるべきでしょうか。理由も合わせて、5つ以上挙げてください。

## 動かしてみよう

**作るファイル**（作業フォルダ`1-workspace`の中）：

- `04-prog/06-test/grade.py`
- `04-prog/06-test/test_grade.py`

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 04-prog/06-test
touch 04-prog/06-test/grade.py 04-prog/06-test/test_grade.py
```

VS Codeのエクスプローラーで作ったファイルを開き、2つのファイルに、次のコードを自分で打ち込みます。`grade.py`は「コードを読もう」と同じで、テストされる側の関数です。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="04-prog/06-test/grade.py"
# 点数から評価を返す関数（このファイルは変更しないこと）


def grade(score):
    """0〜100 の点数を受け取り、評価（A/B/C/D）を返す。

    80以上: A、70以上: B、60以上: C、それ以外: D
    0〜100 以外の点数は ValueError を起こす。
    """
    if score < 0 or score > 100:
        raise ValueError("点数は0〜100にしてください")
    if score >= 80:
        return "A"
    if score >= 70:
        return "B"
    if score >= 60:
        return "C"
    return "D"
```

```python title="04-prog/06-test/test_grade.py"
# grade 関数のテストを書こう
# 実行：python -m pytest 04-prog/06-test/test_grade.py

import pytest

from grade import grade


def test_A():
    assert grade(95) == "A"


# TODO 1: 境目の点数（80, 79, 70, 60, 59）で、正しい評価が返るか確かめるテストを書こう
# ヒント：関数名は test_ で始める
def test_boundaries():
    ...


# TODO 2: 0〜100 以外（例：-1 や 101）で ValueError が起きることを確かめるテストを書こう
# ヒント：上の「仕組みを知ろう」の pytest.raises の形
def test_out_of_range():
    ...
```

`test_grade.py`の`...`はまだ書かずに、このままpytestで実行してみます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python -m pytest 04-prog/06-test/test_grade.py
```

**確認：** 骨組みのままなのに、3つとも合格と表示されます。

```text
04-prog/06-test/test_grade.py ...                                        [100%]

============================== 3 passed in 0.01s ===============================
```

## 自分で書いてみよう　`B01-PROG-006-H1`

中身が`...`だけのテストは、何も確かめていないので、合格になってしまいます。「テストが合格した」だけでは安心できないのです。`test_grade.py`の`...`の部分を書いて、テストを完成させます。`grade.py`は変更しません。

- TODO 1：境目の点数（80, 79, 70, 60, 59）を確かめる
- TODO 2：0〜100以外で`ValueError`が起きることを確かめる

書けたら、まずpytestで実行します。

```bash
python -m pytest 04-prog/06-test/test_grade.py
```

**確認：** `3 passed`と表示されれば、テストが書けています。

## 結果を確認しよう

最後に、`check.py`で「あなたのテストが、不具合をちゃんと見つけられるか」を確かめます。`check.py`は、わざと間違えた`grade`を用意して、あなたのテストが失敗する（＝不具合を見つける）かを調べます。

```mermaid
flowchart LR
  T["あなたの<br>test_grade.py"] --> G1["正しい grade"]
  T --> G2["わざと間違えた grade<br>例：＞＝ を ＞ にした"]
  G1 --> R1["合格するはず ✅"]
  G2 --> R2["失敗するはず<br>＝不具合を見つけた ✅"]
```

```bash
python check.py B01-PROG-006-H1
```

```text
✅ 1 正しいgradeでテストが合格する
✅ 2 境目の間違いを見つけられる
✅ 3 もう1つの境目の間違いを見つけられる
✅ 4 範囲チェックの間違いを見つけられる

合格：4/4。Claudeと答え合わせをしてみよう。
```

!!! question "考えてみよう　`B01-PROG-006-Q2`"

    「テストがすべて合格した」ことは、「プログラムに不具合がない」ことを意味するでしょうか。この演習の`check.py`の仕組みをヒントに考えてください。

## Claudeと答え合わせしよう

```text
B01-PROG-006-Q2
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - テストは、プログラムが正しく動くかを自動で確かめるプログラム
    - 不具合は境目で起きやすい。境目の値を必ず確かめる
    - テストが合格しても、テストしていないところの不具合は見つからない

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `no tests ran` | 関数名が`test_`で始まっているか |
| `ModuleNotFoundError: No module named 'grade'` | 作業フォルダ（`1-workspace`）で、上のコマンドのとおりに実行したか |

!!! next "次のレベル"

    中級では、テストを自動で実行するCI（10章でも少し学びます）や、テストしやすい設計を学びます。
