---
id: B01-DEVOPS-003
title: IaCとTerraformを読もう
level: 初級
area: DevOps・CI/CD・IaC
required: true
time_min: 25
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
| `10-devops/03-iac/read/` | 読む練習用のTerraformのファイル |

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

## やってみよう（任意）　`B01-DEVOPS-003-H1`

Terraformが入っている場合は、練習用の設定ファイルで流れを体験します。この練習は、**クラウドではなく、自分のパソコンにファイルを1つ作るだけ**です。費用はかかりません。

Terraformのインストールは、[公式の手順](https://developer.hashicorp.com/terraform/install)を見てください。

### STEP 1：書き方を整える

```bash
cd ~/ultimate-it-hands-on/10-devops/03-iac/practice
terraform fmt -diff
```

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

STEP 3の`destroy`まで実行していれば、`hello.txt`は消えています。`init`で作られた`.terraform`フォルダなどは、Gitで記録しない設定になっています。

??? history "背景"

    Terraformは、HashiCorp社が2014年に公開しました。2023年にライセンスが変更され、それをきっかけに、オープンソースのまま開発を続けるOpenTofuというプロジェクトも生まれました（ライセンスについては11章）。

!!! next "次のレベル"

    中級では、実際のクラウドにTerraformでリソースを作り、状態ファイル（state）を安全に管理する方法を学びます。
