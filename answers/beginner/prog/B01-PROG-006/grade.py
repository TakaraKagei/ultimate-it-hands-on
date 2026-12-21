# 点数から評価を返す関数（このファイルは変更しないこと）


def grade(score):
    """0〜100 の点数を受け取り、評価（A/B/C/D）を返す。

    80以上: A、70以上: B、60以上: C、それ以外: D
    0〜100 以外の点数は ValueError を起こす。
    """
    if score < 0 or score > 100:
        raise ValueError("点数は0〜100にしてください")
    if score >= 80:
        return "A"
    if score >= 70:
        return "B"
    if score >= 60:
        return "C"
    return "D"
