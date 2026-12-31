---
id: B01-CLOUD-005
title: 発展：サーバーレスでAPIを公開しよう
level: 発展
area: クラウド
required: false
time_min: 130
cost: 無料クレジット・無料枠の範囲なら無料（超えると有料）
env: [macOS, Linux, WSL2, ブラウザ]
checked: 2026-12-21
sources:
  - title: "AWS Lambda：関数URLの呼び出し（リクエストとレスポンスの形式）"
    url: "https://docs.aws.amazon.com/lambda/latest/dg/urls-invocation.html"
  - title: "AWS Lambda：関数URLのアクセス制御"
    url: "https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html"
  - title: "AWS Lambda：ランタイム"
    url: "https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html"
  - title: "AWS Lambda の料金"
    url: "https://aws.amazon.com/lambda/pricing/"
  - title: "Google Cloud：gcloud で Cloud Run functions をデプロイする"
    url: "https://docs.cloud.google.com/run/docs/quickstarts/functions/deploy-functions-gcloud"
  - title: "Google Cloud：ソースコードから Cloud Run にデプロイする"
    url: "https://docs.cloud.google.com/run/docs/deploying-source-code"
  - title: "Google Cloud：Cloud Run の Python ランタイム"
    url: "https://docs.cloud.google.com/run/docs/runtimes/python"
---

# 発展：サーバーレスでAPIを公開しよう

!!! warning "初級より一歩先の、任意の発展レッスンです。費用の発生する可能性があります"

    - 先に「[発展：CLIとSDKでクラウドのストレージを操作しよう](04-cli-sdk.md)」を終えてください。CLIのインストールとログインは、そのレッスンの手順を使います。
    - 無料クレジットや無料枠の条件は、変わることがあります。始める前に、公式サイトで確かめてください。
    - 制作時に確かめた範囲：AWSの入口は、AWSが配布しているLambdaのPython 3.14の実行環境（コンテナイメージ）で動かしました。Google Cloudの入口は、手元でfunctions-frameworkを使って動かしました。実際のアカウントへのデプロイ（作ったプログラムをクラウドに置いて、動かせる状態にすること）は、未検証です。公式ドキュメントと違うところがあれば、公式ドキュメントに従ってください。

## このページでできるようになること

- 自分で書いたPythonのプログラムを、サーバーレスでインターネットに公開できる
- クラウドごとに違う「入口」と、どこでも同じ「中身」を分けて作れる
- 公開したAPIのログを見て、作ったものをすべて片付けられる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `09-cloud/05-serverless/api_core.py` | 自分で作る（`B01-CLOUD-005-H1`） |
| `09-cloud/05-serverless/lambda_function.py` | 自分で作る（AWSを選んだ人。`B01-CLOUD-005-H2`） |
| `09-cloud/05-serverless/main.py` | 自分で作る（Google Cloudを選んだ人。`B01-CLOUD-005-H2`） |
| `09-cloud/05-serverless/requirements.txt` | 自分で作る（Google Cloudを選んだ人。`B01-CLOUD-005-H2`） |
| `09-cloud/05-serverless/trust-policy.json` | 自分で作る（AWSを選んだ人。`B01-CLOUD-005-H3`） |

!!! mydiagram "今回の構成図"

    09章の最初に描いた自分の構成図（`09-cloud/01-cloud/architecture.drawio`）を開いて、横に置こう。

    - 今回は、図の仮想サーバーの代わりに、サーバーレスの関数でAPIを動かします
    - 図の仮想サーバーを「関数」に置きかえた図を、もう1枚描いてみよう。何がいらなくなったか

## まずイメージをつかもう

08章では、コンテナでWebサーバーを動かしました。そのときは、サーバー（コンテナ）をずっと動かしておく必要がありました。

**サーバーレス**では、プログラム（関数）をクラウドに置いておくだけです。リクエストが届いたときだけ、クラウドが関数を動かします。誰も呼ばなければ、何も動きません。

```mermaid
flowchart LR
  U["ブラウザ・curl"] -->|"https://…/add?a=2&b=3"| E["クラウドの入り口<br>（URL）"]
  E --> W["入口の関数<br>クラウドごとに違う"]
  W --> C["api_core.handle<br>どこでも同じ"]
  C --> W
  W -->|JSON| U
  W -.->|print| L[("ログ")]
```

このレッスンでは、プログラムを2つに分けます。

- **中身**（`api_core.py`）：メソッド・パス・クエリを受け取り、結果を返す。クラウドのことは何も知らない
- **入口**（AWSは`lambda_function.py`、Google Cloudは`main.py`）：クラウドから届いたリクエストを、中身が分かる形に直して渡す

こう分けておくと、中身は手元で何度でもテストできます。クラウドを乗り換えるときも、入口だけを書き直せば済みます。

## 仕組みを知ろう

### AWSとGoogle Cloudの違い

CLOUD-004で選んだクラウドを、そのまま使います。

| 項目 | AWS | Google Cloud |
|---|---|---|
| サービス | AWS Lambda（**関数URL**で公開する） | Cloud Run functions |
| 入口の関数 | `lambda_handler(event, context)` | `@functions_framework.http`を付けた関数 |
| 受け取るもの | イベント（辞書）。パスは`event["rawPath"]` | Flaskのリクエスト。パスは`request.path` |
| 返すもの | `statusCode`・`headers`・`body`を持つ辞書 | 本文・ステータスコード・ヘッダーの組 |
| クラウドへの送り方 | ファイルをzipにまとめて送る | フォルダを送り、クラウドでコンテナを作る |
| 関数が使う権限 | **実行ロール**（Lambdaが使うIAMロール）を自分で作る | ビルドに使う**サービスアカウント**に、権限を付ける |
| 無料枠（1か月） | 100万リクエストと、40万GB秒 | Cloud Run：200万リクエストなど |

2026年12月時点の公式サイトの内容です。Google Cloudでは、ビルドしたコンテナイメージの保存（Artifact Registry）に、少額の費用のかかる場合があります。最後に、プロジェクトごと削除して片付けます。

### 「誰でも呼べるURL」の注意

このレッスンでは、ログインせずに誰でも呼べるURLにします（AWSは認証タイプ`NONE`、Google Cloudは`--allow-unauthenticated`）。URLを知っている人は、回数の制限なく呼べます。

- 秘密の情報を返す処理を、置かない
- URLを、SNSなどに公開しない
- 確かめ終わったら、すぐに削除する

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>エンドポイント | APIを呼び出すときの、URLなどの宛先 |
| <span class="term-star">★</span>ハンドラー（Handler） | リクエストやイベントが届いたときに、呼ばれる関数 |
| ☆関数URL | Lambdaの関数に付ける、専用のHTTPSのURL |
| ☆実行ロール | Lambdaの関数が、ほかのサービスを使うときの権限 |
| ☆サービスアカウント | 人ではなく、プログラムが使うためのGoogle Cloudのアカウント |
| ☆コールドスタート | しばらく呼ばれていない関数を、準備から始めるため、最初の呼び出しが遅くなること |

!!! question "考えてみよう　`B01-CLOUD-005-Q1`"

    このレッスンでは、プログラムを「中身」と「入口」に分けました。分けずに、`lambda_handler`の中にすべての処理を書いた場合と比べて、困ることは何でしょうか。テストとクラウドの乗り換えの、2つの点から考えてみましょう。

## APIの中身を作ろう　`B01-CLOUD-005-H1`

まず、どのクラウドでも同じように使える、APIの中身を作ります。`/`・`/add`・`/echo`の3つのパスに答えます。

| リクエスト | 返すもの |
|---|---|
| `GET /` | あいさつと、使えるパスの一覧 |
| `GET /add?a=2&b=3` | `a`と`b`と、その合計 |
| `GET /echo?text=クラウド` | 文字と、その文字数 |
| 数でない`a`・`b` | 400（リクエストの誤り） |
| ないパス | 404 |
| GET以外のメソッド | 405（そのメソッドは使えない） |

`handle`は、次の順番で調べて、返すものを決めます。

```mermaid
flowchart TD
  H["handle(method, path, params)"] --> M{"method は GET？"}
  M -->|"いいえ"| E405["405"]
  M -->|"はい"| P{"path は？"}
  P -->|"/"| R1["200<br>あいさつと、パスの一覧"]
  P -->|"/add"| N{"a と b は数？"}
  N -->|"はい"| R2["200<br>a、b、合計"]
  N -->|"いいえ"| E400["400"]
  P -->|"/echo"| R3["200<br>文字と文字数"]
  P -->|"それ以外"| E404["404"]
```

### 設計で使う書き方を小さく試そう

**これから何をするか：** このあと`api_core.py`に、小さなAPIの中心部分を書きます。H2・H3では、これをクラウドのサーバーレスの関数から呼び出して、インターネットに公開します。

- `parse_number(text)`（下準備・完成済み）：クエリの文字`"3.5"`を数にする。数として読めなければ`None`を返す
- `handle(method, path, params)`：パス（`/`・`/add`・`/echo`）ごとに処理して、`(ステータスコード, 返す辞書)`を返す。`/add?a=2&b=3`なら、`parse_number`で`a`と`b`を数にして足す

`handle`は、`if`と辞書で書けます。下準備の`parse_number`には、新しい書き方がいくつか入っているので、何をしているのかが分かるように、対話モードで試しておきます。

| 順 | 試すこと | `parse_number`のどこで使うか |
|---|---|---|
| 1 | 文字列を小数にする・できないときのエラー | `float(text)`で数にする。`abc`や、クエリがないとき（`None`）はエラーになる |
| 2 | 2種類のエラーをまとめて受け止める | どちらのエラーでも、`None`を返す |
| 3 | ふつうの数か・整数かを調べる | 無限大を数として扱わない。`2.0`を`2`にする |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

#### 1. 文字列を小数にする・できないときのエラー

**目的：** クエリの値は、`"3.5"`のような文字列で届きます。`parse_number`は、まず`float`で小数にします。数でない文字や、クエリに`a`がないとき（`None`）に何が起きるかを確かめます。

```python title="一般形"
float(文字列)   # 文字列を小数にする（読めなければ ValueError、None なら TypeError）
```

```pycon
>>> float("3.5")
3.5
>>> float("2")
2.0
>>> float("abc")
Traceback (most recent call last):
  ...
ValueError: could not convert string to float: 'abc'
>>> float(None)
Traceback (most recent call last):
  ...
TypeError: float() argument must be a string or a real number, not 'NoneType'
```

| 行 | すること |
|---|---|
| `float("3.5")`・`float("2")` | 数の文字列は、小数になる。`"2"`も`2.0`（小数）になる |
| `float("abc")` | 数として読めないので、`ValueError`というエラーになる |
| `float(None)` | `None`は文字列でも数でもないので、`TypeError`というエラーになる。`params.get("a")`は、クエリに`a`がないと`None`を返すので、これが起きる |

#### 2. 2種類のエラーをまとめて受け止める

**目的：** 1で見たとおり、失敗のしかたは2種類あります。`parse_number`は、どちらの場合も同じように`None`を返します。そのため、2種類のエラーを1つの`except`で受け止めます。

```python title="一般形"
try:
    エラーが起きるかもしれない処理
except (エラーの名前, エラーの名前):   # タプルで並べると、どれでも受け止める
    エラーが起きたときの処理
```

```pycon
>>> def to_float(text):
...     try:
...         return float(text)
...     except (TypeError, ValueError):
...         return None
...
>>> to_float("3.5")
3.5
>>> to_float("abc") is None
True
>>> to_float(None) is None
True
```

`"abc"`（`ValueError`）でも`None`（`TypeError`）でも、エラーで止まらずに`None`が返りました。

#### 3. ふつうの数か・整数かを調べる

**目的：** `float("inf")`は「無限大」という特別な小数になります。無限大はJSONにできないので、`parse_number`は数として扱いません。また、`/add?a=2&b=3`の答えが`5.0`ではなく`5`になるように、小数点以下が0なら整数にします。

```python title="一般形"
math.isfinite(数)    # 無限大などではない、ふつうの数なら True
小数.is_integer()    # 小数点以下が0なら True
int(小数)            # 整数にする
```

```pycon
>>> import math
>>> math.isfinite(3.5)
True
>>> math.isfinite(float("inf"))
False
>>> (2.0).is_integer()
True
>>> (3.5).is_integer()
False
>>> int(2.0)
2
```

| 行 | すること |
|---|---|
| `math.isfinite(3.5)`・`math.isfinite(float("inf"))` | ふつうの数は`True`、無限大は`False`。`False`なら、`parse_number`は`None`を返す |
| `(2.0).is_integer()`・`(3.5).is_integer()` | `2.0`は小数点以下が0なので`True`。`2.0.is_integer()`と書くと`2.`までが数と読まれて分かりにくいので、かっこで囲む |
| `int(2.0)` | 整数の`2`にする。`parse_number`は、`is_integer()`が`True`のときに、こうして返す |

試し終わったら、`exit()`で対話モードを終わります。

### 書いてみよう

**作るファイル：** `09-cloud/05-serverless/api_core.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 09-cloud/05-serverless
touch 09-cloud/05-serverless/api_core.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:09-cloud/05-serverless/api_core.py -->
**`09-cloud/05-serverless/api_core.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="09-cloud/05-serverless/api_core.py（ファイル全体の形）"
"""サーバーレスの API の中身。どのクラウドでも同じように使える部分を、このファイルにまとめる。"""
import json
import math

ROUTES = ["/", "/add", "/echo"]


def parse_number(text):
    """文字列を数にする。整数なら int、小数なら float。数でなければ None を返す。"""
    try:
        value = float(text)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(value):        # inf や nan は JSON にできないので、数として扱わない
        return None
    if value.is_integer():             # 2.0 のように小数点以下が0なら、int にする
        return int(value)
    return value


def handle(method, path, params):
    """リクエストを処理して、ステータスコードと、返す辞書の組を返す。"""
    ...  # 自分で書く


def to_json(body):
    """辞書を JSON の文字列にする（日本語は、そのまま残す）。"""
    return json.dumps(body, ensure_ascii=False)


if __name__ == "__main__":
    requests = [
        ("GET", "/", {}),
        ("GET", "/add", {"a": "2", "b": "3.5"}),
        ("GET", "/add", {"a": "2", "b": "abc"}),
        ("GET", "/echo", {"text": "クラウド"}),
        ("POST", "/", {}),
        ("GET", "/nothing", {}),
    ]
    for method, path, params in requests:
        status, body = handle(method, path, params)
        print(status, method, path, to_json(body))
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""サーバーレスの API の中身。どのクラウドでも同じように使える部分を、このファイルにまとめる。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. 下準備の関数`parse_number`は、形のとおりに打ち込みます。

5. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `handle(method, path, params)` | リクエストを処理して、ステータスコードと、返す辞書の組を返す。 |

6. 下準備の関数`to_json`は、形のとおりに打ち込みます。

7. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `handle`：GET 以外のメソッドなら、405 と、`error` に「GET だけに対応しています」を入れた辞書を返す
- `handle`：パスが `"/"` なら、200 と、`message`（あいさつの文）と `routes`（ROUTES）を入れた辞書を返す
- `handle`：`"/add"` なら、`params` の `"a"` と `"b"` を `parse_number` で数にし、`a`・`b`・`sum`（合計）を入れた辞書を返す。どちらかが None なら、400 と、`error` にエラーの説明を入れた辞書を返す
- `handle`：`"/echo"` なら、`params` の `"text"`（なければ空の文字列）と、その文字数（`length`）を入れた辞書を返す
- `handle`：どれでもなければ、404 と、`error` に「見つかりません：」とパスをつなげた文を入れた辞書を返す
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-CLOUD-005-H1
python 09-cloud/05-serverless/api_core.py
```

```text
200 GET / {"message": "こんにちは、サーバーレス！", "routes": ["/", "/add", "/echo"]}
200 GET /add {"a": 2, "b": 3.5, "sum": 5.5}
400 GET /add {"error": "a と b に数を指定してください"}
200 GET /echo {"text": "クラウド", "length": 4}
405 POST / {"error": "GET だけに対応しています"}
404 GET /nothing {"error": "見つかりません：/nothing"}
```

**確認：** `check.py`で5/5になり、6つのリクエストに、上と同じステータスコードが返れば成功です。

## クラウドの入口を作ろう　`B01-CLOUD-005-H2`

次に、クラウドから届いたリクエストを、中身（`handle`）に渡す入口を作ります。選んだクラウドの方だけを作ります。

### AWSを選んだ人：`lambda_function.py`

関数URLにリクエストが届くと、Lambdaは、その内容を**イベント**（辞書）にして、`lambda_handler`に渡します。使うのは、次の部分です。

```json
{
  "rawPath": "/add",
  "queryStringParameters": {"a": "2", "b": "3"},
  "requestContext": {"http": {"method": "GET"}}
}
```

クエリがないリクエストでは、`queryStringParameters`がイベントに入っていません。返す辞書の`statusCode`・`headers`・`body`が、そのままHTTPのレスポンスになります。

`lambda_handler`は、イベントから3つを取り出して`handle`に渡し、結果をHTTPのレスポンスの形に戻します。

```mermaid
flowchart TD
  EV["イベント（辞書）<br>requestContext.http.method<br>rawPath<br>queryStringParameters"] -->|"取り出す"| H["handle(method, path, params)"]
  H -->|"(200, 辞書)"| RS["返す辞書<br>statusCode・headers・body"]
```

**作るファイル：** `09-cloud/05-serverless/lambda_function.py`（作業フォルダ`1-workspace`の中）

```bash
cd ~/ultimate-it-hands-on/1-workspace
touch 09-cloud/05-serverless/lambda_function.py
```

<!-- design:09-cloud/05-serverless/lambda_function.py -->
**`09-cloud/05-serverless/lambda_function.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="09-cloud/05-serverless/lambda_function.py（ファイル全体の形）"
"""AWS Lambda の入口。関数URLから届いたイベントを、api_core の handle に渡す。"""
from api_core import handle, to_json


def lambda_handler(event, context):
    """関数URLのイベントを受け取り、HTTP のレスポンスを表す辞書を返す。"""
    ...  # 自分で書く


if __name__ == "__main__":
    # 関数URLから届くイベントのうち、使う部分だけをまねたもの
    event = {
        "rawPath": "/add",
        "queryStringParameters": {"a": "2", "b": "3"},
        "requestContext": {"http": {"method": "GET"}},
    }
    print(lambda_handler(event, None))
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""AWS Lambda の入口。関数URLから届いたイベントを、api_core の handle に渡す。"""`
2. 使うモジュールを読み込みます：`from api_core import handle, to_json`。H1で作った`api_core.py`の関数を読み込む行です。自分で作ったファイルも、同じフォルダにあれば、`.py`を除いた名前で読み込めます（09章04の`from sync_plan import ...`と同じです）。
3. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `lambda_handler(event, context)` | 関数URLのイベントを受け取り、HTTP のレスポンスを表す辞書を返す。 |

4. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `lambda_handler`：メソッドは `event["requestContext"]["http"]["method"]`、パスは `event["rawPath"]` から取り出す。クエリは `event.get("queryStringParameters")` で、クエリがないときは None なので `{}` にする
- `lambda_handler`：`handle` の結果を受け取ったら、`print(f"{method} {path} -> {status}")` で記録を出す（`print` したものは、ログに残る）
- `lambda_handler`：`"statusCode"`（`status`）・`"headers"`・`"body"` の3つを持つ辞書を返す
- `lambda_handler`：`headers` の Content-Type は `"application/json; charset=utf-8"`。`body` は `to_json(body)` の文字列
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
python check.py B01-CLOUD-005-H2
python 09-cloud/05-serverless/lambda_function.py
```

```text
GET /add -> 200
{'statusCode': 200, 'headers': {'Content-Type': 'application/json; charset=utf-8'}, 'body': '{"a": 2, "b": 3, "sum": 5}'}
```

### Google Cloudを選んだ人：`main.py`

Cloud Run functionsでは、**functions-framework**というライブラリが、届いたリクエストを関数に渡します。渡すのは、Flask（PythonのWebフレームワーク）のリクエストです。返した組（本文・ステータスコード・ヘッダー）が、そのままHTTPのレスポンスになります。

プログラムでは、`import functions_framework`でこのライブラリを読み込み、入口の関数の1行上に`@functions_framework.http`と書きます。04章08で試したデコレーターです。「この関数を、HTTPのリクエストが届いたときに呼ぶ関数として登録する」という意味になります。06章03の`@router.route(...)`と同じ考え方です。`from api_core import handle, to_json`は、H1で作った`api_core.py`の関数を読み込む行です。09章04の`from sync_plan import ...`と同じです。

**作るファイル：** `09-cloud/05-serverless/main.py`と`09-cloud/05-serverless/requirements.txt`（作業フォルダ`1-workspace`の中）

```bash
cd ~/ultimate-it-hands-on/1-workspace
touch 09-cloud/05-serverless/main.py 09-cloud/05-serverless/requirements.txt
```

`requirements.txt`は、クラウドでコンテナを作るときに、インストールするライブラリの一覧です。次の1行を書きます。

```text
functions-framework==3.10.3
```

<!-- design:09-cloud/05-serverless/main.py -->
**`09-cloud/05-serverless/main.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="09-cloud/05-serverless/main.py（ファイル全体の形）"
"""Cloud Run functions の入口。届いた HTTP リクエストを、api_core の handle に渡す。"""
import functions_framework

from api_core import handle, to_json


@functions_framework.http
def api(request):
    """Flask のリクエストを受け取り、本文・ステータスコード・ヘッダーの3つの組を返す。"""
    ...  # 自分で書く
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""Cloud Run functions の入口。届いた HTTP リクエストを、api_core の handle に渡す。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `api(request)` | Flask のリクエストを受け取り、本文・ステータスコード・ヘッダーの3つの組を返す。 |

**書き方のヒント**（迷ったときに読みます）

- `api`：関数の1行上に `@functions_framework.http` を書く（HTTP で呼ばれる関数だと伝える）。メソッドは `request.method`、パスは `request.path`、クエリは `request.args.to_dict()` で取り出し、`handle` に渡す
- `api`：`handle` の結果を受け取ったら、`print(f"{request.method} {request.path} -> {status}")` で記録を出す。`print` したものは、ログに残る
- `api`：`to_json(body)` の文字列、`status`、ヘッダーの辞書の3つを、この順に並べて返す
- `api`：ヘッダーの辞書では、Content-Type を `"application/json; charset=utf-8"` にする
<!-- /design -->

```bash title="一般形"
functions-framework --target 関数名 --port ポート番号   # main.py の関数を入口にして、そのポートで待つサーバーを起動する
```

`check.py`で確かめてから、手元でサーバーとして動かします。functions-frameworkは、CLOUD-004で入れた`requirements-gcp.txt`に含まれています。

```bash
cd ~/ultimate-it-hands-on/1-workspace
python check.py B01-CLOUD-005-H2
cd 09-cloud/05-serverless
functions-framework --target api --port 8090
```

`--target api`は「`main.py`の`api`関数を入口にする」、`--port 8090`は「8090番のポートで待つ」という指定です。

もう1つターミナルを開いて、呼び出します。

```bash
curl "http://localhost:8090/add?a=2&b=3"
curl -i "http://localhost:8090/nothing"
```

```text
{"a": 2, "b": 3, "sum": 5}
HTTP/1.1 404 NOT FOUND
…
Content-Type: application/json; charset=utf-8
…
{"error": "見つかりません：/nothing"}
```

確かめたら、サーバーのターミナルで`Ctrl + C`を押して止めます。

**確認：** `check.py`で3/3になり、手元で上と同じ結果になれば成功です。

## クラウドに公開しよう　`B01-CLOUD-005-H3`

いよいよ、クラウドに公開します。CLOUD-004のSTEP 2の方法で、ログインしておきます（AWSは`aws login`。12時間で切れます）。

=== "AWS"

    **1. 実行ロールを作る**

    Lambdaの関数が使う権限（実行ロール）を作ります。「Lambdaというサービスが、このロールを使ってよい」と書いた**信頼ポリシー**のファイルを作ります。

    **作るファイル：** `09-cloud/05-serverless/trust-policy.json`（作業フォルダ`1-workspace`の中）

    ```bash
    cd ~/ultimate-it-hands-on/1-workspace/09-cloud/05-serverless
    touch trust-policy.json
    ```

    ```json
    {
      "Version": "2012-10-17",
      "Statement": [
        {
          "Effect": "Allow",
          "Principal": {"Service": "lambda.amazonaws.com"},
          "Action": "sts:AssumeRole"
        }
      ]
    }
    ```

    ロールを作り、ログを書く権限（`AWSLambdaBasicExecutionRole`）だけを付けます。

    ```bash title="一般形"
    aws iam create-role --role-name ロール名 --assume-role-policy-document file://ファイル名   # ロールを作る
    aws iam attach-role-policy --role-name ロール名 --policy-arn ポリシーのARN               # ロールに権限を付ける
    変数名=$(コマンド)                                   # コマンドの出力を、変数に入れる
    コマンド --query 取り出す項目 --output text          # AWS CLIの結果から、その項目だけを文字で取り出す
    ```

    ```bash
    aws iam create-role --role-name uitho-lambda-role --assume-role-policy-document file://trust-policy.json
    aws iam attach-role-policy --role-name uitho-lambda-role --policy-arn arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole
    ROLE_ARN=$(aws iam get-role --role-name uitho-lambda-role --query Role.Arn --output text)
    echo "$ROLE_ARN"
    ```

    **2. zipにまとめて、関数を作る**

    入口と中身の2つのファイルを、zipにまとめます。Pythonの`zipfile`を使うと、どのOSでも同じコマンドで作れます。

    ```bash title="一般形"
    python -m zipfile -c zipファイル名 ファイル ファイル   # ファイルを、zipにまとめる
    aws lambda create-function --function-name 関数名 --runtime 実行環境 --handler ファイル名.関数名 --zip-file fileb://zipファイル名 --role ロールのARN   # Lambdaの関数を作る
    ```

    ```bash
    python -m zipfile -c function.zip lambda_function.py api_core.py
    aws lambda create-function --function-name uitho-api --runtime python3.14 --handler lambda_function.lambda_handler --zip-file fileb://function.zip --role "$ROLE_ARN"
    ```

    `--handler`の`lambda_function.lambda_handler`は、「`lambda_function.py`の`lambda_handler`関数を呼ぶ」という意味です。作ったばかりのロールは、使えるようになるまで数秒かかります。ロールについてのエラーが出たら、10秒ほど待ってから、もう一度実行します。

    **3. 関数URLを作り、誰でも呼べるようにする**

    ```bash title="一般形"
    aws lambda create-function-url-config --function-name 関数名 --auth-type NONE   # 関数を呼ぶURLを作る
    aws lambda add-permission --function-name 関数名 --statement-id 名前 --action 許す操作 --principal '*' [オプション]   # 呼び出しを許す
    aws lambda get-function-url-config --function-name 関数名                       # 関数のURLの設定を表示する
    ```

    ```bash
    aws lambda create-function-url-config --function-name uitho-api --auth-type NONE
    aws lambda add-permission --function-name uitho-api --statement-id UrlPolicyInvokeURL --action lambda:InvokeFunctionUrl --principal '*' --function-url-auth-type NONE
    aws lambda add-permission --function-name uitho-api --statement-id UrlPolicyInvokeFunction --action lambda:InvokeFunction --principal '*' --invoked-via-function-url
    URL=$(aws lambda get-function-url-config --function-name uitho-api --query FunctionUrl --output text)
    echo "$URL"
    ```

    認証タイプが`NONE`でも、2つの`add-permission`で、呼び出しを許す必要があります（2025年10月から、2つとも必要になりました）。許していないと、呼び出したときに`403 Forbidden`になります。

    **4. 呼び出す**

    `URL`の最後には、`/`が付いています。

    ```bash
    curl "${URL}add?a=2&b=3"
    curl "${URL}echo?text=cloud"
    curl -i "${URL}nothing"
    ```

    **5. ログを見る**

    `print`した内容は、CloudWatch Logsに残ります。

    ```bash title="一般形"
    aws logs tail ロググループ名 --since 時間   # ログの最後の部分を表示する（--since 10m は、10分前から）
    ```

    ```bash
    aws logs tail /aws/lambda/uitho-api --since 10m
    ```

    `GET /add -> 200`のような行があれば、クラウドで自分の関数が動いた証拠です。

=== "Google Cloud"

    **1. 準備する**

    使うAPIを有効にし、ビルドに使うサービスアカウントに、Cloud Runのビルドの権限（`roles/run.builder`）を付けます。

    ```bash title="一般形"
    gcloud config get-value 設定の名前                    # 設定の値を表示する（project なら、今のプロジェクトID）
    gcloud projects describe プロジェクトID [オプション]   # プロジェクトの情報を表示する
    gcloud services enable API名 API名                    # 使うAPIを有効にする
    gcloud projects add-iam-policy-binding プロジェクトID --member=誰に --role=役割   # 権限を付ける
    ```

    ```bash
    cd ~/ultimate-it-hands-on/1-workspace/09-cloud/05-serverless
    PROJECT_ID=$(gcloud config get-value project)
    PROJECT_NUMBER=$(gcloud projects describe "$PROJECT_ID" --format="value(projectNumber)")
    gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com
    gcloud projects add-iam-policy-binding "$PROJECT_ID" --member="serviceAccount:${PROJECT_NUMBER}-compute@developer.gserviceaccount.com" --role=roles/run.builder
    ```

    権限が使えるようになるまで、数分かかることがあります。

    **2. デプロイする**

    今いるフォルダの中身を送り、クラウドでコンテナを作って動かします。フォルダの中身がそのまま送られるので、秘密の情報を置かないようにします。

    ```bash title="一般形"
    gcloud run deploy サービス名 --source フォルダ --function 関数名 --base-image 実行環境 --region 場所 [オプション]   # フォルダの中身を送り、Cloud Runで動かす
    ```

    ```bash
    gcloud run deploy uitho-api --source . --function api --base-image python314 --region us-central1 --allow-unauthenticated
    ```

    `--function api`は「`main.py`の`api`関数を呼ぶ」、`--base-image python314`は「Python 3.14で動かす」という意味です。リポジトリ（Artifact Registry）を作るか聞かれたら、`Y`と答えます。

    **3. 呼び出す**

    ```bash
    URL=$(gcloud run services describe uitho-api --region us-central1 --format="value(status.url)")
    echo "$URL"
    curl "$URL/add?a=2&b=3"
    curl "$URL/echo?text=cloud"
    curl -i "$URL/nothing"
    ```

    **4. ログを見る**

    `print`した内容は、Cloud Loggingに残ります。

    ```bash
    gcloud run services logs read uitho-api --region us-central1
    ```

    `GET /add -> 200`のような行があれば、クラウドで自分の関数が動いた証拠です。

呼び出した結果は、手元で動かしたときと同じになるはずです。

```text
{"a": 2, "b": 3, "sum": 5}
{"text": "cloud", "length": 5}
```

**確認：** 自分のパソコン以外の場所（たとえば、スマホのブラウザ）から`/add?a=2&b=3`を開いても、同じ結果が表示されれば成功です。インターネットに公開できています。

!!! question "考えてみよう　`B01-CLOUD-005-Q2`"

    誰でも呼べるURLにしました。悪意のある人が、このURLを1秒に何千回も呼び続けたら、何が起きるでしょうか。

    費用と、ほかの利用者への影響の2つの点から考え、防ぐ方法を挙げてみましょう。

!!! question "考えてみよう　`B01-CLOUD-005-Q3`"

    同じAPIを、08章のようにコンテナに入れて、仮想サーバーで24時間動かす方法もあります。サーバーレスと比べて、費用・管理の手間・応答の速さは、それぞれどう違うでしょうか。

## 片付けよう　`B01-CLOUD-005-H4`

確かめ終わったら、すぐにすべて削除します。

=== "AWS"

    ```bash
    cd ~/ultimate-it-hands-on/1-workspace/09-cloud/05-serverless
    aws lambda delete-function-url-config --function-name uitho-api
    aws lambda delete-function --function-name uitho-api
    aws logs delete-log-group --log-group-name /aws/lambda/uitho-api
    aws iam detach-role-policy --role-name uitho-lambda-role --policy-arn arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole
    aws iam delete-role --role-name uitho-lambda-role
    rm function.zip
    aws logout
    ```

    最後に、管理画面のLambda・IAMのロール・CloudWatch Logsの一覧を開き、`uitho-`で始まるものが残っていないか確かめます。

=== "Google Cloud"

    ```bash
    gcloud run services delete uitho-api --region us-central1
    gcloud auth application-default revoke
    gcloud projects delete "$PROJECT_ID"
    ```

    プロジェクトを削除すると、その中のサービス・コンテナイメージ・ビルドの記録などが、まとめて削除されます。削除したプロジェクトは、一定の期間が過ぎると完全に消えます。

**確認：** `curl`で呼び出しても、つながらなくなれば成功です。当日と数日後に、請求の画面で、予想外の費用がかかっていないか確かめます。

## Claudeと答え合わせしよう

```text
B01-CLOUD-005-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - サーバーレスでは、関数を置くだけで、呼ばれたときだけクラウドが動かしてくれる
    - クラウドごとに違う入口と、どこでも同じ中身を分けると、手元でテストでき、乗り換えもしやすい
    - 関数に付ける権限は、必要なものだけにする（ここでは、ログを書く権限だけ）
    - 誰でも呼べるURLは、確かめ終わったらすぐ削除する

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| AWSで`403 Forbidden`が返る | `add-permission`を2つとも実行したか |
| AWSで`Internal Server Error`が返る | `aws logs tail`でエラーを見る。zipに`api_core.py`を入れ忘れていないか |
| Google Cloudのデプロイが、権限のエラーで失敗する | `roles/run.builder`を付けてから、数分待ったか |
| Google Cloudで`403`が返る | `--allow-unauthenticated`を付けてデプロイしたか。組織のアカウントでは、組織のポリシーで禁止されていることがある |
| 返ってきた日本語が文字化けする | `Content-Type`に`charset=utf-8`を付けたか |

!!! next "次のレベル"

    中級では、データベースやストレージと組み合わせたサーバーレスのアプリを作り、IaCで作成から削除までを自動化します。
