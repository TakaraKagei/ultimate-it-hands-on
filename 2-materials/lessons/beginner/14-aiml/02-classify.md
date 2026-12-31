---
id: B01-AIML-002
title: scikit-learnで分類しよう
level: 初級
area: AI・機械学習
required: true
time_min: 55
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
  scikit-learn: "1.10"
sources:
  - title: "scikit-learn：train_test_split"
    url: "https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html"
  - title: "UCI Machine Learning Repository：Iris"
    url: "https://archive.ics.uci.edu/dataset/53/iris"
---

# scikit-learnで分類しよう

## このページでできるようになること

- scikit-learnで、データを分け、学習させ、評価できる
- 条件を変えて実験し、学習用とテスト用の正解率の変化を読める
- 混同行列で、モデルがどこで間違えたかを調べられる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `14-aiml/02-classify/classify.py` | 自分で作る（`B01-AIML-002-H1`） |

!!! mydiagram "今回の構成図"

    14章の最初に描いた自分の構成図（`14-aiml/01-ml/architecture.drawio`）を開いて、横に置こう。

    - 今回作るのは、図の「正解付きのデータ → モデル」（学習）と、モデルが種類を当てるところ（予測）です
    - 図の学習の矢印に、学習用とテスト用にデータを分けることを書きこもう

## まずイメージをつかもう

アヤメという花には、見た目のよく似た3つの品種があります。花の4つの長さ（がく・花びらの長さと幅）を測ったデータ150件から、品種を見分けるモデルを作ります。機械学習の練習で、昔からよく使われるデータセットです。

AIML-001では、最近傍法を自分で書きました。実際の仕事では、**scikit-learn**のようなライブラリの部品を使います。部品の中身は、AIML-001で書いたものと同じ考え方です。

```mermaid
flowchart LR
  I["花の測定値<br>[5.0, 3.5, 1.4, 0.2]"] --> M["モデル<br>決定木"] --> O["品種<br>setosa"]
```

**決定木**は、「花びらの幅は0.75cm以下？→はい→setosa」のように、質問を重ねて答えを決めるモデルです（この演習で実際にできるモデルの、最初の質問です）。

## 準備：scikit-learnを入れる

機械学習のライブラリscikit-learnを、仮想環境に入れます（数百MBのダウンロードがあります）。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
pip install -r ../requirements-ml.txt
```

**確認：** `python -c "import sklearn; print(sklearn.__version__)"`で`1.10.0`と表示されれば成功です。

## 仕組みを知ろう

| 関数・メソッド | 意味 |
|---|---|
| `train_test_split(データ, 正解, test_size=0.3)` | データを学習用とテスト用に分ける（30%をテスト用に） |
| `model.fit(X_train, y_train)` | 学習する |
| `model.predict(X)` | 推論する |
| `accuracy_score(正解, 予測)` | 正解率を計算する |

`X`は特徴量（入力）、`y`は正解（ラベル）を表す名前として、よく使われます。`random_state=0`は、ランダムな分け方を毎回同じにするための指定です（結果を再現できるように）。

### 小さく試そう

scikit-learnの部品は、`from sklearn.○○ import 名前`の形で読み込みます。この章で使うのは、次の部品です。

| 読み込む行 | 部品 | すること |
|---|---|---|
| `from sklearn.datasets import load_iris` | `load_iris()` | 練習用のアヤメのデータを読み込む |
| `from sklearn.model_selection import train_test_split` | `train_test_split` | データを学習用とテスト用に分ける |
| `from sklearn.tree import DecisionTreeClassifier` | `DecisionTreeClassifier` | 決定木のモデル（クラス） |
| `from sklearn.metrics import accuracy_score, confusion_matrix` | `accuracy_score`・`confusion_matrix` | 正解率と、混同行列（どれをどれと間違えたかの表）を計算する |

対話モードで、データを読み込んで、分けて、学習して、推論するところまでを試します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

```pycon
>>> from sklearn.datasets import load_iris
>>> iris = load_iris()
>>> len(iris.data)
150
>>> iris.data[0]
array([5.1, 3.5, 1.4, 0.2])
>>> iris.target[0]
np.int64(0)
>>> iris.target_names
array(['setosa', 'versicolor', 'virginica'], dtype='<U10')
```

`iris.data`は特徴量（1件が4つの数）、`iris.target`は正解の品種の番号（0・1・2）、`iris.target_names`は番号に対応する品種の名前です。`np.int64(0)`は、numpyというライブラリの整数で、ふつうの`0`と同じように使えます。

次は、データを分けて、学習と推論をします。scikit-learnのモデルは、どれも同じ形で使います。

```python title="一般形"
訓練の特徴量, テストの特徴量, 訓練の正解, テストの正解 = train_test_split(特徴量, 正解, test_size=テストの割合, random_state=数)
モデル = モデルのクラス名(設定)   # 例：DecisionTreeClassifier(random_state=0)
モデル.fit(訓練の特徴量, 訓練の正解)   # 学習する
モデル.predict(特徴量のリスト)         # 推論する（予測した正解のリストを返す）
```

```pycon
>>> from sklearn.model_selection import train_test_split
>>> X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.3, random_state=0)
>>> len(X_train), len(X_test)
(105, 45)
>>> from sklearn.tree import DecisionTreeClassifier
>>> model = DecisionTreeClassifier(random_state=0)
>>> model.fit(X_train, y_train)
DecisionTreeClassifier(random_state=0)
>>> model.predict([[5.0, 3.5, 1.4, 0.2]])
array([0])
```

`train_test_split`は、4つの値を返すので、4つの変数に分けて入れています。`DecisionTreeClassifier(...)`でモデルのインスタンスを作り、`fit`で学習させ、`predict`で推論します（`fit`の戻り値の表示は、気にしなくてかまいません）。`array([...])`は、numpyの「配列」で、リストのように`[0]`で取り出せます。

試し終わったら、`exit()`で対話モードを終わります。

## コードを読もう

`14-aiml/02-classify/classify.py`の最後の部分です。

```python
iris = load_iris()
X_train, X_test, y_train, y_test = split(iris.data, iris.target)
model = train(X_train, y_train)
print(f"テスト用データでの正解率: {evaluate(model, X_test, y_test):.3f}")

new_flowers = [[5.0, 3.5, 1.4, 0.2], [6.5, 3.0, 5.5, 2.0]]
for flower, label in zip(new_flowers, model.predict(new_flowers)):
    print(flower, "→", iris.target_names[label])
```

!!! question "読んで説明しよう　`B01-AIML-002-Q1`"

    - この部分の中で、「学習」「評価」「推論」にあたる行はどれでしょうか。
    - `evaluate`に`X_test`ではなく`X_train`を渡したら、正解率はどうなると思いますか。

## 自分で書いてみよう　`B01-AIML-002-H1`

作る4つの関数は、次の順番でつながります。

```mermaid
flowchart TD
  D["花のデータ"] -->|"split"| TR["学習用 70%"]
  D -->|"split"| TE["テスト用 30%"]
  TR -->|"train"| M["決定木のモデル"]
  M -->|"evaluate"| S["正解率"]
  TE --> S
  TR -.->|"compare_depths<br>深さ 1〜4 でくり返す"| M
```

**作るファイル：** `14-aiml/02-classify/classify.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 14-aiml/02-classify
touch 14-aiml/02-classify/classify.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:14-aiml/02-classify/classify.py -->
**`14-aiml/02-classify/classify.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="14-aiml/02-classify/classify.py（ファイル全体の形）"
"""アヤメ（花）の測定値から、品種を分類するモデルを作るプログラム。"""

from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


def split(data, target):
    """データを、学習用70%・テスト用30%に分けて"""
    ...  # 自分で書く


def train(X_train, y_train):
    """決定木のモデルを作り、学習させて返す。"""
    ...  # 自分で書く


def evaluate(model, X_test, y_test):
    """テスト用のデータで推論し、正解率（0〜1）を返す。"""
    ...  # 自分で書く


def compare_depths(X_train, X_test, y_train, y_test, depths):
    """木の深さ（max_depth）を変えて学習し、(深さ, 学習用の正解率, テスト用の正解率) のリストを返す。"""
    ...  # 自分で書く


if __name__ == "__main__":
    iris = load_iris()
    X_train, X_test, y_train, y_test = split(iris.data, iris.target)
    print(f"学習用: {len(X_train)} 件、テスト用: {len(X_test)} 件")

    model = train(X_train, y_train)
    print(f"テスト用データでの正解率: {evaluate(model, X_test, y_test):.3f}")

    # どの品種を、どの品種と間違えたか（行：正解、列：モデルの答え）
    print("混同行列:")
    print(confusion_matrix(y_test, model.predict(X_test)))

    # 木の深さを変えて比べる
    print("深さ  学習用  テスト用")
    for depth, train_score, test_score in compare_depths(X_train, X_test, y_train, y_test, [1, 2, 3, 4]):
        print(f"{depth:>4}  {train_score:.3f}   {test_score:.3f}")

    # 新しい花を分類してみる（推論）
    new_flowers = [[5.0, 3.5, 1.4, 0.2], [6.5, 3.0, 5.5, 2.0]]
    for flower, label in zip(new_flowers, model.predict(new_flowers)):
        print(flower, "→", iris.target_names[label])
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""アヤメ（花）の測定値から、品種を分類するモデルを作るプログラム。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `split(data, target)` | データを、学習用70%・テスト用30%に分けて `(X_train, X_test, y_train, y_test)` を返す。 |
    | `train(X_train, y_train)` | 決定木のモデルを作り、学習させて返す。 |
    | `evaluate(model, X_test, y_test)` | テスト用のデータで推論し、正解率（0〜1）を返す。 |
    | `compare_depths(X_train, X_test, y_train, y_test, depths)` | 木の深さ（`max_depth`）を変えて学習し、(深さ, 学習用の正解率, テスト用の正解率) のリストを返す。 |

4. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `split`：`train_test_split` で分ける（`test_size=0.3`、`random_state=0`）
- `train`：`model = DecisionTreeClassifier(random_state=0)` でモデルを作る。`model.fit(X_train, y_train)` で学習させて、`model` を返す
- `evaluate`：`model.predict` で推論し、`accuracy_score(正解, 予測)` で正解率を返す
- `compare_depths`：`depths` の1つずつについて、`DecisionTreeClassifier(max_depth=深さ, random_state=0)` を作って学習させる。`evaluate` で学習用とテスト用の正解率を測り、`results` に追加する
<!-- /design -->

```bash
python check.py B01-AIML-002-H1
```

## 結果を確認しよう

```text
✅ 1 学習用とテスト用に分ける
✅ 2 学習する
✅ 3 テスト用データで評価する
✅ 4 木の深さを変えて比べる

合格：4/4。Claudeと答え合わせをしてみよう。
```

合格したら、実行してみます。

```bash
python 14-aiml/02-classify/classify.py
```

```text
学習用: 105 件、テスト用: 45 件
テスト用データでの正解率: 0.978
混同行列:
[[16  0  0]
 [ 0 17  1]
 [ 0  0 11]]
深さ  学習用  テスト用
   1  0.695   0.600
   2  0.962   0.911
   3  0.981   0.978
   4  1.000   0.978
[5.0, 3.5, 1.4, 0.2] → setosa
[6.5, 3.0, 5.5, 2.0] → virginica
```

### 混同行列を読む

**混同行列**は、「どの品種を、どの品種と答えたか」を数えた表です。行が正解、列がモデルの答えで、順番はsetosa・versicolor・virginicaです。ななめの線（左上から右下）が当たった数です。

!!! question "考えてみよう　`B01-AIML-002-Q2`"

    1. 混同行列から、モデルが間違えたのは何件で、どの品種をどの品種と答えたのか読み取ってください。
    2. このモデルを「病気かどうかを判定する」ような大事な場面で使うとしたら、正解率97.8%だけを見て使ってよいでしょうか。ほかに何を確かめるべきでしょうか。

!!! question "考えてみよう　`B01-AIML-002-Q3`"

    深さを変えた表を見てください。深さ1では、学習用もテスト用も正解率が低く、深さ4では学習用が1.000になりました。

    1. 深さ1の正解率が低いのはなぜでしょうか（ヒント：質問を1回しかできない決定木で、3つの品種を分けられる？）。
    2. 学習用が1.000でも、テスト用は0.978のままです。学習用の正解率だけを上げても意味がないのはなぜでしょうか。

## 実験しよう　`B01-AIML-002-H2`

`train`関数の`DecisionTreeClassifier(random_state=0)`を、AIML-001の最近傍法と同じ仕組みの部品に変えてみます。

```python
from sklearn.neighbors import KNeighborsClassifier   # ファイルの上のほうに追加

model = KNeighborsClassifier(n_neighbors=1)          # train 関数の中を書き換える
```

`sklearn.neighbors`の`KNeighborsClassifier`は、最近傍法（近いものの答えをまねる方法）のモデルです。`n_neighbors`は、近い順にいくつを見て多数決するかの数です。

実行して、テスト用の正解率を確かめます。続けて、`n_neighbors=5`（近い5つの多数決）でも試します。

**確認：** どちらもテスト用の正解率が0.978になることを確かめ、この章のノート（`progress/note_14.md`）に結果をメモします。終わったら、元の`DecisionTreeClassifier(random_state=0)`に戻します。

モデルの種類を変えても、`fit`・`predict`の使い方は同じです。これが、ライブラリを使う良さの1つです。

## Claudeと答え合わせしよう

```text
B01-AIML-002-Q2
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - `fit`で学習、`predict`で推論、`accuracy_score`で評価。モデルを変えても使い方は同じ
    - 条件を変えて実験し、学習用とテスト用の正解率を比べる
    - 正解率だけでなく、混同行列でどこを間違えたかを見る

!!! next "次のレベル"

    中級では、ほかのモデル（ロジスティック回帰など）との比べ方や、交差検証、ハイパーパラメータの調整を学びます。
