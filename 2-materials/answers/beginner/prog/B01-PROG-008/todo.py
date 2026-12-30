"""クラスとデコレーターを使って、やることリストと、コマンドの登録帳を作る。"""


class TodoList:
    """やることを順番にためておくリスト。"""

    def __init__(self):
        self.items = []                  # やることの文字列を入れるリスト

    def add(self, title):
        """やることを1つ足す。"""
        # TODO 1: self.items の最後に title を足そう
        self.items.append(title)

    def count(self):
        """やることの数を返す。"""
        return len(self.items)


class LimitedTodoList(TodoList):
    """入れられる数に上限があるやることリスト（TodoList を引き継ぐ）。"""

    def __init__(self, limit):
        super().__init__()               # 親（TodoList）の __init__ で self.items を作る
        self.limit = limit

    def add(self, title):
        """上限に達していたら ValueError、そうでなければ親の add で足す。"""
        # TODO 2: self.count() が self.limit 以上なら ValueError を起こそう。
        #         そうでなければ、親の add（super().add(title)）で足す
        if self.count() >= self.limit:
            raise ValueError("これ以上は入れられません")
        super().add(title)


class CommandBook:
    """名前と関数の対応表。デコレーターで関数を登録し、名前で呼び出す。"""

    def __init__(self):
        self.commands = {}               # 名前 → 関数

    def command(self, name):
        """@book.command("名前") と書いて、関数を登録するためのデコレーター。"""
        def register(func):
            # TODO 3: self.commands の name のところに func を入れよう（func は下の return でそのまま返す）
            self.commands[name] = func
            return func
        return register

    def run(self, name):
        """名前で関数を探して呼び、その戻り値を返す。なければ KeyError。"""
        if name not in self.commands:
            raise KeyError(name)
        return self.commands[name]()


book = CommandBook()


@book.command("hello")
def say_hello():
    return "こんにちは"


@book.command("bye")
def say_bye():
    return "さようなら"


if __name__ == "__main__":
    todo = TodoList()
    todo.add("牛乳を買う")
    todo.add("宿題をする")
    print(todo.items, todo.count())

    small = LimitedTodoList(1)
    small.add("掃除をする")
    try:
        small.add("洗濯をする")
    except ValueError as error:
        print("エラー：", error)

    print(book.run("hello"))
    print(book.run("bye"))
