"""パスワードを「総当たり」で当てるのに、どのくらい時間がかかるかを計算するプログラム。

総当たり攻撃：考えられるすべての組み合わせを、片っぱしから試す攻撃。
注意：1秒に試せる回数は、計算のための仮の値です。実際は、攻撃の方法や守りの仕組みで大きく変わります。
"""

GUESSES_PER_SECOND = 10_000_000_000   # 攻撃者が1秒に試せる回数（仮の値：100億回）


def combinations(charset_size, length):
    """使える文字の種類が charset_size 種類で、長さが length 文字のパスワードの組み合わせの数を返す。"""
    # TODO 1: 1文字ごとに charset_size 通りあり、それが length 文字ぶん続く。
    #         ヒント：べき乗は ** を使う（例：10 ** 4 は 10000）
    return charset_size ** length


def seconds_to_crack(charset_size, length):
    """すべての組み合わせを試し終わるのにかかる秒数を返す。"""
    # TODO 2: 組み合わせの数を、1秒に試せる回数 GUESSES_PER_SECOND で割ろう
    return combinations(charset_size, length) / GUESSES_PER_SECOND


def human_time(seconds):
    """秒数を、読みやすい単位の文字列にする（完成済み）。"""
    for unit, size in [("年", 365 * 24 * 3600), ("日", 24 * 3600), ("時間", 3600), ("分", 60)]:
        if seconds >= size:
            return f"{seconds / size:,.1f} {unit}"
    if seconds >= 1:
        return f"{seconds:.1f} 秒"
    return f"{seconds:.6f} 秒"


if __name__ == "__main__":
    patterns = [
        ("数字 4けた（暗証番号）", 10, 4),
        ("英小文字 8文字", 26, 8),
        ("英大文字・小文字・数字 8文字", 62, 8),
        ("英小文字 12文字", 26, 12),
        ("英大文字・小文字・数字 12文字", 62, 12),
    ]
    print(f"※ 1秒に {GUESSES_PER_SECOND:,} 回試せる、という仮定で計算しています\n")
    for name, size, length in patterns:
        print(name)
        print(f"  組み合わせ {combinations(size, length):.2e} 通り → すべて試すのに {human_time(seconds_to_crack(size, length))}")
