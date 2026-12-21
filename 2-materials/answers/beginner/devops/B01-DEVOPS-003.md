---
lesson: B01-DEVOPS-003
checked: 2026-12-21
---

# B01-DEVOPS-003 模範解答・答え合わせ観点

## B01-DEVOPS-003-R1

### 模範解答

1. AWSの、東京リージョン（`ap-northeast-1`）に、オブジェクトストレージ（S3バケット、写真の保存用）と、仮想サーバー（EC2、APIサーバー用、`t3.micro`という小さい種類）を作ろうとしている
2. S3バケットを、インターネットに公開しないための設定。公開アクセスを4つの観点でブロックしている。共有責任モデルでは、データの公開設定は利用者の責任なので、それをコードで明示して、うっかり公開されるのを防いでいる
3. バケットの名前が`shop-app-photos-example`に、サーバーの名前（タグ）が`shop-app-api`に変わる。同じ設定ファイルで、名前だけ違う構成を作れる
4. 開発環境（development）用のリソースであることを示す目印（タグ）。テスト環境や本番環境のリソースと区別できる

### 必ず押さえる観点

- `provider`・`resource`・`variable`の役割を読み取れている
- 公開アクセスのブロックと共有責任モデルを結び付けている

### よくある誤解

- `resource "aws_s3_bucket" "photos"`の`photos`をバケットの名前だと考える → 「実際のバケットの名前は、どの行で決まっている？」と聞く（`photos`はTerraformの中での呼び名）

### 理解を深める追加質問

- テスト環境と本番環境を、同じ設定ファイルから作るには、どこを変数にするとよさそう？

## B01-DEVOPS-003-H1

### 確認ポイント

- （任意課題）`fmt -diff`で整形の差分を見た
- `init` → `validate` → `plan` → `apply` → `destroy`の流れを体験し、`hello.txt`ができて消えることを確かめた
- この練習ではクラウドのリソースは作られないことを理解している

## B01-DEVOPS-003-Q1

### 模範解答

`plan`で、何が作られ・変更され・削除されるかを、実行する前に確かめるため。`plan`を見ずに`apply`すると、意図しない変更に気づけない。たとえば、名前を1文字変えただけで、既存のサーバーやバケットが「削除して作り直し」になり、データが消えることがある。また、思ったより多く・大きなリソースが作られて、高額な料金がかかる危険もある。

### 必ず押さえる観点

- `plan`は実行前の確認（何が変わるか）
- 意図しない削除・作り直しや、費用の危険

### よくある誤解

- 「`plan`は練習用で、本番では不要」 → 「`apply`した後に間違いに気づいたら、元に戻せる？」と聞く

### 理解を深める追加質問

- チームで、`plan`の結果をレビューしてから`apply`するには、どんな流れにするとよい？（PRに`plan`の結果を表示する）

## B01-DEVOPS-003-H2

### 模範解答

```python
def plan(desired, current):
    actions = []
    for name in sorted(set(desired) | set(current)):
        if name not in current:
            actions.append(("+", name))
        elif name not in desired:
            actions.append(("-", name))
        elif desired[name] != current[name]:
            actions.append(("~", name))
    return actions


def apply(desired, current, actions):
    state = dict(current)
    for sign, name in actions:
        if sign == "-":
            del state[name]
        else:
            state[name] = desired[name]
    return state
```

### 確認ポイント

- `check.py`で3/3になった
- `set(desired) | set(current)`で、両方の名前をもれなく調べている
- `apply`で`dict(current)`のコピーを作り、元の辞書を変えていない
- 2回目の`plan`が空になる理由（冪等性）を説明できる

### よくある誤解

- 「applyは、書いたものを毎回すべて作り直す」 → 計画で「違うものだけ」を選んでいることを、演習の出力で確かめさせる

### 理解を深める追加質問

- `state.json`を消してから`plan`すると、どうなる？本物のTerraformで状態ファイルをなくすと、何が困る？

## B01-DEVOPS-003-Q2

### 模範解答

今の状態の`database`が`small`、あるべき姿が`large`なので、`~ database`（変える）と表示され、`apply`すると`large`に戻される。手作業の変更は、コードにも履歴にも残らず、次の`apply`で知らないうちに元に戻されたり、ほかの人が気付かなかったりする。変更はすべてコードに書き、PRでレビューしてから`apply`する、と決めておくと、誰がいつ何を変えたかがGitに残る。

### 必ず押さえる観点

- コードと実際の状態のずれ（ドリフト）が、計画に表れる
- 変更の記録とレビューを、Gitに一本化するため

### よくある誤解

- 「手で直したほうが速いので問題ない」 → 次の`apply`で何が起きるかを、演習のプログラムで試させる

### 理解を深める追加質問

- `terraform plan`を、GitHub ActionsのPRで自動実行すると、レビューにどう役立つ？
