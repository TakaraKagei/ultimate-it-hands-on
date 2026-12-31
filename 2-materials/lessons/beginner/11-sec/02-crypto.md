---
id: B01-SEC-002
title: 暗号化とハッシュ
level: 初級
area: セキュリティ
required: true
time_min: 115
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

```python title="一般形"
import hashlib
hashlib.sha256(バイト列).hexdigest()   # SHA-256のハッシュを、16進数の文字列で返す
```

Pythonの対話モードで、ハッシュを計算します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

```pycon
>>> import hashlib
>>> hashlib.sha256("password123".encode()).hexdigest()
'ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f'
>>> hashlib.sha256("password123".encode()).hexdigest()
'ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f'
>>> hashlib.sha256("password124".encode()).hexdigest()
'33631376724e5d5480fa397dfcf03b66ad47b934ab495174d7058c38f2bb0087'
```

**確認：** 1つ目と2つ目は同じ、3つ目は1文字違うだけなのにまったく違う値になれば成功です。

!!! question "考えてみよう　`B01-SEC-002-Q1`"

    `password123`のハッシュ値は、誰が計算しても`ef92b778…`になります。

    もし、パスワードをソルトなしのハッシュで保存していたサービスからデータが漏れたら、攻撃者はどうやってパスワードを見つけようとするでしょうか。ソルトを付けると、なぜ防ぎやすくなるのでしょうか。

```bash title="一般形"
openssl s_client -connect ホスト名:ポート番号 -servername ホスト名   # TLSでつないで、相手の証明書を受け取る
openssl x509 -noout -subject -issuer -dates                         # 受け取った証明書の、持ち主・発行元・有効期間を表示する
コマンド 2>/dev/null                                                 # 途中の細かい表示（標準エラー）を捨てる
```

続けて、証明書を見てみます。対話モードを`exit()`で終えてから、実行します。

```bash
echo | openssl s_client -connect example.com:443 -servername example.com 2>/dev/null | openssl x509 -noout -subject -issuer -dates
```

長いコマンドですが、`|`で3つのコマンドをつないでいます。

| 部分 | すること |
|---|---|
| `echo \|` | 何も送らずに、接続をすぐ終わらせるための入力 |
| `openssl s_client -connect example.com:443 -servername example.com` | example.comの443番につながり、TLSを始める。`-servername`は、どのサイトの証明書がほしいかを伝える |
| `2>/dev/null` | 途中の細かい表示（標準エラー）を捨てる |
| `openssl x509 -noout -subject -issuer -dates` | 受け取った証明書から、持ち主（`-subject`）・発行した認証局（`-issuer`）・有効期間（`-dates`）だけを表示する。`-noout`は、証明書そのものは表示しない指定 |

**確認：** `subject`（誰の証明書か）、`issuer`（どの認証局が発行したか）、`notBefore`と`notAfter`（有効期間）が表示されれば成功です。表示は時期によって変わります。

```text
subject=CN=example.com
issuer=C=US, O=SSL Corporation, CN=Cloudflare TLS Issuing ECC CA 3
notBefore=Nov 24 23:48:34 2026 GMT
notAfter=Feb 22 23:53:08 2027 GMT
```

## 自分で書いてみよう　`B01-SEC-002-H1`

作る2つの関数は、登録のときとログインのときに、次のように使われます。

```mermaid
flowchart TD
  subgraph R["登録：hash_password"]
    P1["パスワード"] --> H1["pbkdf2_hmac"]
    S1["ランダムなソルト"] --> H1
    H1 --> D1["保存する<br>ソルト と ハッシュ"]
  end
  subgraph L["ログイン：verify_password"]
    P2["入力されたパスワード"] --> H2["pbkdf2_hmac"]
    D1 -->|"保存したソルト"| H2
    H2 --> Q{"保存したハッシュと同じ？"}
  end
```

### 設計で使う書き方を小さく試そう

`password.py`で使う書き方を、対話モードで試しておきます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

`os.urandom(バイト数)`は、でたらめなバイト列を作ります（毎回違います）。`バイト列.hex()`で16進数の文字列にし（09章04）、`bytes.fromhex(文字列)`で、16進数の文字列からバイト列に戻せます。ファイルやデータベースには、文字列の形で保存します。

```pycon
>>> import os
>>> salt = os.urandom(4)
>>> len(salt)
4
>>> bytes.fromhex("5d41402a")
b']A@*'
>>> bytes.fromhex("5d41402a").hex()
'5d41402a'
```

`salt`の中身は、実行するたびに変わります。

`hashlib.pbkdf2_hmac("sha256", パスワードのバイト列, ソルト, 回数)`は、ソルトを付けてSHA-256を何回もくり返し、パスワード用のハッシュを作ります。回数を多くするほど計算に時間がかかり、総当たりで調べられにくくなります。

```pycon
>>> import hashlib
>>> digest = hashlib.pbkdf2_hmac("sha256", "password123".encode("utf-8"), bytes.fromhex("00112233"), 1000)
>>> digest.hex()
'88680015ea92f0acc0440993d5d850de122810307dc22d057760bbf213df93b7'
```

`hmac.compare_digest(文字列, 文字列)`は、2つが同じなら`True`を返します。`==`と結果は同じですが、どこまで合っていても、比べる時間が同じになるように作られています。比べる時間の違いから、正解を1文字ずつ推測される攻撃を防げます。

```pycon
>>> import hmac
>>> hmac.compare_digest("abc", "abc")
True
>>> hmac.compare_digest("abc", "abd")
False
```

試し終わったら、`exit()`で対話モードを終わります。

### 書いてみよう

**作るファイル：** `11-sec/02-crypto/password.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 11-sec/02-crypto
touch 11-sec/02-crypto/password.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:11-sec/02-crypto/password.py -->
**`11-sec/02-crypto/password.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="11-sec/02-crypto/password.py（ファイル全体の形）"
"""パスワードを安全に保存するためのモジュール。"""

import hashlib
import hmac
import os

ITERATIONS = 600_000  # ハッシュを計算する回数（多いほど、総当たりに時間がかかる）


def hash_password(password, salt=None):
    """パスワードをハッシュにして、(ソルト, ハッシュ) を16進数の文字列で返す。"""
    ...  # 自分で書く


def verify_password(password, salt_hex, hash_hex):
    """入力されたパスワードが、保存してあるハッシュと一致すれば True を返す。"""
    ...  # 自分で書く


if __name__ == "__main__":
    salt_hex, hash_hex = hash_password("password123")
    print("ソルト:", salt_hex)
    print("ハッシュ:", hash_hex)
    print("正しいパスワード:", verify_password("password123", salt_hex, hash_hex))
    print("間違ったパスワード:", verify_password("password124", salt_hex, hash_hex))
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""パスワードを安全に保存するためのモジュール。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `hash_password(password, salt=None)` | パスワードをハッシュにして、(ソルト, ハッシュ) を16進数の文字列で返す。 `salt` を省略すると、新しいランダムなソルトを作る。 |
    | `verify_password(password, salt_hex, hash_hex)` | 入力されたパスワードが、保存してあるハッシュと一致すれば True を返す。 |

5. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `hash_password`：`salt` が None なら、`os.urandom(16)`（16バイトのランダムな値）を新しいソルトにする
- `hash_password`：`hashlib.pbkdf2_hmac("sha256", パスワードをバイト列にしたもの, salt, ITERATIONS)` で、ハッシュ `digest` を計算する。`salt.hex()` と `digest.hex()` の組を返す
- `verify_password`：`bytes.fromhex(salt_hex)` で、16進数の文字列のソルトをバイト列に戻す。同じソルトで `password` をハッシュにし直して、保存してある `hash_hex` と比べる（`hmac.compare_digest`）
<!-- /design -->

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

署名付きのCookieは、次のように改ざんを見破ります。

```mermaid
flowchart TD
  S["サーバー<br>make_cookie(yamada)"] -->|"yamada.署名"| B["ブラウザ"]
  B -->|"そのまま返す"| OK["read_cookie<br>sign(yamada) と署名が一致<br>→ yamada"]
  B -->|"admin.署名 に書き換え"| NG["read_cookie<br>sign(admin) と署名が違う<br>→ None"]
  K["サーバーだけが知っている鍵"] -.-> S
  K -.-> OK
  K -.-> NG
```

### 設計で使う書き方を小さく試そう

`signed_cookie.py`で使う書き方を、対話モードで試しておきます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

`hmac.new(鍵, バイト列, hashlib.sha256).hexdigest()`は、鍵を使って計算するハッシュ（HMAC）を、16進数の文字列で返します。同じ値でも、鍵が違えば、まったく違う値になります。

```pycon
>>> import hashlib
>>> import hmac
>>> hmac.new(b"key-1", "yamada".encode("utf-8"), hashlib.sha256).hexdigest()
'a9e2b4cfd2ec28829254f77f0e98c68e6fe881976af8a42d201bb99af916df47'
>>> hmac.new(b"key-2", "yamada".encode("utf-8"), hashlib.sha256).hexdigest()
'dce5d2cb3b23e617dd4c171c204daa9f04b2dbcdb4244548c760c3f6f35494a8'
```

`文字列.rpartition(区切り)`は、`partition`（03章04）と同じく3つに分けますが、区切りを**右（最後）から**探します。ユーザー名に`.`が入っていても、最後の`.`の後ろを署名として取り出せます。

```pycon
>>> "taro.yamada.abc123".partition(".")
('taro', '.', 'yamada.abc123')
>>> "taro.yamada.abc123".rpartition(".")
('taro.yamada', '.', 'abc123')
```

試し終わったら、`exit()`で対話モードを終わります。

### 書いてみよう

**作るファイル：** `11-sec/02-crypto/signed_cookie.py`（作業フォルダ`1-workspace`の中）

空のファイルを作ります。フォルダ`11-sec/02-crypto`は、このページの上のほうで作りました。まだない人（前の演習を飛ばした人など）は、先に`mkdir -p 11-sec/02-crypto`でフォルダを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
touch 11-sec/02-crypto/signed_cookie.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:11-sec/02-crypto/signed_cookie.py -->
**`11-sec/02-crypto/signed_cookie.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="11-sec/02-crypto/signed_cookie.py（ファイル全体の形）"
"""改ざんを見破る「署名付きのCookie」を作るプログラム。"""
import hashlib
import hmac

SECRET = b"server-only-secret"   # 本物のサービスでは、環境変数などから読む（コードに書かない）


def sign(value):
    """値の署名（HMAC-SHA256 の16進数の文字列）を返す。"""
    ...  # 自分で書く


def make_cookie(user):
    """「ユーザー名.署名」の形の Cookie を作る。"""
    return f"{user}.{sign(user)}"


def read_cookie(cookie):
    """Cookie が正しければユーザー名を、書き換えられていれば None を返す。"""
    ...  # 自分で書く


if __name__ == "__main__":
    cookie = make_cookie("yamada")
    print("サーバーが渡した Cookie：", cookie)
    print("そのまま送り返す　→", read_cookie(cookie))
    forged = cookie.replace("yamada", "admin", 1)
    print("admin に書き換える →", read_cookie(forged))
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""改ざんを見破る「署名付きのCookie」を作るプログラム。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `sign(value)` | 値の署名（HMAC-SHA256 の16進数の文字列）を返す。 |

5. 下準備の関数`make_cookie`は、形のとおりに打ち込みます。

6. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `read_cookie(cookie)` | Cookie が正しければユーザー名を、書き換えられていれば None を返す。 |

7. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `sign`：`hmac.new(鍵, 値をバイト列にしたもの, hashlib.sha256).hexdigest()` を返す
- `read_cookie`：まず、Cookie を最後の「.」で、ユーザー名と署名に分ける（`user, _, signature = cookie.rpartition(".")`）
- `read_cookie`：`sign(user)` と `signature` が同じなら `user` を、違えば None を返す。比べるときは `==` ではなく `hmac.compare_digest` を使う（比べる時間から、正解を推測されないため）
<!-- /design -->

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

`brute_force`は、鍵を0から順に試して、ヒントの単語が出てきたところで止まります。

```mermaid
flowchart TD
  C["暗号文<br>tlla tl ha aol …"] --> K0["鍵 0 で戻す<br>tlla tl …"]
  K0 -->|"station がない"| K1["鍵 1 で戻す<br>skkz sk …"]
  K1 -->|"station がない"| K["…"]
  K --> K7["鍵 7 で戻す<br>meet me at the station …"]
  K7 -->|"station がある"| F["(7, 元の文) を返す"]
```

**作るファイル：** `11-sec/02-crypto/caesar.py`（作業フォルダ`1-workspace`の中）

空のファイルを作ります。フォルダ`11-sec/02-crypto`は、このページの上のほうで作りました。まだない人（前の演習を飛ばした人など）は、先に`mkdir -p 11-sec/02-crypto`でフォルダを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
touch 11-sec/02-crypto/caesar.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:11-sec/02-crypto/caesar.py -->
**`11-sec/02-crypto/caesar.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="11-sec/02-crypto/caesar.py（ファイル全体の形）"
"""シーザー暗号を作り、すべての鍵を試して破るプログラム。"""
import string

LETTERS = string.ascii_lowercase   # "abcdefghijklmnopqrstuvwxyz"


def encrypt(text, key):
    """小文字のアルファベットだけを key 文字ずらす。それ以外の文字はそのまま。"""
    ...  # 自分で書く


def decrypt(text, key):
    """暗号を元に戻す。逆向きにずらせばよい。"""
    return encrypt(text, -key)


def brute_force(cipher, hint):
    """すべての鍵を試し、hint（元の文に入っているはずの単語）を含む (鍵, 文) を返す。"""
    ...  # 自分で書く


if __name__ == "__main__":
    secret = encrypt("meet me at the station at noon", 7)
    print("暗号文：", secret)
    print("総当たりの結果：", brute_force(secret, "station"))
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""シーザー暗号を作り、すべての鍵を試して破るプログラム。"""`
2. 使うモジュールを読み込みます：`import string`
3. 決まった値を、形のとおりに書きます。

4. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `encrypt(text, key)` | 小文字のアルファベットだけを `key` 文字ずらす。それ以外の文字はそのまま。 |

5. 下準備の関数`decrypt`は、形のとおりに打ち込みます。

6. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `brute_force(cipher, hint)` | すべての鍵を試し、`hint`（元の文に入っているはずの単語）を含む (鍵, 文) を返す。 |

7. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `encrypt`：`text` の1文字ずつ（`ch`）について、`LETTERS` にある文字なら、`ch` の位置（`LETTERS.index`）に `key` を足し、26 で割った余りの位置の文字にする。それ以外の文字（空白など）は、そのまま足す
- `brute_force`：鍵を0から25まで順に試す。`decrypt(cipher, key)` が `hint` を含んでいれば、`(key, その文)` を返す
<!-- /design -->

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

    今のHTTPS（03章）で使われるAESという暗号の鍵は、128ビット（2の128乗通り）以上です。1秒間に1兆通り試せるコンピュータでも、総当たりで破るのにどのくらいかかるか、Pythonで計算してみましょう（`2**128 / 10**12 / 60 / 60 / 24 / 365`年）。シーザー暗号との違いを、鍵の数で説明してください。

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
