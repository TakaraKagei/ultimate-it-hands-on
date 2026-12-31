---
id: B01-CLOUD-002
title: クラウドの主なサービス
level: 初級
area: クラウド
required: true
time_min: 70
cost: 無料
env: [ブラウザ]
checked: 2026-12-21
sources:
  - title: "Amazon EC2"
    url: "https://aws.amazon.com/jp/ec2/"
  - title: "Google Cloud：Compute Engine"
    url: "https://cloud.google.com/compute?hl=ja"
  - title: "Microsoft Azure：Virtual Machines"
    url: "https://azure.microsoft.com/ja-jp/products/virtual-machines"
---

# クラウドの主なサービス

## このページでできるようになること

- クラウドのサービスを、コンピューティング・ストレージ・ネットワーク・データベースに分類できる
- マネージドサービスとサーバーレスの考え方を説明できる
- AWS・Google Cloud・Azureの代表的なサービスを、分類に対応付けられる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `09-cloud/02-services/services.py` | 自分で作る（`B01-CLOUD-002-H2`） |

!!! mydiagram "今回の構成図"

    09章の最初に描いた自分の構成図（`09-cloud/01-cloud/architecture.drawio`）を開いて、横に置こう。

    - 今回学ぶのは、図の部品（ロードバランサー・仮想サーバー・ストレージ・データベース）が、クラウドのどのサービスに当たるかです
    - 図の部品に、AWSとGoogle Cloudのサービスの名前を書きこもう

## まずイメージをつかもう

クラウドには何百ものサービスがありますが、多くは、これまでの章で学んだものをクラウドで借りられるようにしたものです。

| 分類 | 何をするか | これまでの章 |
|---|---|---|
| コンピューティング | プログラムを動かす | 01章 CPU・メモリ、08章 VM・コンテナ |
| ストレージ | ファイルを保存する | 01章 ストレージ |
| ネットワーク | 通信をつなぐ・守る | 03章 ネットワーク |
| データベース | データを整理して保存する | 07章 データベース |

```mermaid
flowchart LR
  U["利用者"] --> N["ネットワーク<br>（ロードバランサー等）"]
  N --> C["コンピューティング<br>仮想サーバー・コンテナ・サーバーレス"]
  C --> D[("マネージドDB")]
  C --> S[("オブジェクトストレージ<br>画像・ファイル")]
```

## 仕組みを知ろう

### 主なサービスの種類

| 種類 | 説明 |
|---|---|
| **仮想サーバー** | クラウドで借りる仮想マシン（IaaS） |
| **オブジェクトストレージ** | 画像・動画・バックアップなどのファイルを、ほぼ無制限に保存できる場所 |
| ブロックストレージ | 仮想サーバーにつなぐ、ディスクのようなストレージ |
| **マネージドサービス** | 更新やバックアップなどの面倒な管理を、事業者が代わりにやってくれるサービス |
| **サーバーレス** | サーバーを意識せず、プログラムを置くだけで、呼ばれたときだけ動くサービス |
| VPC | クラウドの中に作る、自分専用のネットワーク |

### 3社の代表的なサービス

| 分類 | AWS | Google Cloud | Microsoft Azure |
|---|---|---|---|
| 仮想サーバー | Amazon EC2 | Compute Engine | Azure Virtual Machines |
| オブジェクトストレージ | Amazon S3 | Cloud Storage | Azure Blob Storage |
| マネージドDB（RDB） | Amazon RDS | Cloud SQL | Azure SQL Database |
| サーバーレス（関数） | AWS Lambda | Cloud Run functions | Azure Functions |

!!! warning "同じ列のサービスは「同じもの」ではありません"

    この表は、役割が近いサービスを並べたものです。機能・料金・使い方は、それぞれ違います。サービス名や内容は変わることがあるので、使うときは公式サイトで確かめましょう（2026年12月時点）。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>仮想サーバー | クラウドで借りる仮想マシン |
| <span class="term-star">★</span>オブジェクトストレージ | ファイルを大量に保存できる、クラウドのストレージ |
| <span class="term-star">★</span>マネージドサービス | 管理の手間を事業者が引き受けるサービス |
| <span class="term-star">★</span>サーバーレス | サーバーを意識せず、呼ばれたときだけプログラムが動く仕組み |
| ☆ブロックストレージ | 仮想サーバーにつなぐディスクのようなストレージ |
| ☆VPC | クラウドの中の、自分専用のネットワーク |

!!! question "考えてみよう　`B01-CLOUD-002-Q1`"

    07章のデータベースを、仮想サーバーに自分でインストールして使う方法と、マネージドDBを使う方法があります。

    マネージドDBを使うと、どんな作業をしなくて済むでしょうか。逆に、できなくなることはありそうでしょうか。

## やってみよう　`B01-CLOUD-002-H1`

写真共有アプリの構成を、クラウドで考えます。次の4つの部品に、どの種類のサービスが合うかを選び、この章のノート（`progress/note_09.md`）に書きましょう。

| 部品 | 合うサービスの種類 | 理由 |
|---|---|---|
| 利用者がアップロードした写真を保存する | | |
| ユーザー名やコメントを保存する | | |
| 写真が届いたときだけ、縮小画像を作る | | |
| APIサーバーを動かす | | |

**確認：** 4つすべてに、上の表の「主なサービスの種類」から1つ選び、理由を書けたら成功です。さらに、AWS・Google Cloud・Azureのどれか1社のサービス名も書いてみましょう。

## サービスの仕組みをコードで作ろう　`B01-CLOUD-002-H2`

クラウドのサービスも、中身はプログラムです。代表的な2つを小さく作って、仕組みを確かめます。

- **オブジェクトストレージ**（AWSのS3など）：「キー（名前）」と「データ」の組を保存する倉庫です。`photos/2026/cat.jpg`のようなキーの`/`は、フォルダではなく、ただの文字です。`photos/`で始まるキーを一覧すると、フォルダのように見えます。
- **ロードバランサー**：届いたリクエストを、複数のサーバーへ順番に振り分けます（**ラウンドロビン**）。止まっているサーバーは飛ばします。サーバーが動いているかは、ロードバランサーが決まった間隔で確かめています。これを**ヘルスチェック**といいます（12章02でも出てきます）。

`ObjectStorage`は、キーの「/」をフォルダにせず、平らなファイル名にして保存します。

```mermaid
flowchart TD
  K["キー<br>photos/2026/cat.txt"] -->|"put"| F["bucket/photos__2026__cat.txt<br>（平らなファイル）"]
  F -->|"list(photos/)"| L["photos/ で始まるキーを<br>名前順に返す"]
```

`LoadBalancer`は、サーバーを順番に回して使います。止まっているサーバーは飛ばします。

```mermaid
flowchart LR
  R["Bが止まった後の<br>リクエスト"] --> LB["LoadBalancer<br>next_server"]
  LB -->|"1回目・3回目"| A["サーバーA"]
  LB -.->|"止まっている<br>ので飛ばす"| B["サーバーB"]
  LB -->|"2回目・4回目"| C["サーバーC"]
```

### 設計で使う書き方を小さく試そう

**これから何をするか：** このあと`services.py`に、クラウドの代表的なサービスを2つ、小さくまねて作ります。

- `ObjectStorage`（オブジェクトストレージをまねる）：手元のフォルダを「バケット」に見立てる。キー（`photos/2026/cat.txt`など）でデータを保存し（`put`）、取り出し（`get`）、一覧する（`list`）
- `LoadBalancer`（ロードバランサーをまねる）：リクエストを、サーバーA・B・Cへ順番に振り分ける（ラウンドロビン）。止まっているサーバーは飛ばす

そのために、`Path`でフォルダを作ってファイルを書いたり読んだりする書き方と、順番にくり返す番号の作り方を、対話モードで試しておきます。

| 順 | 試すこと | 設計のどこで使うか |
|---|---|---|
| 1 | フォルダを作り、ファイルを書く・読む・あるか調べる | `ObjectStorage`で、バケットのフォルダを作り（`__init__`）、データを保存し（`put`）、取り出す（`get`） |
| 2 | キーの`/`を、ファイル名に使える文字にする | `ObjectStorage`の`_path`で、キーをファイル名にする |
| 3 | 0、1、2、0、1、…とくり返す番号 | `LoadBalancer`の`next_server`で、次のサーバーの番号を進める |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

#### 1. フォルダを作り、ファイルを書く・読む・あるか調べる

**目的：** `ObjectStorage`は、作るときにバケットのフォルダを用意し、`put`でキーのファイルにデータを書き、`get`で読みます。`get`は、ないキーならエラーにするので、ファイルがあるかも調べます。そのための`Path`の書き方を試します。

```python title="一般形"
パス.mkdir(parents=True, exist_ok=True)   # フォルダを作る（途中もまとめて。もうあってもエラーにしない）
パス.write_text(文字列, encoding="utf-8")  # ファイルに文字列を書く（あれば上書き）
パス.read_text(encoding="utf-8")           # ファイルの中身を、文字列で読む
パス.exists()                              # そのファイルやフォルダがあれば True
```

```pycon
>>> from pathlib import Path
>>> folder = Path("try-bucket/a/b")
>>> folder.mkdir(parents=True, exist_ok=True)
>>> folder.mkdir(parents=True, exist_ok=True)
>>> (folder / "memo.txt").write_text("メモ", encoding="utf-8")
2
>>> (folder / "memo.txt").read_text(encoding="utf-8")
'メモ'
>>> (folder / "memo.txt").exists()
True
>>> (folder / "nothing.txt").exists()
False
```

| 行 | すること |
|---|---|
| `folder.mkdir(parents=True, exist_ok=True)` | `try-bucket/a/b`を、途中の`try-bucket`と`a`もまとめて作る（`mkdir -p`と同じ） |
| 2回目の`mkdir` | もうあるフォルダでも、`exist_ok=True`なのでエラーにならない。`ObjectStorage`を何回作っても大丈夫になる |
| `write_text("メモ", encoding="utf-8")` | ファイルに書く。返ってくる`2`は、書いた文字数 |
| `read_text(encoding="utf-8")` | 書いた中身を読む |
| `exists()` | 書いたファイルは`True`、書いていないファイルは`False`。`get`では、`False`なら`KeyError`を起こす |

#### 2. キーの`/`を、ファイル名に使える文字にする

**目的：** オブジェクトストレージのキー`photos/2026/cat.txt`の`/`は、フォルダの区切りではなく、ただの文字です。ファイル名に`/`は使えないので、完成済みの`_path`では、`/`を`__`に置きかえてファイル名にしています。`list`では、逆に`__`を`/`に戻してキーの形にします。

```pycon
>>> "photos/2026/cat.txt".replace("/", "__")
'photos__2026__cat.txt'
>>> "photos__2026__cat.txt".replace("__", "/")
'photos/2026/cat.txt'
```

`replace`は03章04で試しました。置きかえて、元に戻せることを確かめました。

#### 3. 0、1、2、0、1、…とくり返す番号

**目的：** ラウンドロビンでは、サーバーを「A、B、C、A、B、C、…」の順に使います。`next_server`は、次に使うサーバーの番号`position`を1つずつ進め、最後まで行ったら0に戻します。

```python title="一般形"
番号 = (番号 + 1) % 台数   # 1つ進める。最後まで行ったら 0 に戻る（% は割った余り）
for _ in range(回数):      # 回数だけくり返す（使わない変数には _ を付ける習慣がある）
    処理
```

```pycon
>>> position = 0
>>> for _ in range(5):
...     print(position)
...     position = (position + 1) % 3
...
0
1
2
0
1
```

| 行 | すること |
|---|---|
| `position = 0` | 最初は0番のサーバーから使う |
| `for _ in range(5):` | 5回くり返す。何回目かは使わないので、変数の名前は`_`にする |
| `position = (position + 1) % 3` | 1つ進める。2の次は`3 % 3`で0に戻る（3は、サーバーの台数） |

`next_server`では、止まっているサーバーを飛ばすので、このくり返しを、多くてもサーバーの台数の回数だけ行います。

試し終わったら、`exit()`で対話モードを終わります。試しに作った`try-bucket`フォルダは、`rm -r try-bucket`で消しておきます。

### 書いてみよう

**作るファイル：** `09-cloud/02-services/services.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 09-cloud/02-services
touch 09-cloud/02-services/services.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:09-cloud/02-services/services.py -->
**`09-cloud/02-services/services.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="09-cloud/02-services/services.py（ファイル全体の形）"
"""クラウドの代表的なサービスを、小さく作って仕組みを確かめるプログラム。"""
from pathlib import Path


class ObjectStorage:
    """フォルダを使って、オブジェクトストレージをまねる。キーの「/」は、ただの文字として扱う。"""

    def __init__(self, folder):
        ...  # 自分で書く

    def _path(self, key):
        return self.folder / key.replace("/", "__")     # キーをファイル名にする（「/」を置き換える）

    def put(self, key, data):
        """キーに、データ（文字列）を保存する。同じキーなら上書きする。"""
        ...  # 自分で書く

    def get(self, key):
        """キーのデータを返す。なければ KeyError を起こす。"""
        path = self._path(key)
        if not path.exists():
            raise KeyError(key)
        return path.read_text(encoding="utf-8")

    def list(self, prefix=""):
        """prefix で始まるキーを、名前順のリストで返す。"""
        ...  # 自分で書く


class LoadBalancer:
    """リクエストを、動いているサーバーへ順番に振り分ける（ラウンドロビン）。"""

    def __init__(self, servers):
        ...  # 自分で書く

    def mark_down(self, server):
        self.down.add(server)

    def next_server(self):
        """次に使うサーバーを返す。止まっているサーバーは飛ばす。すべて止まっていれば None。"""
        ...  # 自分で書く


if __name__ == "__main__":
    storage = ObjectStorage("09-cloud/02-services/bucket")
    storage.put("photos/2026/cat.txt", "ねこの写真（のつもり）")
    storage.put("photos/2026/dog.txt", "いぬの写真（のつもり）")
    storage.put("docs/memo.txt", "メモ")
    print("photos/ で始まるキー：", storage.list("photos/"))
    print("cat の中身：", storage.get("photos/2026/cat.txt"))

    lb = LoadBalancer(["サーバーA", "サーバーB", "サーバーC"])
    print("\n6回のリクエスト：", [lb.next_server() for _ in range(6)])
    lb.mark_down("サーバーB")
    print("Bが止まった後：", [lb.next_server() for _ in range(4)])
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""クラウドの代表的なサービスを、小さく作って仕組みを確かめるプログラム。"""`
2. 使うモジュールを読み込みます：`from pathlib import Path`
3. クラス`ObjectStorage`を作ります（1行目は`class ObjectStorage:`）。フォルダを使って、オブジェクトストレージをまねる。キーの「/」は、ただの文字として扱う。

    `ObjectStorage(folder)`で作ったときに、`__init__`で次の属性を用意します。

    | 属性 | 最初の値 | 意味 |
    |---|---|---|
    | `self.folder` | `Path(folder)` | データを置くフォルダ |

    `__init__`の最後に、`self.folder.mkdir(parents=True, exist_ok=True)`でフォルダを作っておきます（フォルダがないと、ファイルを書き込めません）。

    メソッドの中身（形で`...  # 自分で書く`になっているところ）を、自分で考えて書きます。何をするメソッドかは、形のdocstring（`"""`で囲んだ説明）に書いてあります。メソッドはどれも、クラスの中（4文字下げ）に並べます。

    名前が`_`で始まるメソッド（`_path`）は、「クラスの中だけで使う、下働きのメソッド」という目印です。Pythonの決まりではなく、読む人への合図です。

4. クラス`LoadBalancer`を作ります（1行目は`class LoadBalancer:`）。リクエストを、動いているサーバーへ順番に振り分ける（ラウンドロビン）。

    `LoadBalancer(servers)`で作ったときに、`__init__`で次の属性を用意します。

    | 属性 | 最初の値 | 意味 |
    |---|---|---|
    | `self.servers` | `list(servers)` | 振り分け先のサーバーの名前のリスト |
    | `self.down` | `set()` | 止まっているサーバー（ヘルスチェックに失敗したもの） |
    | `self.position` | `0` | 次に使うサーバーの番号 |

    メソッドの中身（形で`...  # 自分で書く`になっているところ）を、自分で考えて書きます。何をするメソッドかは、形のdocstring（`"""`で囲んだ説明）に書いてあります。メソッドはどれも、クラスの中（4文字下げ）に並べます。

5. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `ObjectStorage.put`：`self._path(key)` のファイルに `data` を書き込む（`write_text`、`encoding="utf-8"`）
- `ObjectStorage.list`：まず、フォルダの中のファイル名を、キーの形に戻したリスト `keys` を作る。書き方は `[p.name.replace("__", "/") for p in self.folder.iterdir()]`。次に、`keys` のうち `prefix` で始まるものだけを、名前順（`sorted`）に並べて返す
- `LoadBalancer.next_server`：今の位置のサーバーを取り出し、位置を1つ進める（最後まで行ったら0に戻る：% を使う）。そのサーバーが止まっていなければ、それを返す。これを、多くてもサーバーの台数の回数だけくり返す（`for _ in range(len(self.servers)):`）。くり返しが終わっても見つからなければ None を返す
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-CLOUD-002-H2
python 09-cloud/02-services/services.py
```

```text
photos/ で始まるキー： ['photos/2026/cat.txt', 'photos/2026/dog.txt']
cat の中身： ねこの写真（のつもり）

6回のリクエスト： ['サーバーA', 'サーバーB', 'サーバーC', 'サーバーA', 'サーバーB', 'サーバーC']
Bが止まった後： ['サーバーA', 'サーバーC', 'サーバーA', 'サーバーC']
```

実行すると、`09-cloud/02-services/bucket/`ができます。中を見ると、キーの`/`が`__`に置き換わった、平らなファイルが並んでいます。「フォルダのように見えて、実はキーで並んでいるだけ」という、オブジェクトストレージの考え方そのものです。

**確認：** `check.py`で4/4になり、Bが止まった後はAとCだけに振り分けられれば成功です。

!!! question "考えてみよう　`B01-CLOUD-002-Q2`"

    ロードバランサーの後ろにサーバーを3台置くと、1台が止まってもサービスは続きます。では、APIサーバーが「ログイン中のユーザー」を自分のメモリーに覚えている場合、どんな困ったことが起きるでしょうか。どこに保存すればよいでしょうか。

## Claudeと答え合わせしよう

```text
B01-CLOUD-002-H1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - クラウドのサービスも、コンピューティング・ストレージ・ネットワーク・データベースに分けて考える
    - マネージドサービスやサーバーレスは、管理の手間を事業者に任せる
    - 3社のサービスは役割が近くても同じではない。公式サイトで確かめる

!!! next "次のレベル"

    中級では、実際のクラウドでこれらのサービスを組み合わせて、Webアプリを動かします。
