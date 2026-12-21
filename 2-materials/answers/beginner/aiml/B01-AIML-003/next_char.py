"""「次に来やすい文字」を予測して文章を作る、とても小さな言語モデル。

LLM（大規模言語モデル）は、ぼう大な文章から「次に来やすいトークン」を学びます。
このプログラムは、同じ考え方を、短い文章と「1文字＝1トークン」で体験するためのものです。
"""

import random
from collections import Counter
from pathlib import Path

CORPUS = Path(__file__).resolve().parent.parent / "data" / "corpus.txt"


def count_next(text):
    """文字ごとに、その次に来た文字の回数を数えて返す。

    例："あいあう" → {"あ": Counter({"い": 1, "う": 1}), "い": Counter({"あ": 1})}
    """
    counts = {}
    # TODO 1: text の i 文字目と i+1 文字目の組を順番に見て、
    #         counts[今の文字] の Counter に、次の文字を1回分足そう
    #         ヒント：counts.setdefault(今の文字, Counter())[次の文字] += 1
    for current, following in zip(text, text[1:]):
        counts.setdefault(current, Counter())[following] += 1
    return counts


def most_likely_next(counts, char):
    """char の次に、いちばん多く来た文字を返す。char が一度も出てこなかったら None。"""
    # TODO 2: counts に char がなければ None を返し、
    #         あれば Counter の most_common(1) で、いちばん多い文字を返そう
    if char not in counts:
        return None
    return counts[char].most_common(1)[0][0]


def generate(counts, start, length):
    """start の1文字から始めて、いちばん来やすい文字を length 文字つなげた文章を返す。"""
    text = start
    # TODO 3: length 回くり返し、最後の1文字の次に来やすい文字を most_likely_next で求めて、
    #         text の後ろにつなげよう。None が返ったら、そこで止める
    for _ in range(length):
        following = most_likely_next(counts, text[-1])
        if following is None:
            break
        text += following
    return text


def generate_random(counts, start, length, seed=None):
    """回数に応じた確率で、次の文字をくじ引きのように選んで文章を作る（完成済み）。"""
    rng = random.Random(seed)
    text = start
    for _ in range(length):
        options = counts.get(text[-1])
        if not options:
            break
        text += rng.choices(list(options), weights=list(options.values()))[0]
    return text


if __name__ == "__main__":
    text = CORPUS.read_text(encoding="utf-8")
    counts = count_next(text)
    print(f"学習した文章: {len(text)} 文字、出てきた文字の種類: {len(counts)} 種類")
    print("「デ」の次に来た文字:", counts["デ"].most_common(3))
    print()
    print("【いちばん来やすい文字をつなげる】")
    for start in ["デ", "プ", "機"]:
        print(" ", generate(counts, start, 20).replace("\n", "／"))
    print()
    print("【確率でくじ引きして選ぶ】")
    for seed in [1, 2, 3]:
        print(" ", generate_random(counts, "デ", 30, seed=seed).replace("\n", "／"))
