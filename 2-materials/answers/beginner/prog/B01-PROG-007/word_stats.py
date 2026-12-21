"""英語の文章で、よく出てくる単語を数えるプログラム。"""

TEXT = """
The cat sat on the mat. The dog sat on the log.
A cat and a dog met on the road, and the cat ran!
"""


def split_words(text):
    """文章を、小文字の単語のリストにする。「.」「,」「!」「?」は取り除く。"""
    # TODO 1: text.lower() で小文字にし、記号を空白に置き換えてから、split() で分ける
    for mark in ".,!?":
        text = text.replace(mark, " ")
    return text.lower().split()


def count_words(words):
    """単語のリストから、{単語: 出てきた回数} の辞書を作る。"""
    # TODO 2: 空の辞書から始め、単語ごとに回数を1ずつ増やす（PROG-003 と同じ考え方）
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def top_words(counts, n):
    """回数の多い順に n 個の (単語, 回数) を返す。回数が同じなら、単語のアルファベット順。"""
    # TODO 3: sorted に key=lambda pair: (-pair[1], pair[0]) を渡すと、「回数の多い順、同じならアルファベット順」になる
    pairs = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    return pairs[:n]


if __name__ == "__main__":
    words = split_words(TEXT)
    print("単語の数：", len(words))
    for word, count in top_words(count_words(words), 3):
        print(f"{word:<5} {count}回")
