---
id: B01-DEVOPS-003
title: IaCとTerraformを読もう
level: 初級
area: DevOps・CI/CD・IaC
required: true
time_min: 65
cost: 無料
env: [ブラウザ, macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  terraform: "1.17"
  hashicorp/local: "2.9"
sources:
  - title: "HashiCorp：What is Terraform?"
    url: "https://developer.hashicorp.com/terraform/intro"
  - title: "Terraform Registry：aws_s3_bucket_public_access_block"
    url: "https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/s3_bucket_public_access_block"
  - title: "Terraform CLI：fmt"
    url: "https://developer.hashicorp.com/terraform/cli/commands/fmt"
---

# IaCとTerraformを読もう

## このページでできるようになること

- IaCが何のためにあるか説明できる
- Terraformの設定ファイルを読んで、何を作ろうとしているか説明できる
- （任意）`terraform fmt`・`validate`・`plan`・`apply`・`destroy`の流れを体験できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `10-devops/03-iac/mini_iac.py` | 自分で作る（`B01-DEVOPS-003-H2`） |
| `10-devops/03-iac/read/` | 読む練習用のTerraformのファイル |
| `10-devops/03-iac/desired.json` | 最初から置いてある。読む・実行する |
| `10-devops/03-iac/current.json` | 最初から置いてある。読む・実行する |

!!! mydiagram "今回の構成図"

    10章の最初に描いた自分の構成図（`10-devops/01-cicd/architecture.drawio`）を開いて、横に置こう。

    - 今回読むのは、図のTerraform（設定ファイルからリソースを作るところ）です
    - 図のTerraformからの矢印に、planとapplyの順番を書きこもう

## まずイメージをつかもう

家具を組み立てるとき、説明書があれば、誰が何回組み立てても同じものができます。説明書がなく、1人の記憶だけに頼っていると、2台目は少し違うものになるかもしれません。

クラウドの設定も、管理画面を手でクリックして作ると、何をどう設定したか残りません。**IaC**（Infrastructure as Code）は、インフラ（サーバーやネットワークなど）の構成を、コード（設定ファイル）で書いて管理する考え方です。

```mermaid
flowchart LR
  C["設定ファイル<br>main.tf"] -- "Gitで管理<br>レビュー" --> C
  C -- "terraform plan<br>何が変わるか確かめる" --> P["変更の計画"]
  P -- "terraform apply<br>実際に作る" --> R["クラウドのリソース"]
```

## 仕組みを知ろう

### IaCのよいところ

- 同じ構成を、何度でも正確に作れる（テスト環境と本番環境をそろえる）
- 設定をGitで管理でき、変更の履歴が残り、PRでレビューできる
- 手作業の間違いが減る

### Terraform

**Terraform**は、代表的なIaCの道具です。`.tf`ファイルに「どんなリソースを作りたいか」を書きます。

| ブロック | 意味 |
|---|---|
| `provider` | どのサービス（AWSなど）を使うか |
| `resource "種類" "名前"` | 作りたいもの（リソース） |
| `variable` | 外から変えられる値 |
| `output` | 作った後に表示する値 |

ブロックは、どれも次の形です。

```hcl title="一般形"
# コメント（# から後ろは、説明のメモ）
provider "サービス名" {
  引数の名前 = 値
}

variable "変数名" {
  type    = 型                 # string（文字）・number（数）など
  default = 値                 # 何も渡さなかったときの値
}

resource "種類" "名前" {
  引数の名前 = 値                       # 文字は " で囲む
  引数の名前 = "${var.変数名}-文字"     # ${ } の中に、変数などの値が入る
  引数の名前 = 種類.名前.属性           # ほかのリソースの値を使う
  引数の名前 = {                        # キーと値の組
    キー = 値
  }
}

output "名前" {
  value = 種類.名前.属性
}
```

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>IaC | インフラの構成をコードで書いて管理する考え方 |
| ☆Terraform | 代表的なIaCの道具 |
| ☆構成管理 | サーバーの中の設定（ソフトのインストールなど）を自動でそろえること |
| ☆Ansible | 代表的な構成管理の道具 |

## コードを読もう　`B01-DEVOPS-003-R1`

`10-devops/03-iac/read/main.tf`を開いて読みます。このファイルは読むためのもので、実行しません。

!!! question "読んで説明しよう　`B01-DEVOPS-003-R1`"

    1. このファイルは、どのクラウドの、どの地域（リージョン）に、何を作ろうとしているでしょうか。09章の「サービスの種類」の言葉で答えてください。
    2. `aws_s3_bucket_public_access_block`は、何のための設定でしょうか。09章の共有責任モデルと結び付けて説明してください。
    3. `var.app_name`を`"shop-app"`に変えると、何が変わるでしょうか。
    4. このファイルの中で、`Environment = "dev"`は何を表していると思いますか。

## planとapplyの仕組みを作ろう　`B01-DEVOPS-003-H2`

Terraformの中でしていることを、小さく再現します。IaCのツールは、次の3つを比べて計画を立てます。

| 比べるもの | 意味 | この演習のファイル |
|---|---|---|
| あるべき姿（desired） | コードに書いた、こうなってほしい状態 | `10-devops/03-iac/desired.json`（最初から置いてある） |
| 今の状態（current） | 実際に今ある状態 | `10-devops/03-iac/current.json`（最初から置いてある） |
| 計画（plan） | 足りないものは作る（`+`）、違うものは変える（`~`）、いらないものは消す（`-`） | プログラムが表示する |

まず、2つのJSONファイルをVS Codeで開き、違いを自分の目で探してから始めましょう。

最初から置いてある2つのファイルを比べると、計画は次のようになります。

```mermaid
flowchart LR
  subgraph D["あるべき姿 desired.json"]
    D1["database"]
    D2["photos"]
    D3["web-server（2台）"]
  end
  subgraph C["今の状態 current.json"]
    C1["database"]
    C2["old-batch"]
    C3["web-server（1台）"]
  end
  D1 ---|"同じ：何もしない"| C1
  D3 ---|"台数が違う"| C3
  D2 -->|"＋ 作る"| N["計画"]
  C2 -->|"－ 消す"| N
  D3 -->|"～ 変える"| N
```

### 設計で使う書き方を小さく試そう

**これから何をするか：** このあと`mini_iac.py`で、Terraformのような「インフラのコード化（IaC）」の道具を、小さく作ります。`desired.json`に「あるべき姿」を書いておき、今の状態と比べて、何を作り・変え・消すかを決めます。自分で書くのは、次の2つです。

- `plan(desired, current)`：あるべき姿と今の状態を比べ、計画のリストを名前の順に作る。計画は`("+", "photos")`（作る）・`("~", "web")`（変える）・`("-", "old")`（消す）の形
- `apply(desired, current, actions)`：計画どおりに今の状態を変えて、新しい状態を返す

最後の部分（完成済み）では、`--apply`を付けて動かしたときに、新しい状態を`state.json`に保存します。`plan`・`apply`と最後の部分で使う書き方を、対話モードで試しておきます。

| 順 | 試すこと | 設計のどこで使うか |
|---|---|---|
| 1 | 2つの辞書に出てくる名前を、全部集める | `plan`で、あるべき姿と今の状態の、どちらかに出てくる名前を、名前の順に1つずつ調べる |
| 2 | 辞書のコピーを作って、変える | `apply`で、元の`current`を変えずに、新しい状態を作る |
| 3 | 読みやすい形のJSONにする | 最後の部分で、新しい状態を`state.json`に保存する |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

#### 1. 2つの辞書に出てくる名前を、全部集める

**目的：** `plan`は、名前ごとに「あるべき姿にだけある → 作る」「今の状態にだけある → 消す」「両方にあって中身が違う → 変える」を決めます。そのためには、どちらかの辞書に出てくる名前を、もれなく全部調べる必要があります。

```python title="一般形"
set(辞書)       # 辞書のキーの集合
集合 | 集合     # 和集合（どちらかに入っているものを全部）
```

```pycon
>>> desired = {"web": "small", "photos": "bucket"}
>>> current = {"web": "large", "old": "batch"}
>>> set(desired) | set(current)
{'old', 'photos', 'web'}
>>> sorted(set(desired) | set(current))
['old', 'photos', 'web']
```

| 行 | すること |
|---|---|
| `desired = {…}`・`current = {…}` | あるべき姿と今の状態の例。`web`は両方にあって中身が違う、`photos`はあるべき姿にだけ、`old`は今の状態にだけある |
| `set(desired) \| set(current)` | 2つの辞書のキーを集合にして、和集合をとる。3つの名前が1つずつ集まる |
| `sorted(…)` | 名前の順に並べる。集合の表示の順番は実行するたびに変わることがあるので、計画の順番をそろえるために並べる |

この例なら、計画は`- old`・`+ photos`・`~ web`になります。

#### 2. 辞書のコピーを作って、変える

**目的：** `apply`は、計画どおりに状態を変えます。ただし、受け取った`current`そのものを変えると、呼んだ側の辞書まで変わってしまいます。そこで、コピーを作ってから変えます。消すときは、04章03で試した`del`を使います。

```python title="一般形"
dict(辞書)       # 同じ中身の辞書を、もう1つ作る（コピー）
del 辞書[キー]   # そのキーと値の組を消す
```

```pycon
>>> state = dict(current)
>>> del state["old"]
>>> state
{'web': 'large'}
>>> current
{'web': 'large', 'old': 'batch'}
```

| 行 | すること |
|---|---|
| `state = dict(current)` | 今の状態のコピーを作る |
| `del state["old"]` | コピーから`old`を消す（計画の`- old`にあたる） |
| `state`と`current` | コピーからは消えたが、元の`current`は変わっていない |

#### 3. 読みやすい形のJSONにする

**目的：** 最後の部分では、新しい状態を`state.json`に保存します（Terraformの`terraform.tfstate`にあたるファイル）。あとで人が開いて読めるように、改行と字下げを入れたJSONにします。

```python title="一般形"
json.dumps(データ, indent=2)   # 改行と2文字の字下げを入れたJSONの文字列にする（json.dumps は06章03）
```

```pycon
>>> import json
>>> print(json.dumps({"web": "small"}, indent=2))
{
  "web": "small"
}
```

試し終わったら、`exit()`で対話モードを終わります。

### 書いてみよう

**作るファイル：** `10-devops/03-iac/mini_iac.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 10-devops/03-iac
touch 10-devops/03-iac/mini_iac.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:10-devops/03-iac/mini_iac.py -->
**`10-devops/03-iac/mini_iac.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="10-devops/03-iac/mini_iac.py（ファイル全体の形）"
"""Terraform の plan と apply の考え方を、小さく再現するプログラム。"""
import json
import sys
from pathlib import Path


def plan(desired, current):
    """計画を (記号, 名前) のリストで返す。名前の順に並べる。"""
    ...  # 自分で書く


def apply(desired, current, actions):
    """計画どおりに今の状態を変え、新しい状態を返す。"""
    ...  # 自分で書く


if __name__ == "__main__":
    folder = Path("10-devops/03-iac")
    desired = json.loads((folder / "desired.json").read_text(encoding="utf-8"))
    # 今の状態：一度 apply したら state.json（Terraform の terraform.tfstate にあたる）、まだなら current.json
    state_file = folder / "state.json"
    current_file = folder / "current.json"
    if state_file.exists():
        current_file = state_file
    current = json.loads(current_file.read_text(encoding="utf-8"))
    actions = plan(desired, current)
    print(f"今の状態：{current_file.name}")
    print("計画（plan）：")
    for sign, name in actions:
        print(f"  {sign} {name}")
    counts = {"+": 0, "~": 0, "-": 0}
    for sign, name in actions:
        counts[sign] += 1
    print(f"作る {counts['+']}、変える {counts['~']}、消す {counts['-']}")
    if "--apply" in sys.argv:
        new_state = apply(desired, current, actions)
        state_file.write_text(json.dumps(new_state, ensure_ascii=False, indent=2), encoding="utf-8")
        print("実行（apply）して、新しい状態を state.json に保存しました。")
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""Terraform の plan と apply の考え方を、小さく再現するプログラム。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `plan(desired, current)` | 計画を (記号, 名前) のリストで返す。名前の順に並べる。 |
    | `apply(desired, current, actions)` | 計画どおりに今の状態を変え、新しい状態を返す。 |

4. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `plan`：`desired` にだけあれば `"+"`（作る）、`current` にだけあれば `"-"`（消す）、両方にあって中身が違えば `"~"`（変える）。同じなら何もしない
- `apply`：`"+"` と `"~"` なら `state[name]` を `desired[name]` にし、`"-"` なら `state` から消す
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-DEVOPS-003-H2
python 10-devops/03-iac/mini_iac.py
python 10-devops/03-iac/mini_iac.py --apply
python 10-devops/03-iac/mini_iac.py
```

```text
今の状態：current.json
計画（plan）：
  - old-batch
  + photos
  ~ web-server
作る 1、変える 1、消す 1
（--apply を付けると）
実行（apply）して、新しい状態を state.json に保存しました。
（もう一度 plan すると）
今の状態：state.json
計画（plan）：
作る 0、変える 0、消す 0
```

実行した後の状態は、`state.json`に保存されます。Terraformも、同じように今の状態を`terraform.tfstate`というファイルに保存しています。もう一度実行すると計画が空になるのは、「あるべき姿」と「今」が同じになったからです。何度実行しても同じ結果になる性質を、**冪等性**（べきとうせい）と呼びます。

**確認：** `check.py`で3/3になり、2回目の`plan`が「作る 0、変える 0、消す 0」になれば成功です。やり直すときは、`state.json`を消します。

!!! question "考えてみよう　`B01-DEVOPS-003-Q2`"

    誰かが、クラウドの管理画面から`database`の大きさを手で`small`に変えてしまいました。このあと`plan`を実行すると、どう表示されるでしょうか。IaCを使っているチームが「管理画面で手作業の変更をしない」と決めている理由を説明してください。

## やってみよう（任意）　`B01-DEVOPS-003-H1`

Terraformが入っている場合は、練習用の設定ファイルで流れを体験します。この練習は、**クラウドではなく、自分のパソコンにファイルを1つ作るだけ**です。費用はかかりません。

Terraformのインストールは、[公式の手順](https://developer.hashicorp.com/terraform/install)を見てください。

### STEP 1：書き方を整える

```bash title="一般形"
terraform fmt [-diff]   # 設定ファイルの書き方を整える（-diff は、直した所を差分で表示する）
terraform init          # 必要な部品（プロバイダー）をダウンロードして、準備する
terraform validate      # 設定ファイルの書き方が正しいかを確かめる
terraform plan          # 何を作る・変える・消すかの計画を表示する（まだ何もしない）
terraform apply         # 計画を表示し、yes と答えると実行する
terraform destroy       # 作ったものを、すべて削除する（yes と答えると実行）
```

```bash
cd ~/ultimate-it-hands-on/1-workspace/10-devops/03-iac/practice
terraform fmt -diff
```

`-diff`は、どこをどう整えたかを、差分で表示する指定です。

**確認：** インデントのずれた`variable "name"`の部分が、整えられた差分として表示されれば成功です。`fmt`は、ファイルの書き方を自動で整えます。

### STEP 2：準備と確認

```bash
terraform init
terraform validate
```

`init`は、必要な部品（プロバイダー）をダウンロードします。`validate`は、設定ファイルの書き方が正しいか確かめます。

**確認：** `Success! The configuration is valid.`と表示されれば成功です。

### STEP 3：計画・実行・削除

```bash
terraform plan
terraform apply
cat hello.txt
terraform destroy
```

`apply`と`destroy`では、確認のために`yes`と入力します。

**確認：** `plan`で`Plan: 1 to add`と表示され、`apply`の後に`hello.txt`ができ、`destroy`の後に消えていれば成功です。

!!! question "考えてみよう　`B01-DEVOPS-003-Q1`"

    `terraform apply`の前に`terraform plan`を実行するのはなぜでしょうか。もし`read/main.tf`のような本物のクラウドの設定で、`plan`を見ずに`apply`したら、どんな危険があるでしょうか。

## Claudeと答え合わせしよう

```text
B01-DEVOPS-003-R1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - IaCは、インフラの構成をコードで書いて、Gitで管理・レビューする考え方
    - Terraformは`plan`で変更を確かめてから、`apply`で作る
    - クラウドのリソースを作る`apply`は、費用がかかる。初級では読むだけにする

## 片付け

H2で作った`state.json`を消すと、最初の状態からやり直せます。

```bash
rm ~/ultimate-it-hands-on/1-workspace/10-devops/03-iac/state.json
```

STEP 3の`destroy`まで実行していれば、`hello.txt`は消えています。`init`で作られた`.terraform`フォルダなどは、Gitで記録しない設定になっています。

??? history "背景"

    Terraformは、HashiCorp社が2014年に公開しました。2023年にライセンスが変更され、それをきっかけに、オープンソースのまま開発を続けるOpenTofuというプロジェクトも生まれました（ライセンスについては11章）。

!!! next "次のレベル"

    中級では、実際のクラウドにTerraformでリソースを作り、状態ファイル（state）を安全に管理する方法を学びます。
