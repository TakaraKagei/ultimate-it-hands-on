---
id: B01-CLOUD-004
title: 発展：CLIとSDKでクラウドのストレージを操作しよう
level: 発展
area: クラウド
required: false
time_min: 135
cost: 無料クレジット・無料枠の範囲なら無料（超えると有料）
env: [macOS, Linux, WSL2, ブラウザ]
checked: 2026-12-21
sources:
  - title: "AWS CLI：最新バージョンのインストール"
    url: "https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html"
  - title: "AWS CLI：コンソールの認証情報でログインする（aws login）"
    url: "https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.html"
  - title: "Boto3：認証情報"
    url: "https://docs.aws.amazon.com/boto3/latest/guide/credentials.html"
  - title: "AWS 無料利用枠"
    url: "https://aws.amazon.com/free/"
  - title: "Google Cloud CLI のインストール"
    url: "https://docs.cloud.google.com/sdk/docs/install-sdk"
  - title: "Google Cloud：gcloud CLI で Cloud Storage を使う"
    url: "https://docs.cloud.google.com/storage/docs/discover-object-storage-gcloud"
  - title: "Google Cloud：ローカル開発環境で ADC を設定する"
    url: "https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment"
  - title: "Google Cloud の無料プログラム"
    url: "https://docs.cloud.google.com/free/docs/free-cloud-features"
---

# 発展：CLIとSDKでクラウドのストレージを操作しよう

!!! warning "初級より一歩先の、任意の発展レッスンです。費用の発生する可能性があります"

    - 先に「[実際のクラウドを安全に触ってみよう](03-try-cloud.md)」のSTEP 1・2（多要素認証と予算アラート）を済ませてください。
    - クラウドのアカウント作成には、クレジットカードなどの支払い方法が必要です。18歳未満の人は、保護者と一緒に進めてください。
    - 無料クレジットや無料枠の条件は、変わることがあります。始める前に、公式サイトで確かめてください。
    - 制作時に確かめた範囲：Pythonのプログラムは、本物のSDKを使い、手元で動くクラウドのまね（エミュレーター）を相手に動作を確かめました。実際のアカウントでのコマンドの実行は、未検証です。公式ドキュメントと違うところがあれば、公式ドキュメントに従ってください。

## このページでできるようになること

- AWSかGoogle Cloudを自分で選び、CLI（コマンド）でログインして、バケットにファイルを置き、片付けられる
- アクセスキーをファイルへ書かずに、Pythonのプログラム（SDK）からクラウドを操作できる
- 手元とバケットの違いだけを送る「同期」のプログラムを、自分で書ける

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `09-cloud/04-cli-sdk/sync_plan.py` | 自分で作る（`B01-CLOUD-004-H2`） |
| `09-cloud/04-cli-sdk/aws_sync.py` | 自分で作る（AWSを選んだ人。`B01-CLOUD-004-H3`） |
| `09-cloud/04-cli-sdk/gcp_sync.py` | 自分で作る（Google Cloudを選んだ人。`B01-CLOUD-004-H3`） |
| `09-cloud/04-cli-sdk/site/` | バケットに置く、練習用のWebサイト（HTML・CSS） |

!!! mydiagram "今回の構成図"

    09章の最初に描いた自分の構成図（`09-cloud/01-cloud/architecture.drawio`）を開いて、横に置こう。

    - 今回は、図のオブジェクトストレージを、画面ではなくCLIとSDKから操作します
    - 図に「自分のパソコン（CLI・SDK）」を描き足し、ストレージへの矢印を引こう

## まずイメージをつかもう

CLOUD-003では、管理画面（ブラウザ）で操作しました。仕事では、同じ操作を**コマンド**や**プログラム**で行うことがよくあります。同じ手順を何度でも正確に繰り返せて、記録が残り、自動化（10章のCI/CDやIaC）にもつながるからです。

```mermaid
flowchart LR
  subgraph PC["自分のパソコン"]
    CLI["CLI<br>aws / gcloud"]
    SDK["Pythonのプログラム<br>SDK（boto3 など）"]
    CRED[("一時的な<br>認証情報")]
  end
  CLI --> API["クラウドのAPI<br>（HTTPS）"]
  SDK --> API
  CRED -.->|誰が操作しているか| API
  API --> B[("バケット")]
```

管理画面も、CLIも、SDKも、裏では同じ**API**（06章）を呼んでいます。違うのは、人がボタンを押すか、コマンドを打つか、プログラムが呼ぶか、だけです。

## 仕組みを知ろう

### AWSとGoogle Cloud、どちらを選ぶか

どちらを選んでもかまいません。仕事や学校で使う予定がある方を選ぶのがおすすめです。このレッスンと次のレッスンでは、同じクラウドを使い続けます。

| 項目 | AWS | Google Cloud |
|---|---|---|
| 始めたときの特典 | 新しいアカウントに、最大200ドル分のクレジット。無料プランは6か月か、クレジットを使い切るまで | 90日間使える、300ドル分のクレジット |
| 請求について | 有料プランに切り替えない限り、請求されない | 自分で有料の請求先アカウントに切り替えない限り、請求されない |
| オブジェクトストレージ | Amazon S3 | Cloud Storage |
| CLI | AWS CLI（`aws`コマンド） | Google Cloud CLI（`gcloud`コマンド） |
| PythonのSDK | boto3 | google-cloud-storage |
| このレッスンで使うリージョン | 東京（`ap-northeast-1`） | アイオワ（`us-central1`）。Cloud Storageの無料枠は、アメリカの一部のリージョンだけが対象のため |

2026年12月時点の、各社の公式サイトの内容です。特典や無料枠の条件は変わることがあります。

### アクセスキーを、ファイルに書かない

プログラムからクラウドを操作するには、「誰が操作しているか」を示す**認証情報**が必要です。

昔からある方法は、**アクセスキー**（長い期間使える、パスワードのような文字列）をファイルに書いておくことです。しかし、このファイルをうっかりGitHubに公開してしまい、他人にクラウドを使われる事故が後を絶ちません。

このレッスンでは、ブラウザでログインして、**一時的な認証情報**を手元に置く方法を使います。

| | AWS | Google Cloud |
|---|---|---|
| ログインのコマンド | `aws login`（AWS CLI 2.32.0以降） | `gcloud auth application-default login` |
| 保存される場所 | `~/.aws/login/cache` | gcloudの設定フォルダの中 |
| 有効な期間 | 最長12時間。過ぎたら、もう一度ログインする | ファイルにリフレッシュトークン（ログインし直さずに、新しい鍵を受け取るための札）が残るので、終わったら`revoke`で消す |
| 片付け | `aws logout` | `gcloud auth application-default revoke` |

SDKは、この認証情報を自動で探して使います。だから、プログラムの中にキーを書く必要はありません。

### 違うファイルだけを送る「同期」

バケットにサイトのファイルを置くとき、毎回すべてを送り直すのは無駄です。そこで、手元のファイルとバケットのファイルを比べて、**違うものだけ**を送ります（`aws s3 sync`や`gcloud storage rsync`と同じ考え方です）。

比べるのには、**ハッシュ**の一種である**MD5**を使います。ハッシュは、ファイルの中身から計算する「指紋」のような値で、中身が1文字でも違えば、まったく違う値になります（ハッシュは11章でも学びます）。

| | 手元 | AWS（S3） | Google Cloud（Cloud Storage） |
|---|---|---|---|
| MD5の取り方 | `hashlib.md5`で計算する | 一覧の**ETag**。`"`で囲まれた16進数の文字列 | 一覧の`md5_hash`。Base64で表した文字列 |
| 比べる前の変換 | なし | `"`を外す | 16進数の文字列に直す |

!!! info "S3のETagが、MD5にならないこともあります"

    S3のETagがファイルのMD5と同じになるのは、1回でアップロードしたファイルなどの場合です。大きなファイルを分けてアップロードする（マルチパートアップロード）と、ETagはMD5とは違う値になります。このレッスンで送るのは小さなファイルだけです。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>SDK | プログラムからサービスを使うための、ライブラリなどのまとまり |
| <span class="term-star">★</span>認証情報 | 「誰が操作しているか」をクラウドに示す情報 |
| <span class="term-star">★</span>リージョン | クラウドのデータセンターがある地域。東京・大阪・アイオワなど |
| ☆アクセスキー | 長い期間使える認証情報。漏れると、他人に使われてしまう |
| ☆ETag | S3がオブジェクトごとに付ける値。小さなファイルではMD5と同じになる |
| ☆ドライラン（Dry run） | 実際には変更せず、何が起きるかだけを表示すること |

!!! question "考えてみよう　`B01-CLOUD-004-Q1`"

    アクセスキーを書いたファイルを、うっかりGitHubの公開リポジトリに送ってしまったとします。何が起きる可能性があるでしょうか。

    このレッスンの「一時的な認証情報」を使う方法だと、どこが安全になるでしょうか。

## CLIでバケットを操作しよう　`B01-CLOUD-004-H1`

AWSかGoogle Cloudの、どちらか1つを選んで進めます。以下のタブは、選んだ方だけを読みます。

CLIのコマンドは、どちらも次の形です。

```bash title="一般形"
aws サービス名 操作 [オプション]               # AWS CLI（例：aws s3 ls）
gcloud グループ名 操作 [オプション]            # Google Cloud CLI（例：gcloud storage ls）
aws --version                                  # AWS CLIのバージョンを表示する
gcloud --version                               # Google Cloud CLIのバージョンを表示する
```

### STEP 1：CLIをインストールする

インストール用のファイルは、作業フォルダの外（ホームフォルダ）でダウンロードします。

=== "AWS"

    macOSの場合：

    ```bash title="一般形"
    curl URL -o ファイル名                  # URLの中身を取ってきて、ファイルに保存する
    sudo installer -pkg ファイル名 -target /   # macOSで、インストーラーのファイルを使って入れる
    ```

    ```bash
    cd ~
    curl "https://awscli.amazonaws.com/AWSCLIV2.pkg" -o "AWSCLIV2.pkg"
    sudo installer -pkg AWSCLIV2.pkg -target /
    aws --version
    ```

    Linux・WSL2（x86_64）の場合：

    ```bash title="一般形"
    unzip ファイル名.zip   # zipのファイルを展開する
    ```

    ```bash
    cd ~
    curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
    unzip awscliv2.zip
    sudo ./aws/install
    aws --version
    ```

    `aws-cli/2.32.0`以上と表示されれば成功です。ARMのLinuxなど、ほかの環境は[公式のインストール手順](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)を見ます。

=== "Google Cloud"

    macOSの場合（Apple シリコンのMac。Intelのmacは、ファイル名の`arm`を`x86_64`に変えます）：

    ```bash title="一般形"
    curl -O URL               # URLの中身を、同じ名前のファイルに保存する
    tar -xf ファイル名.tar.gz   # tar.gz のファイルを展開する
    ```

    ```bash
    cd ~
    curl -O https://dl.google.com/dl/cloudsdk/channels/rapid/downloads/google-cloud-cli-darwin-arm.tar.gz
    tar -xf google-cloud-cli-darwin-arm.tar.gz
    ./google-cloud-sdk/install.sh
    ```

    途中の質問には`Y`と答えます。終わったら、ターミナルを開き直して確かめます。

    ```bash
    gcloud --version
    ```

    Linux・WSL2（Ubuntu）の場合は、[公式のインストール手順](https://docs.cloud.google.com/sdk/docs/install-sdk)の「Debian/Ubuntu」の手順に従います。

### STEP 2：ログインする

=== "AWS"

    毎日の作業には、アカウントを作ったときの**ルートユーザー**を使いません。管理画面で、作業用の**IAMユーザー**を作り、多要素認証を設定します（手順は[IAMの公式ドキュメント](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_create.html)を見ます）。

    このレッスンと次のレッスンでは、S3・Lambda・IAMロールを作ります。練習用のアカウントでは、作業用のIAMユーザーに、次の2つの権限を付けると簡単です。

    - `AdministratorAccess`（すべての操作ができる。仕事では、必要な権限だけに絞る）
    - `SignInLocalDevelopmentAccess`（`aws login`を使うための権限）

    権限を付けたら、ログインします。

    ```bash title="一般形"
    aws login    # ブラウザでサインインして、一時的な認証情報を受け取る
    aws logout   # ログアウトして、一時的な認証情報を消す
    ```

    ```bash
    aws login
    ```

    リージョンを聞かれたら、`ap-northeast-1`（東京）と入力します。ブラウザが開くので、作業用のIAMユーザーでサインインします。

    ログインできたか、「今、誰として操作しているか」を確かめます。

    ```bash title="一般形"
    aws sts get-caller-identity   # 今、誰として操作しているかを表示する
    ```

    ```bash
    aws sts get-caller-identity
    ```

    ```text
    {
        "UserId": "AIDA...",
        "Account": "123456789012",
        "Arn": "arn:aws:iam::123456789012:user/作業用のユーザー名"
    }
    ```

    `Arn`の最後が`user/作業用のユーザー名`なら成功です（数字はアカウントごとに違います）。`root`と表示されたら、ルートユーザーでログインしています。`aws logout`をして、作業用のIAMユーザーでやり直します。

=== "Google Cloud"

    管理画面で、このレッスン専用の**プロジェクト**を新しく作り、請求先アカウントにつなぎます（例：`uitho-practice`）。プロジェクトを分けておくと、最後にプロジェクトごと削除して、片付けを確実にできます。

    次に、CLIの設定とログインをします。ブラウザが開くので、自分のGoogleアカウントでログインし、作ったプロジェクトを選びます。

    ```bash title="一般形"
    gcloud init                              # CLIの設定とログインをする
    gcloud auth application-default login    # プログラム（SDK）が使う認証情報を用意する
    gcloud config list                       # 今の設定（アカウントとプロジェクト）を表示する
    ```

    ```bash
    gcloud init
    ```

    続けて、プログラム（SDK）が使う認証情報を用意します。これも、ブラウザでログインします。

    ```bash
    gcloud auth application-default login
    ```

    設定を確かめます。

    ```bash
    gcloud config list
    ```

    `account`に自分のアカウント、`project`に作ったプロジェクトのIDが表示されれば成功です。

### STEP 3：バケットを作り、ファイルを置く

バケットの名前は、**世界中で1つだけ**でなければなりません。`uitho-`の後に、自分だけの文字列と日付を付けます（小文字・数字・ハイフンだけを使います）。

名前は、シェルの変数`BUCKET`に入れておきます。ターミナルを閉じると変数は消えるので、開き直したときは、もう一度`BUCKET=…`を実行します。

=== "AWS"

    ```bash title="一般形"
    aws s3 mb s3://バケット名                 # バケットを作る
    aws s3 cp コピー元 コピー先               # コピーする（バケットの中は s3://バケット名/ファイル名）
    aws s3 ls s3://バケット名                 # バケットの中身を一覧表示する
    diff ファイル ファイル                    # 2つのファイルの違いを表示する（同じなら何も表示しない）
    ```

    ```bash
    cd ~/ultimate-it-hands-on/1-workspace/09-cloud/04-cli-sdk
    BUCKET=uitho-yourname-1221
    aws s3 mb "s3://$BUCKET"
    aws s3 cp site/index.html "s3://$BUCKET/index.html"
    aws s3 ls "s3://$BUCKET"
    aws s3 cp "s3://$BUCKET/index.html" downloaded.html
    diff site/index.html downloaded.html
    ```

    `mb`はバケットを作る（make bucket）、`cp`はコピー、`ls`は一覧です。新しく作ったS3のバケットは、最初から公開アクセスがブロックされています。

=== "Google Cloud"

    ```bash title="一般形"
    gcloud storage buckets create gs://バケット名 [オプション]   # バケットを作る
    gcloud storage cp コピー元 コピー先       # コピーする（バケットの中は gs://バケット名/ファイル名）
    gcloud storage ls gs://バケット名         # バケットの中身を一覧表示する
    diff ファイル ファイル                    # 2つのファイルの違いを表示する（同じなら何も表示しない）
    ```

    ```bash
    cd ~/ultimate-it-hands-on/1-workspace/09-cloud/04-cli-sdk
    BUCKET=uitho-yourname-1221
    gcloud storage buckets create "gs://$BUCKET" --location=us-central1 --uniform-bucket-level-access --public-access-prevention
    gcloud storage cp site/index.html "gs://$BUCKET/index.html"
    gcloud storage ls "gs://$BUCKET"
    gcloud storage cp "gs://$BUCKET/index.html" downloaded.html
    diff site/index.html downloaded.html
    ```

    `--location`を付けないと、無料枠の対象外の場所（`us`）に作られます。`--public-access-prevention`は、公開アクセスを禁止する設定です。

`yourname`の部分は、自分だけの文字列に変えます。

**確認：** 一覧（`ls`）に`index.html`が表示され、最後の`diff`で何も表示されなければ成功です。ダウンロードしたファイルが、元のファイルとまったく同じだという意味です。

作ったバケットは、このレッスンの最後の「片付け」まで使います。

## 同期の計画を作ろう　`B01-CLOUD-004-H2`

ここからは、クラウドの種類に関係なく使える部分を、Pythonで作ります。手元の練習用のサイト（`09-cloud/04-cli-sdk/site/`）と、バケットの中身を比べて、「何をアップロードし、何を削除するか」の**計画**を作ります。

このファイルは、クラウドへつながずに動きます。まず、ここで比べ方を確かめておきましょう。

`make_plan`は、キーごとにMD5を比べて、3つのリストに仕分けます。動かして確かめる部分の例では、次のようになります。

```mermaid
flowchart LR
  A["index.html<br>手元とバケットで MD5 が同じ"] --> S["same"]
  B["about.html<br>バケットのものと MD5 が違う"] --> U["upload"]
  C["css/style.css<br>バケットにない"] --> U
  D["old.html<br>バケットにだけある"] --> X["delete"]
```

### 設計で使う書き方を小さく試そう

**これから何をするか：** このあと`sync_plan.py`に、手元のフォルダ（練習用のサイト）とバケットの中身を比べて、「何をアップロードし、何を削除するか」の計画を作る関数を書きます。H3では、この計画を使って、本物のバケットと同期します。

- `md5_of(path)`（完成済み）：ファイルの中身のMD5（ハッシュ）を求める。中身が同じなら、MD5も同じになる
- `local_inventory(folder)`：フォルダの中のファイルを、下のフォルダまで全部たどって、「キー（`css/style.css`のような相対パス）→ MD5」の辞書を作る
- `make_plan(local, remote)`：手元とバケットの辞書を比べて、`upload`・`delete`・`same`の3つのリストを作る

`make_plan`は、辞書と`in`、`sorted`（04章03）で書けます。新しいのは、`md5_of`と`local_inventory`で使う書き方です。練習用のサイトのフォルダを使って、対話モードで試しておきます。

| 順 | 試すこと | 設計のどこで使うか |
|---|---|---|
| 1 | MD5のハッシュを求める | 完成済みの`md5_of`で、ファイルの中身のMD5を求める |
| 2 | フォルダの中を、下のフォルダまで全部たどる | `local_inventory`で、サイトのファイルを全部取り出す |
| 3 | フォルダから見た相対パスを、`/`区切りの文字にする | `local_inventory`で、ファイルのパスからキーを作る |
| 4 | 文字列をくり返す | 最後の部分で、バケットの「古い」MD5の例`"0" * 32`を作る |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

#### 1. MD5のハッシュを求める

**目的：** 手元のファイルとバケットのファイルが同じかどうかは、中身のMD5で比べます。S3もCloud Storageも、ファイルのMD5を教えてくれるからです。完成済みの`md5_of`が使っている書き方を試します。

```python title="一般形"
hashlib.md5(バイト列).hexdigest()   # MD5 のハッシュを、16進数32文字で返す（05章01の sha1 と同じ使い方）
```

```pycon
>>> import hashlib
>>> hashlib.md5(b"hello").hexdigest()
'5d41402abc4b2a76b9719d911017c592'
```

`md5_of`では、`Path(path).read_bytes()`でファイルをバイト列で読み、それをこの形に渡しています。

#### 2. フォルダの中を、下のフォルダまで全部たどる

**目的：** 練習用のサイトには、`css`フォルダの中にも`style.css`があります。`local_inventory`は、下のフォルダの中まで全部たどって、ファイルだけを取り出します。02章02では自分で再帰を書きましたが、`Path`には、それをしてくれる書き方があります。

```python title="一般形"
フォルダのパス.rglob("*")   # 下のフォルダの中まで全部たどって、1つずつ取り出す（iterdir は、すぐ下だけ）
```

```pycon
>>> from pathlib import Path
>>> folder = Path("09-cloud/04-cli-sdk/site")
>>> for path in sorted(folder.rglob("*")):
...     print(path, path.is_file())
...
09-cloud/04-cli-sdk/site/about.html True
09-cloud/04-cli-sdk/site/css False
09-cloud/04-cli-sdk/site/css/style.css True
09-cloud/04-cli-sdk/site/index.html True
```

| 行 | すること |
|---|---|
| `folder = Path("09-cloud/04-cli-sdk/site")` | 練習用のサイトのフォルダ |
| `for path in sorted(folder.rglob("*")):` | 下のフォルダまで全部たどって、名前順に1つずつ取り出す |
| `print(path, path.is_file())` | パスと、ファイルかどうかを表示する。`css`はフォルダなので`False`。`local_inventory`では、これを飛ばす |

#### 3. フォルダから見た相対パスを、`/`区切りの文字にする

**目的：** バケットのキーは、サイトのフォルダから見た相対パス（`css/style.css`）です。`local_inventory`は、2で取り出したパスから、この形のキーを作ります。

```python title="一般形"
パス.relative_to(フォルダ)   # そのフォルダから見た相対パス
パス.as_posix()              # パスを「/」区切りの文字列にする（Windowsでも / になる）
```

```pycon
>>> path = folder / "css" / "style.css"
>>> path.relative_to(folder)
PosixPath('css/style.css')
>>> path.relative_to(folder).as_posix()
'css/style.css'
```

| 行 | すること |
|---|---|
| `path.relative_to(folder)` | `09-cloud/04-cli-sdk/site/css/style.css`から、前の`site`までを取り除いた`css/style.css`のパスにする |
| `.as_posix()` | パスを、`/`区切りのふつうの文字列にする。これがキーになる |

#### 4. 文字列をくり返す

**目的：** 最後の部分では、バケットの中身の例として、「中身が古い」ファイルのMD5に`"0" * 32`（0が32個）を使います。本物のMD5とは必ず違う値にするためです。

```pycon
>>> "0" * 5
'00000'
```

文字列に数を掛けると、その回数だけくり返した文字列になります。

試し終わったら、`exit()`で対話モードを終わります。

設計の`Path(__file__).resolve().parent`の`resolve()`は、パスを、`/`から始まる完全なパス（絶対パス）に直します。`__file__`と`parent`は06章01で使いました。

### 書いてみよう

**作るファイル：** `09-cloud/04-cli-sdk/sync_plan.py`（作業フォルダ`1-workspace`の中）

フォルダは、練習用のサイト（`site/`）と一緒に用意されています。空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
touch 09-cloud/04-cli-sdk/sync_plan.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:09-cloud/04-cli-sdk/sync_plan.py -->
**`09-cloud/04-cli-sdk/sync_plan.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="09-cloud/04-cli-sdk/sync_plan.py（ファイル全体の形）"
"""手元のフォルダとバケットの中身を比べて、アップロードと削除の計画を作るプログラム。"""
import hashlib
from pathlib import Path


def md5_of(path):
    """ファイルの MD5（16進数の文字列）を返す。"""
    return hashlib.md5(Path(path).read_bytes()).hexdigest()


def local_inventory(folder):
    """フォルダの中のファイルについて、キーと MD5 の辞書を返す。キーは「/」区切りの相対パス。"""
    ...  # 自分で書く


def make_plan(local, remote):
    """手元とバケットの「キーと MD5 の辞書」を比べ、upload・delete・same の3つのリストを持つ辞書を返す。"""
    ...  # 自分で書く


def summary(plan):
    """計画を1行の文にする。"""
    return f"アップロード {len(plan['upload'])} 件、削除 {len(plan['delete'])} 件、変更なし {len(plan['same'])} 件"


if __name__ == "__main__":
    site = Path(__file__).resolve().parent / "site"
    local = local_inventory(site)
    for key, md5 in local.items():
        print(md5, key)
    # バケットの中身の例：index.html は同じ、about.html は古い、old.html は手元で消したもの
    remote = {"index.html": local["index.html"], "about.html": "0" * 32, "old.html": "1" * 32}
    plan = make_plan(local, remote)
    print(plan)
    print(summary(plan))
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""手元のフォルダとバケットの中身を比べて、アップロードと削除の計画を作るプログラム。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 下準備の関数`md5_of`は、形のとおりに打ち込みます。

4. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `local_inventory(folder)` | フォルダの中のファイルについて、キーと MD5 の辞書を返す。キーは「/」区切りの相対パス。 |
    | `make_plan(local, remote)` | 手元とバケットの「キーと MD5 の辞書」を比べ、`upload`・`delete`・`same` の3つのリストを持つ辞書を返す。 |

5. 下準備の関数`summary`は、形のとおりに打ち込みます。

6. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `local_inventory`：ファイルだけを対象にし、名前が「`.`」で始まるもの（`.DS_Store` など）は飛ばす。キーは `path.relative_to(folder).as_posix()` で作る（Windowsでも「/」区切りになる）
- `make_plan`：`upload` は「手元にあり、バケットにないか MD5 が違う」キー、`delete` は「バケットにだけある」キー、`same` は「MD5 が同じ」キー。それぞれ名前順（`sorted`）のリストにする
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-CLOUD-004-H2
python 09-cloud/04-cli-sdk/sync_plan.py
```

```text
33c5dd4107586db777aefd507338d7cb about.html
eb4db32f9970734d2db2f5a4908e2e1d css/style.css
f9536f4f935454722d1153e82e523554 index.html
{'upload': ['about.html', 'css/style.css'], 'delete': ['old.html'], 'same': ['index.html']}
アップロード 2 件、削除 1 件、変更なし 1 件
```

MD5の値は、ファイルの中身が1文字でも違うと変わります。改行コードの違いなどで、上と違う値になることもありますが、計画の結果が同じなら問題ありません。

**確認：** `check.py`で4/4になり、`index.html`だけが「変更なし」になれば成功です。

## SDKでバケットと同期しよう　`B01-CLOUD-004-H3`

H2の計画を使って、本物のバケットと同期するプログラムを作ります。選んだクラウドの方だけを作ります。

作るファイルは、次のように分かれています。`sync_plan.py`はどちらのクラウドでも同じで、クラウドとやり取りする部分だけが違います。

```mermaid
flowchart TD
  P["sync_plan.py（H2）<br>local_inventory・make_plan"]
  A["aws_sync.py<br>boto3 で S3 と話す"] --> P
  G["gcp_sync.py<br>google-cloud-storage で話す"] --> P
  A --> S3[("S3 のバケット")]
  G --> GCS[("Cloud Storage のバケット")]
```

まず、SDKをインストールします。作業フォルダの1つ上（リポジトリのフォルダ）に、選んだクラウド用の`requirements-*.txt`があります。

=== "AWS"

    ```bash
    cd ~/ultimate-it-hands-on
    source .venv/bin/activate
    pip install -r requirements-aws.txt
    ```

    `aws login`の認証情報をboto3で使うには、boto3 1.41.0以降と、AWS Common Runtime（CRT）が必要です。`requirements-aws.txt`の`boto3[crt]`で、両方が入ります。

=== "Google Cloud"

    ```bash
    cd ~/ultimate-it-hands-on
    source .venv/bin/activate
    pip install -r requirements-gcp.txt
    ```

### 設計で使う書き方を小さく試そう

**これから何をするか：** このあと`aws_sync.py`か`gcp_sync.py`に、本物のバケットと同期するプログラムを書きます。バケットの中身を調べる`remote_inventory`と、計画どおりにアップロード・削除する`sync`は、SDK（`boto3`か`google.cloud.storage`）の書き方で書きます。SDKの書き方は、設計の「書き方のヒント」に書いてあります。

ここでは、それ以外の新しい書き方を試します。

| 順 | 試すこと | 設計のどこで使うか |
|---|---|---|
| 1 | 自分で作ったファイルから、関数を読み込む | ファイルの最初で、H2の`sync_plan.py`の関数を使えるようにする |
| 2 | 説明を表示して、プログラムを終わる | 最後の部分で、バケット名が渡されなかったときに、使い方を表示して終わる |
| 3 | Base64の文字列を、16進数の文字列に直す | Google Cloudだけ：`to_hex`で、Cloud StorageのMD5を、`md5_of`と比べられる形にする |

#### 1. 自分で作ったファイルから、関数を読み込む

**目的：** `aws_sync.py`と`gcp_sync.py`は、H2で作った`local_inventory`・`make_plan`・`summary`をそのまま使います。同じ関数を書き直さずに、`sync_plan.py`から読み込みます。

```python title="一般形"
from ファイル名（.py を除く） import 名前, 名前
```

```python
from sync_plan import local_inventory, make_plan, summary
```

`import`は、標準のモジュールだけでなく、自分で作ったファイルにも使えます。実行するファイルと同じフォルダにある`sync_plan.py`は、`.py`を除いた`sync_plan`という名前で読み込めます。`import boto3`と`from google.cloud import storage`は、上でインストールしたSDKを読み込む行です。

#### 2. 説明を表示して、プログラムを終わる

**目的：** `python aws_sync.py`のように、バケット名を付けずに動かされたら、先へ進めません。そのときは、正しい使い方を表示して、プログラムを終わります。

```python title="一般形"
sys.exit(文字列)   # 文字列を表示して、プログラムを終わる（終了コードは1になる）
```

設計では、`if len(sys.argv) < 2:`のときに`sys.exit("使い方：python aws_sync.py バケット名 [--apply]")`としています。`sys.argv`は03章03で使いました。対話モードで動かすと対話モードごと終わってしまうので、ここでは試しません。

#### 3. Base64の文字列を、16進数の文字列に直す

**目的：** Google Cloudを選んだ人だけが使います。Cloud Storageは、ファイルのMD5を**Base64**（バイト列を、英数字と`+`・`/`・`=`の文字だけで表す書き方）の文字列で返します。手元の`md5_of`は16進数の文字列なので、そのままでは比べられません。完成済みの`to_hex`は、Base64を16進数の文字列に直します。その中身を、対話モード（`python`）で試します。

```python title="一般形"
base64.b64decode(Base64の文字列)   # Base64 の文字列を、元のバイト列に戻す
バイト列.hex()                      # バイト列を、16進数の文字列にする
```

```pycon
>>> import base64
>>> import hashlib
>>> hashlib.md5(b"hello").hexdigest()
'5d41402abc4b2a76b9719d911017c592'
>>> raw = base64.b64decode("XUFAKrxLKna5cZ2REBfFkg==")
>>> raw
b']A@*\xbcK*v\xb9q\x9d\x91\x10\x17\xc5\x92'
>>> raw.hex()
'5d41402abc4b2a76b9719d911017c592'
```

| 行 | すること |
|---|---|
| `hashlib.md5(b"hello").hexdigest()` | 比べるために、`hello`のMD5を16進数で求めておく |
| `base64.b64decode("XUFAKrxLKna5cZ2REBfFkg==")` | Cloud Storageが返す形（`hello`のMD5をBase64で表したもの）を、バイト列に戻す |
| `raw.hex()` | 16進数の文字列にする。1行目と同じ文字列になったので、比べられる |

試し終わったら、`exit()`で対話モードを終わります。

### AWSを選んだ人：`aws_sync.py`

`sync`の中の流れは、次のとおりです。`apply`がFalseのときは、計画を作るだけで、バケットは変わりません（ドライラン）。

```mermaid
flowchart TD
  L["local_inventory(folder)"] --> P["make_plan"]
  R["remote_inventory(バケット)"] --> P
  P --> Q{"apply は True？"}
  Q -->|"いいえ"| D["計画を返すだけ<br>（ドライラン）"]
  Q -->|"はい"| U["upload のキーを送る<br>delete のキーを消す"]
  U --> E["計画を返す"]
```

**作るファイル：** `09-cloud/04-cli-sdk/aws_sync.py`（作業フォルダ`1-workspace`の中）

```bash
cd ~/ultimate-it-hands-on/1-workspace
touch 09-cloud/04-cli-sdk/aws_sync.py
```

`boto3.client("s3")`で作る**クライアント**が、S3のAPIを呼ぶ窓口です。バケットの一覧は、1回に最大1,000件ずつしか返ってこないので、**ページネーター**（続きを順番に取ってくれる仕組み）を使って、すべてのページを集めます。

<!-- design:09-cloud/04-cli-sdk/aws_sync.py -->
**`09-cloud/04-cli-sdk/aws_sync.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="09-cloud/04-cli-sdk/aws_sync.py（ファイル全体の形）"
"""手元のフォルダを、Amazon S3 のバケットに同期するプログラム。"""
import sys
from pathlib import Path

import boto3

from sync_plan import local_inventory, make_plan, summary

SITE = Path(__file__).resolve().parent / "site"


def remote_inventory(s3, bucket):
    """バケットの中身について、キーと MD5 の辞書を返す。"""
    ...  # 自分で書く


def sync(s3, bucket, folder, apply=False):
    """計画を作り、apply が True のときだけアップロードと削除を実行して、計画を返す。"""
    ...  # 自分で書く


def show(plan, apply):
    for key in plan["upload"]:
        print("アップロード：", key)
    for key in plan["delete"]:
        print("削除：", key)
    print(summary(plan))
    if not apply:
        print("（まだ何も変えていません。実行するには --apply を付けます）")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("使い方：python aws_sync.py バケット名 [--apply]")
    apply = "--apply" in sys.argv
    plan = sync(boto3.client("s3"), sys.argv[1], SITE, apply)
    show(plan, apply)
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""手元のフォルダを、Amazon S3 のバケットに同期するプログラム。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `remote_inventory(s3, bucket)` | バケットの中身について、キーと MD5 の辞書を返す。 |
    | `sync(s3, bucket, folder, apply=False)` | 計画を作り、`apply` が True のときだけアップロードと削除を実行して、計画を返す。 |

5. 下準備の関数`show`は、形のとおりに打ち込みます。

6. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `remote_inventory`：ページネーターは `s3.get_paginator("list_objects_v2").paginate(Bucket=bucket)` で作る。これを `for page in …` で回すと、1ページずつ取り出せる
- `remote_inventory`：`page.get("Contents", [])` の1つずつについて、キー（`"Key"`）と ETag（`"ETag"`）を辞書に入れる。ETag は「`"`」で囲まれた文字列なので、`strip('"')` で外す
- `sync`：計画は `make_plan(local_inventory(folder), remote_inventory(s3, bucket))` で作る
- `sync`：`plan["upload"]` のキーは、`s3.upload_file(ファイルのパス, bucket, キー)` でアップロードする
- `sync`：`plan["delete"]` のキーは、`s3.delete_object(Bucket=bucket, Key=キー)` で削除する
<!-- /design -->

### Google Cloudを選んだ人：`gcp_sync.py`

**作るファイル：** `09-cloud/04-cli-sdk/gcp_sync.py`（作業フォルダ`1-workspace`の中）

```bash
cd ~/ultimate-it-hands-on/1-workspace
touch 09-cloud/04-cli-sdk/gcp_sync.py
```

`storage.Client().bucket(名前)`で作る**バケットのオブジェクト**が、Cloud StorageのAPIを呼ぶ窓口です。`list_blobs()`は、ページが分かれていても、続きを自動で取ってきます。

<!-- design:09-cloud/04-cli-sdk/gcp_sync.py -->
**`09-cloud/04-cli-sdk/gcp_sync.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="09-cloud/04-cli-sdk/gcp_sync.py（ファイル全体の形）"
"""手元のフォルダを、Google Cloud Storage のバケットに同期するプログラム。"""
import base64
import sys
from pathlib import Path

from google.cloud import storage

from sync_plan import local_inventory, make_plan, summary

SITE = Path(__file__).resolve().parent / "site"


def to_hex(md5_base64):
    """Cloud Storage の MD5（Base64 の文字列）を、16進数の文字列に直す。"""
    return base64.b64decode(md5_base64).hex()


def remote_inventory(bucket):
    """バケットの中身について、キーと MD5 の辞書を返す。"""
    ...  # 自分で書く


def sync(bucket, folder, apply=False):
    """計画を作り、apply が True のときだけアップロードと削除を実行して、計画を返す。"""
    ...  # 自分で書く


def show(plan, apply):
    for key in plan["upload"]:
        print("アップロード：", key)
    for key in plan["delete"]:
        print("削除：", key)
    print(summary(plan))
    if not apply:
        print("（まだ何も変えていません。実行するには --apply を付けます）")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("使い方：python gcp_sync.py バケット名 [--apply]")
    apply = "--apply" in sys.argv
    bucket = storage.Client().bucket(sys.argv[1])
    plan = sync(bucket, SITE, apply)
    show(plan, apply)
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""手元のフォルダを、Google Cloud Storage のバケットに同期するプログラム。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. 下準備の関数`to_hex`は、形のとおりに打ち込みます。

5. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `remote_inventory(bucket)` | バケットの中身について、キーと MD5 の辞書を返す。 |
    | `sync(bucket, folder, apply=False)` | 計画を作り、`apply` が True のときだけアップロードと削除を実行して、計画を返す。 |

6. 下準備の関数`show`は、形のとおりに打ち込みます。

7. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `remote_inventory`：`bucket.list_blobs()` の1つずつ（`blob`）について、`blob.name` をキー、`to_hex(blob.md5_hash)` を値として辞書に入れる
- `sync`：計画は `make_plan(local_inventory(folder), remote_inventory(bucket))` で作る
- `sync`：`plan["upload"]` のキーは、`bucket.blob(キー).upload_from_filename(ファイルのパス)` でアップロードする
- `sync`：`plan["delete"]` のキーは、`bucket.blob(キー).delete()` で削除する
<!-- /design -->

### 動作確認と、本物のバケットとの同期

`check.py`は、クラウドにはつながず、SDKの代わりの「まね」を使ってプログラムを確かめます。料金はかかりません。

```bash
cd ~/ultimate-it-hands-on/1-workspace
python check.py B01-CLOUD-004-H3
```

合格したら、本物のバケットと同期します。下のコマンドは、AWSの場合です。Google Cloudの場合は、`aws_sync.py`を`gcp_sync.py`に変えます。

```bash
python 09-cloud/04-cli-sdk/aws_sync.py "$BUCKET"
python 09-cloud/04-cli-sdk/aws_sync.py "$BUCKET" --apply
python 09-cloud/04-cli-sdk/aws_sync.py "$BUCKET"
```

1回目は計画を表示するだけです（**ドライラン**）。H1で`index.html`を置いたので、残りの2つだけをアップロードする計画になります。

```text
アップロード： about.html
アップロード： css/style.css
アップロード 2 件、削除 0 件、変更なし 1 件
（まだ何も変えていません。実行するには --apply を付けます）
```

2回目に`--apply`を付けると、実際にアップロードします。3回目は、もう違いがないので、何も送りません。

```text
アップロード 0 件、削除 0 件、変更なし 3 件
（まだ何も変えていません。実行するには --apply を付けます）
```

続けて、次の2つを試しましょう。

1. VS Codeで`site/about.html`の文章を少し変えてから、もう一度同期する。`about.html`だけがアップロードの計画に入るはずです。
2. CLIで、バケットに余計なファイルを置いてから、もう一度同期する。`extra.html`が削除の計画に入るはずです。

    ```bash
    aws s3 cp 09-cloud/04-cli-sdk/downloaded.html "s3://$BUCKET/extra.html"            # AWS
    gcloud storage cp 09-cloud/04-cli-sdk/downloaded.html "gs://$BUCKET/extra.html"    # Google Cloud
    ```

上の出力は、制作時に、手元で動くクラウドのまね（エミュレーター）を相手に確かめたものです。本物のクラウドでも同じになるはずですが、未検証です。

**確認：** `check.py`で3/3になり、本物のバケットとの同期で、2回目以降に「アップロード 0 件、削除 0 件」になれば成功です。

!!! question "考えてみよう　`B01-CLOUD-004-Q2`"

    S3に、大きなファイルを分けてアップロードすると、ETagがMD5と違う値になります。そのファイルについて、`aws_sync.py`はどう動くでしょうか。

    困ることと、その直し方を考えてみましょう。

!!! question "考えてみよう　`B01-CLOUD-004-Q3`"

    このプログラムは、`--apply`を付けない限り、何も変えないように作りました。逆に「付けなければ実行する」作りにすると、どんな事故が起きそうでしょうか。

## 片付けよう　`B01-CLOUD-004-H4`

使い終わったら、作ったものを**すべて**消します。次のレッスン（CLOUD-005）にすぐ進む場合も、バケットは消しておきます。

=== "AWS"

    ```bash
    aws s3 rm "s3://$BUCKET" --recursive
    aws s3 rb "s3://$BUCKET"
    aws s3 ls
    ```

    `rm --recursive`で中身をすべて消し、`rb`（remove bucket）でバケットを消します。最後の`aws s3 ls`は、自分のバケットの一覧です。作ったバケットが表示されなければ成功です。

    CLOUD-005に進まない場合は、ログアウトして、一時的な認証情報を消します。

    ```bash
    aws logout
    ```

=== "Google Cloud"

    ```bash
    gcloud storage rm --recursive "gs://$BUCKET"
    gcloud storage ls
    ```

    `rm --recursive`で、バケットを中身ごと消します。最後の`gcloud storage ls`は、プロジェクトのバケットの一覧です。作ったバケットが表示されなければ成功です。

    CLOUD-005に進まない場合は、SDK用の認証情報を消し、プロジェクトも削除します。

    ```bash title="一般形"
    gcloud auth application-default revoke   # SDK用の認証情報を消す
    gcloud projects delete プロジェクトID      # プロジェクトを、中身ごと削除する
    ```

    ```bash
    gcloud auth application-default revoke
    gcloud projects delete 作ったプロジェクトのID
    ```

手元にダウンロードしたファイルも消します。

```bash
rm ~/ultimate-it-hands-on/1-workspace/09-cloud/04-cli-sdk/downloaded.html
```

**確認：** バケットの一覧から消えていれば成功です。当日と数日後に、請求の画面で、予想外の費用がかかっていないか確かめます。

## Claudeと答え合わせしよう

```text
B01-CLOUD-004-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - 管理画面もCLIもSDKも、裏では同じAPIを呼んでいる
    - アクセスキーをファイルに書かず、ブラウザでログインして得る、一時的な認証情報を使う
    - 変更する前に、ドライランで計画を確かめる
    - 作ったものは、使い終わったらすぐ全部消し、請求を確かめる

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `aws: command not found`・`gcloud: command not found` | インストール後に、ターミナルを開き直したか |
| `aws login`がないと言われる | `aws --version`が2.32.0以上か。古ければ、STEP 1の手順で入れ直す |
| バケットを作るときに「名前が使われている」というエラー | バケットの名前は世界中で1つだけ。自分だけの文字列に変える |
| SDKで「認証情報が見つからない」というエラー | AWSは`aws login`をしたか（12時間で切れる）。Google Cloudは`gcloud auth application-default login`をしたか |
| boto3で、CRTが必要というエラー | `pip install -r requirements-aws.txt`を、リポジトリの仮想環境で実行したか |
| 同期のたびに、すべてのファイルがアップロードの計画に入る | ETag・MD5の変換（`strip('"')`・16進数への変換）を忘れていないか |

!!! next "次のレッスン"

    次の「[発展：サーバーレスでAPIを公開しよう](05-serverless.md)」では、同じクラウドで、自分で書いたプログラムをインターネットに公開します。
