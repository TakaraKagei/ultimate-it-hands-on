"""テストの点数を扱う、小さなプログラム（15章 AIDEV の練習用）。

このファイルには、わざと直していない問題がいくつかあります。
Claude Code に質問したり、レビューを頼んだりする練習に使います。
"""


def average(scores):
    """点数のリストの平均を返す。"""
    return sum(scores) / len(scores)


def top(scores, n):
    """点数の高い順に、上から n 個を返す。"""
    scores.sort(reverse=True)
    return scores[:n]


def grade(score):
    """点数から評価を返す。80点以上はA、60点以上はB、それより下はC。"""
    if score > 80:
        return "A"
    elif score >= 60:
        return "B"
    return "C"


if __name__ == "__main__":
    data = [72, 95, 58, 80]
    print("平均:", average(data))
    print("上位2つ:", top(data, 2))
    print("元のデータ:", data)
    print("80点の評価:", grade(80))
