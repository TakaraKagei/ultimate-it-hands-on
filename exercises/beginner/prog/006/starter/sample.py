# テストの例：関数が期待どおりに動くかを、コードで確かめる
def add(a, b):
    return a + b


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


test_add()
print("テストに合格しました")
