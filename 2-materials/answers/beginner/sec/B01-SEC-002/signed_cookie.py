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
    return hmac.new(SECRET, value.encode("utf-8"), hashlib.sha256).hexdigest()


def make_cookie(user):
    """「ユーザー名.署名」の形の Cookie を作る。"""
    return f"{user}.{sign(user)}"


def read_cookie(cookie):
    """Cookie が正しければユーザー名を、書き換えられていれば None を返す。"""
    user, _, signature = cookie.rpartition(".")
    # TODO 2: sign(user) と signature が同じなら user を、違えば None を返そう。
    #         比べるときは == ではなく hmac.compare_digest を使う（比べる時間から、正解を推測されないため）
    if hmac.compare_digest(sign(user), signature):
        return user
    return None


if __name__ == "__main__":
    cookie = make_cookie("yamada")
    print("サーバーが渡した Cookie：", cookie)
    print("そのまま送り返す　→", read_cookie(cookie))
    forged = cookie.replace("yamada", "admin", 1)
    print("admin に書き換える →", read_cookie(forged))
