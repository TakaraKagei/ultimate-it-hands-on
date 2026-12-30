"""10進数と2進数を、自分で変換するプログラム（bin() と int(…, 2) は使わない）。"""


def to_binary(n):
    """0以上の整数 n を、2進数の文字列にする。例：10 → "1010" """
    if n == 0:
        return "0"
    digits = ""
    while n > 0:
        # TODO 1: n を2で割った余り（0か1）を、digits の「左」に付け足す。
        #         そのあと n を2で割った商（// で求める）にする
        digits = str(n % 2) + digits
        n = n // 2
    return digits


def from_binary(text):
    """2進数の文字列を、10進数の整数にする。例："1010" → 10 """
    value = 0
    for ch in text:
        # TODO 2: 今までの value を2倍して（1けた左にずらして）、ch の数（0か1）を足す
        value = value * 2 + int(ch)
    return value


def add_8bit(a, b):
    """8ビット（0〜255）の箱で a + b を計算する。(結果, あふれたか) を返す。"""
    total = a + b
    # TODO 3: 8ビットに入るのは 0〜255。256以上なら、256で割った余りが残り、あふれたことになる
    return total % 256, total >= 256


if __name__ == "__main__":
    for n in [5, 10, 13, 255]:
        b = to_binary(n)
        print(f"{n:>3} → {b:>8} → {from_binary(b)}")
    print()
    for a, b in [(100, 50), (200, 100)]:
        result, overflow = add_8bit(a, b)
        if overflow:
            print(f"8ビットで {a} + {b} = {result}（あふれた！）")
        else:
            print(f"8ビットで {a} + {b} = {result}")
