"""B01-AIML-001-H1 のチェック内容。"""

import csv
import importlib.util
import os
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
HERE = TARGET


def load_module():
    spec = importlib.util.spec_from_file_location("fruit", TARGET / "fruit.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rows(name):
    with open(HERE / "data" / f"{name}.csv", encoding="utf-8", newline="") as f:
        return [(int(r["weight_g"]), float(r["length_cm"]), r["label"]) for r in csv.DictReader(f)]


def test_1():
    """ルールで当てる"""
    m = load_module()
    test = rows("test")
    correct = sum(m.rule_predict(w, l) == y for w, l, y in test)
    assert correct / len(test) >= 0.6, f"ルールの正解率が {correct}/{len(test)} です。train.csv をよく見て、0.6 以上を目指そう"


def test_2():
    """距離を測る"""
    m = load_module()
    assert m.distance((0, 0), (3, 4)) == 5, "distance((0, 0), (3, 4)) は 5 になるはず（3・4・5の直角三角形）"
    assert m.distance((100, 6.0), (100, 6.0)) == 0, "同じ果物どうしの距離は 0"


def test_3():
    """いちばん近い果物を探す"""
    m = load_module()
    train = [(100, 6.0, "みかん"), (300, 9.0, "りんご"), (170, 19.0, "バナナ")]
    assert m.predict(train, 110, 6.5) == "みかん", "110g・6.5cm にいちばん近いのは みかん のはず"
    assert m.predict(train, 160, 18.0) == "バナナ", "160g・18.0cm にいちばん近いのは バナナ のはず"


def test_4():
    """正解率を計算する"""
    m = load_module()
    data = [(1, 1.0, "A"), (2, 2.0, "B"), (3, 3.0, "A"), (4, 4.0, "B")]
    assert m.accuracy(lambda w, l: "A", data) == 0.5, "4件中2件当たれば 0.5"
    train, test = rows("train"), rows("test")
    learned = lambda w, l: m.predict(train, w, l)  # noqa: E731
    assert m.accuracy(learned, train) == 1.0, "学習用のデータで測ると、最近傍法は 1.0 になるはず"
    assert m.accuracy(learned, test) == 0.7, "テスト用のデータでの正解率は 0.7 になるはず"
