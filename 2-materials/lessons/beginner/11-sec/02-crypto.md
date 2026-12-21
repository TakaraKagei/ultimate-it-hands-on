---
id: B01-SEC-002
title: 暗号化とハッシュ
level: 初級
area: セキュリティ
required: true
time_min: 35
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
sources:
  - title: "Python ドキュメント：hashlib"
    url: "https://docs.python.org/ja/3/library/hashlib.html"
  - title: "OWASP Cheat Sheet Series：Password Storage"
    url: "https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html"
---

# 暗号化とハッシュ

## このページでできるようになること

- 暗号化とハッシュの違いを説明できる
- パスワードを平文で保存してはいけない理由を説明できる
- ソルトを付けたハッシュで、パスワードを保存・確認できる
- 証明書の役割を説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `11-sec/02-crypto/password.py` | 自分で作る（`B01-SEC-002-H1`） |

## まずイメージをつかもう

| 仕組み | たとえ | 元に戻せる？ |
|---|---|---|
| **暗号化** | 鍵のかかる箱に入れる。鍵があれば取り出せる | 戻せる（**復号**） |
| **ハッシュ** | ミキサーでジュースにする。ジュースから元の果物には戻せない | 戻せない |

```mermaid
flowchart LR
  P1["こんにちは"] -- "暗号化（鍵）" --> E["x8#kQ2…"] -- "復号（鍵）" --> P2["こんにちは"]
  P3["password123"] -- "ハッシュ" --> H["ef92b778…"]
  H -. "戻せない" .-> P3
```

## 仕組みを知ろう

### 暗号化

鍵を使って、データを読めない形へ変えます。鍵を持つ人だけが、元のデータへ戻せます。03章のHTTPS（TLS）は、通信を暗号化しています。

### ハッシュ

データから、決まった長さの値（**ハッシュ値**）を計算します。

- 同じデータからは、いつも同じハッシュ値になる
- 1文字でも違えば、まったく違うハッシュ値になる
- ハッシュ値から、元のデータには戻せない

ファイルが壊れたり書き換えられたりしていないかの確認（完全性）や、パスワードの保存に使います。

### パスワードの保存

パスワードを**平文**（そのままの文字）で保存すると、データが漏れたときに、全員のパスワードがそのまま知られてしまいます。多くの人は同じパスワードを使い回すので、ほかのサービスまで乗っ取られます。

そこで、パスワードはハッシュにして保存し、ログインのときは、入力されたパスワードをハッシュにして比べます。さらに、次の2つの工夫をします。

| 工夫 | 理由 |
|---|---|
| **ソルト**：人ごとに違うランダムな値を足してからハッシュにする | 同じパスワードでも、人ごとに違うハッシュ値になる。よくあるパスワードのハッシュ値の一覧と照らし合わせる攻撃を防ぐ |
| 計算をわざと遅くする（PBKDF2など、何十万回もくり返す） | 総当たりで調べるのに、とても時間がかかるようにする |

### 証明書

HTTPSでは、接続先が本物のサーバーかを確かめるために、**証明書**を使います。証明書は、信頼できる機関（認証局）が「このドメインの持ち主はこの鍵を持っている」と保証したものです。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>暗号化 | 鍵を使って、データを読めない形にすること |
| <span class="term-star">★</span>ハッシュ（Hash） | データから決まった長さの値を計算すること。元に戻せない |
| <span class="term-star">★</span>証明書（Certificate） | 接続先が本物であることを、信頼できる機関が保証するもの |
| ☆復号 | 暗号化したデータを、鍵で元に戻すこと |
| ☆ソルト（Salt） | ハッシュにする前に足す、人ごとに違うランダムな値 |

## 動かしてみよう

Pythonの対話モードで、ハッシュを計算します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

```python
import hashlib
hashlib.sha256("password123".encode()).hexdigest()
hashlib.sha256("password123".encode()).hexdigest()
hashlib.sha256("password124".encode()).hexdigest()
```

**確認：** 1つ目と2つ目は同じ、3つ目は1文字違うだけなのにまったく違う値になれば成功です。

```text
'ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f'
'ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f'
'33631376724e5d5480fa397dfcf03b66ad47b934ab495174d7058c38f2bb0087'
```

!!! question "考えてみよう　`B01-SEC-002-Q1`"

    `password123`のハッシュ値は、誰が計算しても`ef92b778…`になります。

    もし、パスワードをソルトなしのハッシュで保存していたサービスからデータが漏れたら、攻撃者はどうやってパスワードを見つけようとするでしょうか。ソルトを付けると、なぜ防ぎやすくなるのでしょうか。

続けて、証明書を見てみます。対話モードを`exit()`で終えてから、実行します。

```bash
echo | openssl s_client -connect example.com:443 -servername example.com 2>/dev/null | openssl x509 -noout -subject -issuer -dates
```

**確認：** `subject`（誰の証明書か）、`issuer`（どの認証局が発行したか）、`notBefore`と`notAfter`（有効期間）が表示されれば成功です。表示は時期によって変わります。

```text
subject=CN=example.com
issuer=C=US, O=SSL Corporation, CN=Cloudflare TLS Issuing ECC CA 3
notBefore=Nov 24 23:48:34 2026 GMT
notAfter=Feb 22 23:53:08 2027 GMT
```

## 自分で書いてみよう　`B01-SEC-002-H1`

**作るファイル：** `11-sec/02-crypto/password.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 11-sec/02-crypto
touch 11-sec/02-crypto/password.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```python title="11-sec/02-crypto/password.py"
"""パスワードを安全に保存するためのモジュール。

パスワードそのもの（平文）は保存せず、ソルトを付けてハッシュにした値を保存する。
"""

import hashlib
import hmac
import os

ITERATIONS = 600_000  # ハッシュを計算する回数（多いほど、総当たりに時間がかかる）


def hash_password(password, salt=None):
    """パスワードをハッシュにして、(ソルト, ハッシュ) を16進数の文字列で返す。

    salt を省略すると、新しいランダムなソルトを作る。
    """
    if salt is None:
        salt = os.urandom(16)  # 16バイトのランダムな値

    # TODO 1: hashlib.pbkdf2_hmac を使って、パスワードのハッシュ digest を計算しよう
    # ヒント：hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS)
    ...

    return salt.hex(), digest.hex()


def verify_password(password, salt_hex, hash_hex):
    """入力されたパスワードが、保存してあるハッシュと一致すれば True を返す。"""
    salt = bytes.fromhex(salt_hex)

    # TODO 2: 同じソルトで password をハッシュにし直して、保存してある hash_hex と比べよう
    # ヒント：_, new_hash = hash_password(password, salt)
    #         比べるときは hmac.compare_digest(new_hash, hash_hex) を使う
    ...


if __name__ == "__main__":
    salt_hex, hash_hex = hash_password("password123")
    print("ソルト:", salt_hex)
    print("ハッシュ:", hash_hex)
    print("正しいパスワード:", verify_password("password123", salt_hex, hash_hex))
    print("間違ったパスワード:", verify_password("password124", salt_hex, hash_hex))
```

`...`を自分で書いて、パスワードを安全に保存・確認する関数を完成させます。

- TODO 1：`hashlib.pbkdf2_hmac`で、ソルト付きのハッシュを計算する
- TODO 2：同じソルトでハッシュにし直して、保存したハッシュと比べる

```bash
python check.py B01-SEC-002-H1
```

## 結果を確認しよう

```text
✅ 1 平文を保存しない
✅ 2 PBKDF2でハッシュにしている
✅ 3 ソルトが違えばハッシュも違う
✅ 4 パスワードを確かめられる

合格：4/4。Claudeと答え合わせをしてみよう。
```

!!! info "実際の開発では"

    パスワードの保存は、自分で作らず、実績のあるライブラリやサービスの仕組みを使うのが基本です。この演習は、仕組みを理解するためのものです。

## Claudeと答え合わせしよう

```text
B01-SEC-002-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - 暗号化は鍵で元に戻せる、ハッシュは元に戻せない
    - パスワードは平文で保存しない。ソルトを付け、遅いハッシュで保存する
    - 証明書で、接続先が本物かを確かめる

!!! next "次のレベル"

    中級では、公開鍵暗号の仕組みや、SSHの鍵の使い方を学びます。
