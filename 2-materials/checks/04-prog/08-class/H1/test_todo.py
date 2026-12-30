"""B01-PROG-008-H1 のチェック内容。"""

import importlib.util
import os
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
TASK = TARGET / "todo.py"


def load():
    spec = importlib.util.spec_from_file_location("todo", TASK)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_1():
    """やることを足して数えられる"""
    m = load()
    todo = m.TodoList()
    assert todo.count() == 0, "作ったばかりの TodoList は、count() が 0 のはずです"
    todo.add("牛乳を買う")
    todo.add("宿題をする")
    assert todo.items == ["牛乳を買う", "宿題をする"], f"add で足した順に self.items に入るはずですが、{todo.items!r} でした"
    assert todo.count() == 2, "2つ足したら、count() は 2 のはずです"
    other = m.TodoList()
    assert other.count() == 0, "別のインスタンスには、ほかのインスタンスで足したものが入らないはずです（self.items に足しているか確認しよう）"


def test_2():
    """上限のあるリストは、あふれるとエラーになる"""
    m = load()
    small = m.LimitedTodoList(2)
    small.add("掃除をする")
    small.add("洗濯をする")
    assert small.count() == 2, "上限までは足せるはずです（super().add(title) で親の add を呼んでいるか確認しよう）"
    try:
        small.add("買い物をする")
    except ValueError:
        pass
    else:
        raise AssertionError("上限（2つ）を超えて足そうとしたら、ValueError が起きるはずです")
    assert small.count() == 2, "エラーになったときは、足さないはずです"


def test_3():
    """デコレーターで登録した関数を、名前で呼べる"""
    m = load()
    assert m.book.run("hello") == "こんにちは", "book.run(\"hello\") は say_hello を呼んで「こんにちは」を返すはずです"
    assert m.book.run("bye") == "さようなら", "book.run(\"bye\") は say_bye を呼んで「さようなら」を返すはずです"
    assert m.say_hello() == "こんにちは", "デコレーターは func をそのまま返すはずです（return func を忘れると say_hello が None になる）"
    book = m.CommandBook()

    @book.command("ping")
    def ping():
        return "pong"

    assert book.run("ping") == "pong", "新しい CommandBook でも、@book.command で登録できるはずです"
