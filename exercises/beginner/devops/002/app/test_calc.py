"""calc.py のテスト。GitHub Actions のワークフローから自動で実行する。"""

from calc import add, average


def test_add():
    assert add(2, 3) == 5


def test_average():
    assert average([60, 80, 100]) == 80


def test_average_empty():
    assert average([]) == 0
