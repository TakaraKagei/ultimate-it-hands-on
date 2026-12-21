# 線形探索：リストの先頭から順番に探す
def linear_search(items, target):
    steps = 0
    for item in items:
        steps = steps + 1
        if item == target:
            return steps
    return steps


numbers = list(range(1, 1001))  # 1 から 1000 までの数
print("1 を探す:", linear_search(numbers, 1), "回で見つかった")
print("1000 を探す:", linear_search(numbers, 1000), "回で見つかった")
