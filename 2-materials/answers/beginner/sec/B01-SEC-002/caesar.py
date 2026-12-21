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
            result += LETTERS[(LETTERS.index(ch) + key) % 26]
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
        plain = decrypt(cipher, key)
        if hint in plain:
            return key, plain
    return None


if __name__ == "__main__":
    secret = encrypt("meet me at the station at noon", 7)
    print("暗号文：", secret)
    print("総当たりの結果：", brute_force(secret, "station"))
