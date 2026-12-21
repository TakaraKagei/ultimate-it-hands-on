# 二分探索：小さい順に並んだリストから、半分ずつ範囲をしぼって探す


def binary_search(items, target):
    """小さい順に並んだ items から target を探し、
    見つかったら (位置, 調べた回数) を、見つからなければ (-1, 調べた回数) を返す。
    """
    low = 0                 # 探す範囲の左端の位置
    high = len(items) - 1   # 探す範囲の右端の位置
    steps = 0

    while low <= high:
        steps = steps + 1
        mid = (low + high) // 2   # 範囲のまん中の位置
        if items[mid] == target:
            return mid, steps
        # TODO: まん中の値が target より小さければ、範囲を右半分に、
        #       大きければ左半分にしぼろう
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1, steps


if __name__ == "__main__":
    numbers = list(range(1, 1001))
    print("1000 を探す:", binary_search(numbers, 1000))
