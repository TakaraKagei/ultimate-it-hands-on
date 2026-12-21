---
id: B01-DEVOPS-001
title: DevOpsとCI/CD
level: 初級
area: DevOps・CI/CD・IaC
required: true
time_min: 35
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
sources:
  - title: "GitHub Docs：GitHub Actions を理解する"
    url: "https://docs.github.com/ja/actions/about-github-actions/understanding-github-actions"
---

# DevOpsとCI/CD

## このページでできるようになること

- DevOpsの考え方を説明できる
- CI・CD・パイプラインを説明できる
- 開発・テスト・本番環境を分ける理由を説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `10-devops/01-cicd/ci.sh` | 自分で作る（`B01-DEVOPS-001-H2`） |
| `10-devops/01-cicd/app/` | テストされる小さなアプリ |

## まずイメージをつかもう

工場の生産ラインを思い浮かべてください。材料が入ると、組み立て → 検査 → 箱詰め → 出荷と、決まった順番で自動的に進みます。検査で不良品が見つかれば、出荷される前にラインが止まります。

ソフトウェアでも、コードの変更を、ビルド → テスト → 公開（デプロイ）と自動で進める流れを作ります。この流れを**パイプライン**と呼びます。

```mermaid
flowchart LR
  P["Push・PR"] --> B["ビルド<br>動く形にする"]
  B --> T["テスト<br>自動で確かめる"]
  T -- "合格" --> S["テスト環境へ<br>デプロイ"]
  S --> R["本番環境へ<br>デプロイ"]
  T -- "不合格" --> X["止めて知らせる"]
  subgraph CI["CI（継続的インテグレーション）"]
    B
    T
  end
  subgraph CD["CD（継続的デリバリー／デプロイ）"]
    S
    R
  end
```

## 仕組みを知ろう

### DevOps

昔は、作る人（開発：Development）と動かし続ける人（運用：Operations）が別々のチームで、「早く新しい機能を出したい開発」と「止めたくない運用」がぶつかりがちでした。

**DevOps**は、開発と運用が協力し、自動化を使って**小さな変更を速く、安全に、何度も**届けるという考え方です。

### CIとCD

| 用語 | 意味 |
|---|---|
| **CI**（継続的インテグレーション） | 変更をこまめに合流させ、そのたびに自動でビルドとテストをする |
| **CD**（継続的デリバリー／デプロイ） | テストに合格した変更を、いつでも（または自動で）公開できるようにする |

この教材のサイトも、`main`にマージされると、GitHub Actionsが自動でチェックして、サイトを公開しています（CI/CD）。

### 開発・テスト・本番環境

| 環境 | 使う人 | 目的 |
|---|---|---|
| 開発環境 | 開発者 | 作りながら試す（自分のパソコンなど） |
| テスト環境 | 開発者・確認する人 | 本番に近い環境で、最終確認する |
| 本番環境 | 利用者 | 実際のサービス。止めたり壊したりしてはいけない |

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>DevOps | 開発と運用が協力し、自動化で速く安全に届ける考え方 |
| <span class="term-star">★</span>CI | 変更のたびに、自動でビルドとテストをすること |
| <span class="term-star">★</span>CD | 合格した変更を、いつでも・自動で公開できるようにすること |
| <span class="term-star">★</span>パイプライン | ビルド・テスト・デプロイを順番に自動で進める流れ |
| <span class="term-star">★</span>ビルド（Build） | ソースコードを、動かせる形にすること |
| <span class="term-star">★</span>デプロイ（Deploy） | 作ったものを、サーバーなどに置いて使えるようにすること |
| <span class="term-star">★</span>開発・テスト・本番環境 | 作る場所 / 確かめる場所 / 利用者が使う場所 |
| ☆Artifact | ビルドでできた成果物（イメージやファイルなど） |

!!! question "考えてみよう　`B01-DEVOPS-001-Q1`"

    1か月分の変更をまとめて1回で公開するチームと、毎日小さな変更を公開するチームがあります。

    公開した後に不具合が見つかったとき、原因を探して直しやすいのは、どちらのチームでしょうか。理由も考えてください。

!!! question "考えてみよう　`B01-DEVOPS-001-Q2`"

    「本番環境で直接、新しい機能を試す」のは、なぜ危険なのでしょうか。テスト環境を用意する理由を説明してください。

## やってみよう　`B01-DEVOPS-001-H1`

この教材のリポジトリ（あなたのFork）で、CI/CDの設定を読んでみます。

1. VS Codeで`.github/workflows/site.yml`を開く。
2. 次の3つを探す。

| 探すもの | ヒント |
|---|---|
| いつ動くか | `on:`の下 |
| どんな確認をしているか | `check`ジョブの`name:` |
| どこで公開しているか | `deploy`ジョブ |

**確認：** 「PRとmainへのPushで動く」「教材の構造・演習・ビルド・文章をチェックしている」「GitHub Pagesに公開している」の3つが読み取れれば成功です。

## 自分のパソコンでCIを再現しよう　`B01-DEVOPS-001-H2`

CIがしていることは、「決められたチェックを順番に実行し、1つでも失敗したら止めて知らせる」ことです。これを小さなシェルスクリプトで再現してみます。

作るスクリプトは、次の流れで動きます。どこかで失敗すると、その先には進みません。

```mermaid
flowchart TD
  S["bash ci.sh"] --> A["1. 文法チェック<br>py_compile"]
  A -->|"成功"| B["2. テスト<br>pytest"]
  B -->|"成功"| C["3. 秘密情報チェック<br>grep API_KEY"]
  C -->|"見つからない"| OK["すべて合格<br>終了コード 0"]
  A -->|"失敗"| X["そこで止まる<br>終了コードは 0 以外"]
  B -->|"失敗"| X
  C -->|"見つかった：exit 1"| X
```

**作るファイル：** `10-devops/01-cicd/ci.sh`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 10-devops/01-cicd
touch 10-devops/01-cicd/ci.sh
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。

```bash title="10-devops/01-cicd/ci.sh"
#!/bin/bash
# 自分のパソコンで動かす、小さなCI（自動チェック）のスクリプト。
# 使い方：bash 10-devops/01-cicd/ci.sh

set -e   # どれかのコマンドが失敗したら、そこで止める

APP=10-devops/01-cicd/app

echo "1. Pythonの文法チェック"
python -m py_compile "$APP/calc.py"

echo "2. テスト"
# TODO: ここに、$APP のテストを pytest で実行するコマンドを1行書こう
#       ヒント：python -m pytest -q "$APP"

echo "3. 秘密情報が書かれていないかチェック"
if grep -rn --include="*.py" "API_KEY" "$APP"; then
  echo "❌ API_KEY という文字が見つかりました。秘密情報をコードに書いていませんか？"
  exit 1
fi

echo "✅ すべてのチェックに合格しました"
```

| 行 | 意味 |
|---|---|
| `set -e` | どれかのコマンドが失敗したら、そこでスクリプトを止める |
| `python -m py_compile` | Pythonの文法が正しいかだけを確かめる |
| `grep -rn --include="*.py" "API_KEY"` | `.py`ファイルに`API_KEY`という文字がないか探す |
| `exit 1` | 「失敗」としてスクリプトを終える |

### STEP 1：まず、そのまま実行する

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
bash 10-devops/01-cicd/ci.sh
echo $?
```

```text
1. Pythonの文法チェック
2. テスト
3. 秘密情報が書かれていないかチェック
✅ すべてのチェックに合格しました
0
```

`echo $?`は、直前のコマンドの**終了コード**を表示します。`0`は成功、`0`以外は失敗です。GitHub Actionsも、この終了コードで✅か❌かを決めています。

!!! question "考えてみよう　`B01-DEVOPS-001-Q3`"

    「2. テスト」はまだTODOのままで、テストは1つも実行されていません。それなのに「すべてのチェックに合格しました」と表示されました。このようなCIには、どんな危険があるでしょうか。

### STEP 2：テストを足して、わざと失敗させる

`ci.sh`のTODOの場所に、テストを実行する1行を書きます。

```bash
python -m pytest -q "$APP"
```

もう一度実行して、`3 passed`と表示されることを確かめます。次に、`10-devops/01-cicd/app/calc.py`の`return a + b`を、わざと`return a - b`に変えて実行します。

```bash
bash 10-devops/01-cicd/ci.sh
echo $?
```

```text
1. Pythonの文法チェック
2. テスト
F..                                                                      [100%]
…
FAILED 10-devops/01-cicd/app/test_calc.py::test_add - assert -1 == 5
1 failed, 2 passed in 0.01s
1
```

テストが失敗したところで止まり、「3.」は実行されず、終了コードは`1`になりました。確かめたら、元に戻します。

```bash
git restore 10-devops/01-cicd/app/calc.py
```

**確認：** テストの1行を足した`ci.sh`が、成功のときは`0`、テストが失敗したときは`1`を返すことを確かめられたら成功です。

## Claudeと答え合わせしよう

```text
B01-DEVOPS-001-Q3
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - DevOpsは、開発と運用が協力し、小さな変更を速く安全に届ける考え方
    - CIは自動でビルド・テスト、CDは合格したものを自動で公開
    - 本番環境を守るために、開発・テスト・本番の環境を分ける

!!! next "次のレベル"

    中級では、コンテナイメージをビルドしてレジストリに置き、自動でデプロイするパイプラインを作ります。
