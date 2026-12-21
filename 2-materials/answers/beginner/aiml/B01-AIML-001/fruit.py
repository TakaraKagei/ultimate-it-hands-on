"""果物の重さと長さから、種類を当てるプログラム。

2つのやり方を比べる：
    1. ルールで当てる：人が if 文で決まりを書く
    2. データから学ぶ：学習用のデータの中から、いちばん似ている果物を探す（最近傍法）
"""

import csv
import math
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def load(name):
    """CSVを読み、(重さ, 長さ, 正解の種類) のリストを返す。"""
    with open(DATA / f"{name}.csv", encoding="utf-8", newline="") as f:
        return [(int(r["weight_g"]), float(r["length_cm"]), r["label"]) for r in csv.DictReader(f)]


def rule_predict(weight, length):
    """人が考えたルールで、果物の種類を返す。"""
    # TODO 1: train.csv を見て、if 文でルールを作ろう。
    #         "みかん" "りんご" "バナナ" "なし" のどれかを返す。
    #         テスト用のデータで、正解率 0.6 以上を目指そう。
    if length >= 14:
        return "バナナ"
    if weight < 170:
        return "みかん"
    if weight < 310:
        return "りんご"
    return "なし"


def distance(a, b):
    """2つの果物 (重さ, 長さ) の「ちがい」を、まっすぐな距離で返す。"""
    # TODO 2: 重さの差の2乗と、長さの差の2乗を足して、math.sqrt で平方根をとろう
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)


def predict(train, weight, length):
    """学習用のデータ train の中で、いちばん近い果物の種類を返す（最近傍法）。"""
    # TODO 3: train の1件ずつについて distance を計算し、
    #         いちばん小さいものの種類（3番目の値）を返そう
    nearest = min(train, key=lambda row: distance((weight, length), (row[0], row[1])))
    return nearest[2]


def accuracy(predict_fn, rows):
    """rows の1件ずつを predict_fn(重さ, 長さ) で当てて、正解の割合（0〜1）を返す。"""
    # TODO 4: 当たった数を数えて、全体の数で割ろう
    correct = sum(1 for weight, length, label in rows if predict_fn(weight, length) == label)
    return correct / len(rows)


if __name__ == "__main__":
    train = load("train")
    test = load("test")
    print(f"学習用: {len(train)} 件、テスト用: {len(test)} 件")
    print()
    print("【1. ルールで当てる】")
    print(f"  テスト用の正解率: {accuracy(rule_predict, test):.2f}")
    print()
    print("【2. データから学ぶ（最近傍法）】")
    learned = lambda w, l: predict(train, w, l)  # noqa: E731
    print(f"  学習用の正解率  : {accuracy(learned, train):.2f}")
    print(f"  テスト用の正解率: {accuracy(learned, test):.2f}")
    print()
    print("【新しい果物を当てる（推論）】")
    for weight, length in [(120, 6.0), (180, 20.0), (300, 9.0)]:
        print(f"  {weight}g・{length}cm → ルール: {rule_predict(weight, length)}、学習: {predict(train, weight, length)}")
