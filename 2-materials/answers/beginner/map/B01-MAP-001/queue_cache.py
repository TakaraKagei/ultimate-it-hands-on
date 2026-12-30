"""地図に出てきた「キュー」と「キャッシュ」を、小さく作って確かめるプログラム。

キュー　　：届いた仕事を順番にためておき、処理する側が自分のペースで取り出す（先に入れたものが先に出る）
キャッシュ：一度計算した結果を覚えておき、同じ質問にはすぐ答える。入りきらなければ、いちばん長く使っていないものを捨てる（LRU）
"""
from collections import OrderedDict, deque


class Queue:
    def __init__(self):
        self.items = deque()          # 両端から速く出し入れできるリスト

    def put(self, item):
        """いちばん後ろに入れる。"""
        # TODO 1: items の右端（後ろ）に足そう（append）
        self.items.append(item)

    def get(self):
        """いちばん先に入れたものを取り出す。空なら None。"""
        # TODO 2: 空でなければ、左端（前）から取り出して返そう（popleft）
        if not self.items:
            return None
        return self.items.popleft()


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity      # 覚えておける数
        self.data = OrderedDict()     # 使った順に並ぶ辞書（最後が、いちばん最近使ったもの）
        self.hits = 0                 # 当たり（覚えていた）の回数
        self.misses = 0               # 外れ（計算した）の回数

    def get(self, key, compute):
        """key の値を返す。覚えていなければ compute(key) で計算して覚える。"""
        if key in self.data:
            self.hits += 1
            # TODO 3: 使ったので、key をいちばん後ろに動かそう（move_to_end）
            self.data.move_to_end(key)
            return self.data[key]
        self.misses += 1
        value = compute(key)
        self.data[key] = value
        if len(self.data) > self.capacity:
            # TODO 4: いちばん前（いちばん長く使っていないもの）を捨てよう（popitem(last=False)）
            self.data.popitem(last=False)
        return value


def slow_total(store):
    """データベースで集計する（つもりの）遅い処理。"""
    return sum(ord(c) for c in store) * 100


if __name__ == "__main__":
    q = Queue()
    for n in range(1, 6):
        q.put(f"自販機{n}のデータ")
    print("処理する順番：", [q.get() for _ in range(5)])

    cache = LRUCache(capacity=2)
    for store in ["東京", "大阪", "東京", "名古屋", "大阪", "東京"]:
        cache.get(store, slow_total)
    print(f"キャッシュ：当たり {cache.hits} 回、外れ {cache.misses} 回、今覚えているもの {list(cache.data)}")
