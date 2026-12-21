# grade 関数のテストを書こう
# 実行：python -m pytest exercises/beginner/prog/006/starter/test_grade.py

import pytest

from grade import grade


def test_A():
    assert grade(95) == "A"


# TODO 1: 境目の点数（80, 79, 70, 60, 59）で、正しい評価が返るか確かめるテストを書こう
# ヒント：関数名は test_ で始める
def test_境目():
    ____


# TODO 2: 0〜100 以外（例：-1 や 101）で ValueError が起きることを確かめるテストを書こう
# ヒント：
#   with pytest.raises(ValueError):
#       grade(-1)
def test_範囲外():
    ____
