---
id: B01-SEC-002
title: 暗号化とハッシュ
level: 初級
area: セキュリティ
required: true
time_min: 70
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
| `11-sec/02-crypto/signed_cookie.py` | 自分で作る（`B01-SEC-002-H2`） |
| `11-sec/02-crypto/caesar.py` | 自分で作る（`B01-SEC-002-H3`） |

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

## 改ざんを見破る署名を作ろう　`B01-SEC-002-H2`

ハッシュの使い道は、パスワードだけではありません。**改ざんの検出**にも使います。

ログインしたユーザーの名前を、Cookie（06章）に`yamada`とだけ入れておくと、利用者はブラウザでそれを`admin`に書き換えられます。そこでサーバーは、自分だけが知っている**鍵**を混ぜて値のハッシュ（**署名**）を計算し、値と一緒に渡します。鍵を知らない利用者は、書き換えた値の正しい署名を作れません。この仕組みを**HMAC**と呼びます。

**作るファイル：** `11-sec/02-crypto/signed_cookie.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 11-sec/02-crypto
touch 11-sec/02-crypto/signed_cookie.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`や「ここを自分で書く」の部分は、説明を読んで自分で考えて書きます。

```python title="11-sec/02-crypto/signed_cookie.py"
"""改ざんを見破る「署名付きのCookie」を作るプログラム。

サーバーだけが知っている鍵（SECRET）で、値の「署名」を計算して、値と一緒に渡します。
利用者が値を書き換えても、鍵を知らないので、正しい署名は作れません。これを HMAC と呼びます。
"""
import hashlib
import hmac

SECRET = b"server-only-secret"   # 本物のサービスでは、環境変数などから読む（コードに書かない）


def sign(value):
    """値の署名（HMAC-SHA256 の16進数の文字列）を返す。"""
    # TODO 1: hmac.new(鍵, 値をバイト列にしたもの, hashlib.sha256).hexdigest() を返そう
    return ...


def make_cookie(user):
    """「ユーザー名.署名」の形の Cookie を作る。"""
    return f"{user}.{sign(user)}"


def read_cookie(cookie):
    """Cookie が正しければユーザー名を、書き換えられていれば None を返す。"""
    user, _, signature = cookie.rpartition(".")
    # TODO 2: sign(user) と signature が同じなら user を、違えば None を返そう。
    #         比べるときは == ではなく hmac.compare_digest を使う（比べる時間から、正解を推測されないため）
    ...


if __name__ == "__main__":
    cookie = make_cookie("yamada")
    print("サーバーが渡した Cookie：", cookie)
    print("そのまま送り返す　→", read_cookie(cookie))
    forged = cookie.replace("yamada", "admin", 1)
    print("admin に書き換える →", read_cookie(forged))
```

骨組みの`...`の部分を、自分で書きます。

- TODO 1：`hmac.new(鍵, 値のバイト列, hashlib.sha256).hexdigest()`で署名を作る
- TODO 2：計算し直した署名と、届いた署名を`hmac.compare_digest`で比べる

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-SEC-002-H2
python 11-sec/02-crypto/signed_cookie.py
```

```text
サーバーが渡した Cookie： yamada.a594644c4bcf5dc55cfc13e1154ef3884baf6e1069a1ddf07254e6aff120ca48
そのまま送り返す　→ yamada
admin に書き換える → None
```

**確認：** `check.py`で3/3になり、書き換えたCookieが`None`になれば成功です。

!!! question "考えてみよう　`B01-SEC-002-Q2`"

    署名付きのCookieでは、中身（`yamada`）は誰でも読めます。署名が守ってくれるのは何で、守ってくれないのは何でしょうか。Cookieにパスワードやクレジットカード番号を入れてはいけない理由も説明してください。

## 弱い暗号を破ってみよう　`B01-SEC-002-H3`

暗号の強さは、「鍵が何通りあるか」で大きく変わります。とても古い**シーザー暗号**は、アルファベットを決まった数（鍵）の分ずらすだけです。鍵は26通りしかないので、すべて試せば（**総当たり攻撃**）すぐに破れます。

自分で暗号を作り、自分で破ってみます。

**作るファイル：** `11-sec/02-crypto/caesar.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 11-sec/02-crypto
touch 11-sec/02-crypto/caesar.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`や「ここを自分で書く」の部分は、説明を読んで自分で考えて書きます。

```python title="11-sec/02-crypto/caesar.py"
"""シーザー暗号を作り、すべての鍵を試して破るプログラム。

シーザー暗号は、アルファベットを決まった数（鍵）だけずらす、とても古い暗号です。
鍵は 0〜25 の26通りしかないので、コンピューターなら一瞬で全部試せます（総当たり攻撃）。
"""
import string

LETTERS = string.ascii_lowercase   # "abcdefghijklmnopqrstuvwxyz"


def encrypt(text, key):
    """小文字のアルファベットだけを key 文字ずらす。それ以外の文字はそのまま。"""
    result = ""
    for ch in text:
        if ch in LETTERS:
            # TODO 1: ch の位置（LETTERS.index）に key を足し、26 で割った余りの位置の文字にしよう
            ...
        else:
            result += ch
    return result


def decrypt(text, key):
    """暗号を元に戻す。逆向きにずらせばよい。"""
    return encrypt(text, -key)


def brute_force(cipher, hint):
    """すべての鍵を試し、hint（元の文に入っているはずの単語）を含む (鍵, 文) を返す。"""
    for key in range(26):
        # TODO 2: decrypt(cipher, key) が hint を含んでいれば、(key, その文) を返そう
        ...
    return None


if __name__ == "__main__":
    secret = encrypt("meet me at the station at noon", 7)
    print("暗号文：", secret)
    print("総当たりの結果：", brute_force(secret, "station"))
```

骨組みの`...`の部分を、自分で書きます。

- TODO 1：文字の位置に鍵を足し、26で割った余りの位置の文字にする（`z`の次は`a`に戻る）
- TODO 2：0〜25のすべての鍵で戻してみて、ヒントの単語が入っている文を返す

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-SEC-002-H3
python 11-sec/02-crypto/caesar.py
```

```text
暗号文： tlla tl ha aol zahapvu ha uvvu
総当たりの結果： (7, 'meet me at the station at noon')
```

**確認：** `check.py`で3/3になり、鍵7が見つかれば成功です。

!!! question "考えてみよう　`B01-SEC-002-Q3`"

    今のHTTPS（03章）で使われるAESという暗号の鍵は、128ビット（2の128乗通り）以上です。1秒間に1兆通り試せるコンピューターでも、総当たりで破るのにどのくらいかかるか、Pythonで計算してみましょう（`2**128 / 10**12 / 60 / 60 / 24 / 365`年）。シーザー暗号との違いを、鍵の数で説明してください。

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
