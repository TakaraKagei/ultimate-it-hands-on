# grade 関数のテストを書こう
# 実行：python -m pytest exercises/beginner/prog/006/starter/test_grade.py

import pytest

from grade import grade


def test_A():
    assert grade(95) == "A"


# TODO 1: 境目の点数（80, 79, 70, 60, 59）で、正しい評価が返るか確かめるテストを書こう
def test_境目():
    assert grade(80) == "A"
    assert grade(79) == "B"
    assert grade(70) == "B"
    assert grade(60) == "C"
    assert grade(59) == "D"


# TODO 2: 0〜100 以外（例：-1 や 101）で ValueError が起きることを確かめるテストを書こう
def test_範囲外():
    with pytest.raises(ValueError):
        grade(-1)
    with pytest.raises(ValueError):
        grade(101)
