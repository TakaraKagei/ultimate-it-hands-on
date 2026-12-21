"""ワークフローで自動テストする、小さな計算のモジュール。"""


def add(a, b):
    """a と b を足した数を返す。"""
    return a + b


def average(numbers):
    """数のリストの平均を返す。空のリストなら 0 を返す。"""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)
