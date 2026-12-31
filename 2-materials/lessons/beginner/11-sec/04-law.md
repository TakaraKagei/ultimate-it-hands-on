---
id: B01-SEC-004
title: ITと法律・ルール
level: 初級
area: セキュリティ
required: true
time_min: 60
cost: 無料
env: [ブラウザ]
checked: 2026-12-21
sources:
  - title: "文化庁：著作権制度の概要"
    url: "https://www.bunka.go.jp/seisaku/chosakuken/seidokaisetsu/"
  - title: "文化庁：AIと著作権"
    url: "https://www.bunka.go.jp/seisaku/chosakuken/aiandcopyright.html"
  - title: "個人情報保護委員会：個人情報保護法等"
    url: "https://www.ppc.go.jp/personalinfo/"
  - title: "警察庁：不正アクセス対策"
    url: "https://www.npa.go.jp/bureau/cyber/countermeasures/unauthorized-access.html"
  - title: "Choose a License：Licenses"
    url: "https://choosealicense.com/licenses/"
  - title: "Creative Commons：CC BY 4.0"
    url: "https://creativecommons.org/licenses/by/4.0/deed.ja"
---

# ITと法律・ルール

!!! info "このページについて"

    このページは、ITを学ぶうえで知っておきたい法律やルールの入口です。法律の解説ではありません。実際に判断が必要なときは、公式の資料を確かめ、必要に応じて専門家に相談してください（2026年12月時点の情報です）。

## このページでできるようになること

- 著作権とOSSライセンスの基本を説明できる
- 代表的なOSSライセンスの違いを比べられる
- 個人情報を扱うときの注意点を説明できる
- AIの生成物を使うときの注意点を説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `11-sec/04-law/licenses.py` | 自分で作る（`B01-SEC-004-H2`） |

## まずイメージをつかもう

GitHubには、誰でも見られるコードがたくさんあります。でも、「見られる」ことと「自由に使ってよい」ことは別です。使ってよいかどうかは、**ライセンス**（使ってよい条件）で決まります。

```mermaid
flowchart LR
  C["他の人のコード・文章・画像"] --> L{"ライセンスは？"}
  L -- "あり" --> R["条件を読んで、守って使う"]
  L -- "なし" --> N["原則、勝手に使えない<br>（著作権がある）"]
```

## 仕組みを知ろう

### 著作権

文章・画像・音楽・プログラムなどを作った人には、**著作権**があります。日本の著作権法では、作った時点で自動的に発生し、登録は必要ありません。他人の作品を、許可なくコピーして公開したり配ったりすると、著作権の侵害になることがあります。

### OSSライセンス

OSS（オープンソースソフトウェア）は、ライセンスで「この条件を守れば、使ったり、変えたり、配ったりしてよい」と決めています。

| ライセンス | 主な条件 | 特徴 |
|---|---|---|
| MIT | 著作権の表示とライセンスの文章を残す | 条件がとても少なく、使いやすい |
| Apache License 2.0 | MITに近い条件＋変更したことの明示など | 特許についての取り決めがある |
| GPL 3.0 | 改変したものを配るときは、ソースコードを同じGPLで公開する | 「自由に使える状態」を受け継がせる（コピーレフト） |
| CC BY 4.0 | 作った人の名前などを表示する（クレジット） | 主に文章・画像向け |

この教材は、コードがMIT、文章や図がCC BY 4.0です（リポジトリの`LICENSE`と`LICENSE-CONTENT`）。

### 個人情報

**個人情報**は、生きている個人について、その人が誰か分かる情報です（名前、顔写真、名前と組み合わせた住所や生年月日など）。日本では「個人情報の保護に関する法律」で、集める目的をはっきりさせること、目的の外で使わないこと、安全に管理することなどが決められています。

開発では、次のことに気をつけます。

- テストのデータに、本物の個人情報を使わない（`山田`のような架空のデータを使う）
- 個人情報をGitHubやAIのチャットに貼らない
- 必要のない個人情報は、集めない・持たない

### 不正アクセス

他人のIDとパスワードを無断で使ってログインすることや、システムの弱点を突いて勝手に入り込むことは、不正アクセス禁止法で禁止されています。「試しただけ」「何も壊していない」でも、罰せられることがあります。

### AIの生成物

AIが作った文章・画像・コードを使うときは、次のことに気をつけます。

- 既存の作品にそっくりなものは、著作権の侵害になることがある（文化庁の資料で考え方が示されています）
- 秘密情報や個人情報を、AIに入力しない（会社や学校のルールに従う）
- 生成されたコードが正しいか、安全か、ほかのコードのライセンスに触れていないか、自分で確かめる

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>ライセンス（OSS） | ソフトウェアなどを使ってよい条件 |
| <span class="term-star">★</span>個人情報 | 生きている個人について、その人が誰か分かる情報 |
| ☆著作権 | 作品を作った人が持つ、使い方を決める権利 |

!!! question "考えてみよう　`B01-SEC-004-Q1`"

    次の場合、それぞれ何に気をつけるべきでしょうか。

    1. GitHubで見つけた便利な関数（MITライセンス）を、自分のアプリにコピーして使いたい
    2. ライセンスが書かれていないリポジトリのコードを、自分のアプリに使いたい
    3. GPL 3.0のライブラリを改変して、自分のアプリに組み込み、配りたい

## やってみよう　`B01-SEC-004-H1`

1. この教材の`LICENSE`と`LICENSE-CONTENT`を開いて、最初の数行を読む。
2. 自分のよく使うOSS（たとえば、この教材で使っているPythonやpytest）のライセンスを調べる。GitHubのリポジトリのページの右側にある「License」の表示や、`LICENSE`ファイルで確かめられる。

**確認：** この教材のコードと文章のライセンスの違いと、調べたOSSのライセンス名を、この章のノート（`progress/note_11.md`）に書けたら成功です。

!!! question "考えてみよう　`B01-SEC-004-Q2`"

    この教材の文章（CC BY 4.0）の一部を使って、学校の発表資料を作りたいとします。何をすれば、ライセンスを守って使えるでしょうか。

## 使っているOSSのライセンスを一覧にしよう　`B01-SEC-004-H2`

`pip`で入れたパッケージには、名前・バージョン・ライセンスなどの情報（**メタデータ**）が付いています。この教材で使っているパッケージのライセンスを、プログラムで一覧にします。会社では、製品に含まれるOSSのライセンスを、このように一覧にして確かめます。

新しいパッケージは`License-Expression`という項目に、古いパッケージは`Classifier`という項目に、ライセンスを書いています。

作るプログラムは、次の流れでライセンスを調べます。

```mermaid
flowchart TD
  R["requirements.txt<br>pytest==9.2.0 …"] -->|"read_requirements"| N["パッケージ名のリスト<br>pytest, zensical, …"]
  N -->|"license_of(名前)"| M{"License-Expression<br>がある？"}
  M -->|"はい"| A["その値<br>例：MIT"]
  M -->|"いいえ"| C{"Classifier に<br>License :: がある？"}
  C -->|"はい"| D["最後の :: の後ろ<br>例：MIT License"]
  C -->|"いいえ"| X["License の項目<br>それもなければ 不明"]
```

### 設計で使う書き方を小さく試そう

**これから何をするか：** このあと`licenses.py`に、使っているパッケージのライセンスを一覧にするプログラムを書きます。

- `read_requirements(path)`：`requirements.txt`から、パッケージの名前のリストを作る（`pytest==9.2.0`から`pytest`だけを取り出す）
- `license_of(name)`：インストールしたパッケージの情報（メタデータ）を読んで、ライセンスの名前を返す。分からなければ`"不明"`

`read_requirements`は、ファイルを1行ずつ読む書き方（02章04）と`split`で書けます。新しいのは、`license_of`で使う、パッケージのメタデータを読む書き方です。対話モードで試しておきます。

| 順 | 試すこと | 設計のどこで使うか |
|---|---|---|
| 1 | パッケージのメタデータを読む | `license_of`で、`License-Expression`や`Classifier`を取り出す |
| 2 | ` :: `で分けた最後を取り出す | `license_of`で、`License :: OSI Approved :: MIT License`から`MIT License`を取り出す |
| 3 | 見出しの幅をそろえる | 最後の部分で、見出しの行とデータの行の幅をそろえて表示する |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

#### 1. パッケージのメタデータを読む

**目的：** インストールしたパッケージには、名前・バージョン・ライセンスなどの情報（メタデータ）が付いています。`license_of`は、まず新しい書き方の`License-Expression`を見て、なければ`Classifier`の中から`License`で始まるものを探します。その読み方を、教材の環境に入っている`pyyaml`で試します。

```python title="一般形"
import importlib.metadata
importlib.metadata.version(パッケージ名)    # バージョン
メタ = importlib.metadata.metadata(パッケージ名)   # メタデータ
メタ.get(項目名)                            # 1つの値（なければ None）
メタ.get_all(項目名)                        # 同じ項目が何行もあるものを、リストで（なければ None）
```

```pycon
>>> import importlib.metadata
>>> importlib.metadata.version("pyyaml")
'6.0.5'
>>> meta = importlib.metadata.metadata("pyyaml")
>>> meta.get("License-Expression") is None
True
>>> meta.get("Name")
'PyYAML'
>>> [c for c in meta.get_all("Classifier") if c.startswith("License")]
['License :: OSI Approved :: MIT License']
```

| 行 | すること |
|---|---|
| `importlib.metadata.version("pyyaml")` | `pyyaml`のバージョンを調べる |
| `meta = importlib.metadata.metadata("pyyaml")` | `pyyaml`のメタデータを読む |
| `meta.get("License-Expression") is None` | `pyyaml`は古い書き方のパッケージなので、`License-Expression`がない（`None`） |
| `meta.get("Name")` | 1つの値を取り出す例。パッケージの正式な名前 |
| `[c for c in meta.get_all("Classifier") if c.startswith("License")]` | `Classifier`（何行もある）を全部取り出し、`License`で始まるものだけを集める。ここにライセンスが書いてある |

#### 2. ` :: `で分けた最後を取り出す

**目的：** `Classifier`の`License :: OSI Approved :: MIT License`のうち、ライセンスの名前は最後の`MIT License`の部分です。`license_of`は、` :: `で分けたリストの最後を返します。

```python title="一般形"
リスト[-1]   # 最後の要素（-1 は後ろから1つ目）
```

```pycon
>>> "License :: OSI Approved :: MIT License".split(" :: ")
['License', 'OSI Approved', 'MIT License']
>>> "License :: OSI Approved :: MIT License".split(" :: ")[-1]
'MIT License'
```

#### 3. 見出しの幅をそろえる

**目的：** 最後の部分では、`パッケージ`・`ライセンス`の見出しの行と、データの行を、同じ幅でそろえて表示します。05章02で試した`:<幅`は、変数だけでなく、`{}`の中に書いた文字列にも使えます。

```pycon
>>> print(f"{'パッケージ':<14}ライセンス")
パッケージ         ライセンス
>>> print(f"{'pyyaml':<14}MIT License")
pyyaml        MIT License
```

f文字列の`{}`の中に、`'パッケージ'`のように文字列をそのまま書けます。外側が`"`なので、中は`'`で囲みます。

試し終わったら、`exit()`で対話モードを終わります。

### 書いてみよう

**作るファイル：** `11-sec/04-law/licenses.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 11-sec/04-law
touch 11-sec/04-law/licenses.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:11-sec/04-law/licenses.py -->
**`11-sec/04-law/licenses.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="11-sec/04-law/licenses.py（ファイル全体の形）"
"""仮想環境に入っているパッケージの、ライセンスの一覧を作るプログラム。"""
import importlib.metadata
from pathlib import Path


def license_of(name):
    """パッケージのライセンス名を返す。分からなければ "不明"。"""
    ...  # 自分で書く


def read_requirements(path):
    """requirements.txt から、パッケージ名のリストを返す（# の行と空の行は飛ばす）。"""
    ...  # 自分で書く


if __name__ == "__main__":
    print(f"{'パッケージ':<14}{'バージョン':<12}ライセンス")
    for name in read_requirements("../requirements.txt"):
        print(f"{name:<14}{importlib.metadata.version(name):<12}{license_of(name)}")
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""仮想環境に入っているパッケージの、ライセンスの一覧を作るプログラム。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `license_of(name)` | パッケージのライセンス名を返す。分からなければ `"不明"`。 |
    | `read_requirements(path)` | `requirements.txt` から、パッケージ名のリストを返す（# の行と空の行は飛ばす）。 |

4. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `license_of`：`meta = importlib.metadata.metadata(name)` で、パッケージの情報を読む。`meta.get("License-Expression")` があればそれを返す
- `license_of`：なければ、`meta.get_all("Classifier")` の1つずつを見る。`Classifier`が1行もないと`None`が返るので、そのときは空のリスト`[]`にしてから`for`で回す。`"License ::"` で始まるもの（例：`License :: OSI Approved :: MIT License`）があれば、いちばん最後の「 :: 」の後ろ（例：`MIT License`）を返す
- `license_of`：どちらもなければ、`meta.get("License")` を返す。それもなければ `"不明"`
- `read_requirements`：`"pytest==9.2.0"` から `"pytest"` だけを取り出して `names` に足す（`"=="` で分ける）
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-SEC-004-H2
python 11-sec/04-law/licenses.py
```

```text
パッケージ         バージョン       ライセンス
zensical      0.1.7       MIT
pytest        9.2.0       MIT
pyyaml        6.0.5       MIT License
```

**確認：** `check.py`で2/2になり、3つのパッケージのライセンスが表示されれば成功です。`../requirements-ml.txt`に変えて、機械学習のパッケージも調べてみましょう（14章で入れた場合）。

## Claudeと答え合わせしよう

```text
B01-SEC-004-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - 見られることと、自由に使ってよいことは別。ライセンスを確かめる
    - 個人情報は集めすぎない・貼らない・テストに使わない
    - 他人のシステムに、許可なくログインしたり試したりしない

!!! next "次のレベル"

    中級では、サービスを作るときの利用規約やプライバシーポリシー、ライセンスの組み合わせの注意点を学びます。
