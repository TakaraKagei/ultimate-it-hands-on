---
id: B01-PROG-008
title: クラスとデコレーター
level: 初級
area: プログラミング・CS
required: true
time_min: 60
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-31
versions:
  python: "3.14"
sources:
  - title: "Python チュートリアル：クラス"
    url: "https://docs.python.org/ja/3/tutorial/classes.html"
  - title: "Python 用語集：デコレータ"
    url: "https://docs.python.org/ja/3/glossary.html#term-decorator"
---

# クラスとデコレーター

## このページでできるようになること

- クラスとインスタンスの違いを、たとえを使って説明できる
- `__init__`と`self`を使って、データとそれを扱う関数（メソッド）をまとめたクラスを書ける
- 継承を使って、元のクラスの動きを引き継ぎながら一部だけを変えられる
- デコレーター（`@`）が何をしているかを説明でき、関数を登録するデコレーターを書ける

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `04-prog/08-class/todo.py` | 自分で作る（`B01-PROG-008-H1`） |

## まずイメージをつかもう

たい焼きの「型」を思い浮かべてください。型が1つあれば、同じ形のたい焼きをいくつでも焼けます。焼いたたい焼きは1つずつ別のもので、あんこを入れたものも、クリームを入れたものもあります。

**クラス**は、この「型」です。クラスから作った1つ1つの実物を**インスタンス**といいます。インスタンスは、それぞれ自分のデータ（あんこ・クリーム）を持ち、クラスに書いた関数（**メソッド**）で、そのデータを扱います。

```mermaid
flowchart TD
  C["クラス TodoList<br>（型）<br>データ：items<br>メソッド：add・count"] -->|"TodoList() で作る"| A["インスタンス a<br>items：牛乳を買う"]
  C -->|"TodoList() で作る"| B["インスタンス b<br>items：宿題をする、掃除をする"]
```

6章から先では、Webサーバーを作るときに、Pythonが用意したクラスを引き継いで（継承して）自分のクラスを作ります。また、`@`で始まる**デコレーター**を使って、関数を「このURLのときに呼ぶ関数」として登録します。このレッスンで、その2つの仕組みを、小さく試しながら理解します。

!!! question "考えてみよう　`B01-PROG-008-Q1`"

    これまで使ってきた`"abc".upper()`や`cart.append("りんご")`の`.upper()`や`.append()`も、じつはメソッドです。

    `cart.append("りんご")`で、`cart`は「型」と「実物」のどちらにあたるでしょうか。リストの`append`が、ほかのリストに影響しないのはなぜだと思いますか。

## 仕組みを知ろう

### クラスとインスタンス

```python
class TodoList:
    def __init__(self):
        self.items = []

    def add(self, title):
        self.items.append(title)
```

| 部分 | 意味 |
|---|---|
| `class 名前:` | クラスを作る合図。名前は、単語の頭を大文字にするのが習慣（`TodoList`） |
| `def __init__(self):` | インスタンスを作るときに、最初に1回だけ呼ばれるメソッド。データの準備をする |
| `self` | 「今あつかっているインスタンス自身」。メソッドの1つ目の引数は、いつも`self`にする |
| `self.items` | インスタンスが持つデータ（**属性**）。インスタンスごとに別々 |
| `todo = TodoList()` | クラスを関数のように呼ぶと、インスタンスができる |
| `todo.add("牛乳")` | メソッドを呼ぶ。`self`には`todo`が自動で入るので、渡すのは`"牛乳"`だけ |

### 継承

```python
class LimitedTodoList(TodoList):
    ...
```

`class 子(親):`と書くと、親のクラスのメソッドをすべて引き継いだ、新しいクラスを作れます。これを**継承**といいます。子で同じ名前のメソッドを書けば、そのメソッドだけを書きかえられます（**オーバーライド**）。書きかえたメソッドの中から、`super().メソッド名(...)`で親のメソッドを呼べます。

### デコレーター

```python
@book.command("hello")
def say_hello():
    return "こんにちは"
```

`@デコレーター`を`def`の上に書くと、関数を作った直後に、その関数をデコレーターに渡します。上の例は、次と同じ意味です。

```python
def say_hello():
    return "こんにちは"

say_hello = book.command("hello")(say_hello)
```

デコレーターは「関数を受け取って、関数を返す関数」です。Webのフレームワークは、受け取った関数を「このURLのときに呼ぶ関数」として表へ登録するために、デコレーターを使います。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>クラス（Class） | データと、それを扱う関数をまとめた「型」 |
| <span class="term-star">★</span>インスタンス（Instance） | クラスから作った1つ1つの実物 |
| <span class="term-star">★</span>メソッド（Method） | クラスの中に書いた関数。`インスタンス.メソッド()`で呼ぶ |
| ☆属性（Attribute） | インスタンスが持つデータ。`self.items`のように書く |
| ☆継承（Inheritance） | 親のクラスの動きを引き継いで、新しいクラスを作ること |
| <span class="term-star">★</span>デコレーター（Decorator） | 関数を受け取って関数を返す関数。`@`で`def`の上に書く |

## 小さく試そう

**これから何をするか：** このあとのH1では、`todo.py`に、次の3つのクラスを書きます。

- `TodoList`：やることのリストを持ち、足す（`add`）・数える（`count`）ができるクラス（TODO 1）
- `LimitedTodoList`：`TodoList`を引き継ぎ、決まった数より多くは足せないようにしたクラス（TODO 2）
- `CommandBook`：`@book.command("hello")`のように書いた関数を、名前で登録しておき、名前で呼び出せるクラス（TODO 3）

そのために必要な、クラスとデコレーターの書き方を、対話モードで1つずつ作って動かします。例では、数を数える小さな`Counter`クラスを、少しずつ育てていきます。

| 試すこと | H1のどこで使うか |
|---|---|
| クラスを作って、インスタンスを2つ作る | `TodoList`を作る。リストごとに、別々のやることを持つ |
| メソッドを足す | `add`・`count`のように、インスタンスの中身を使う・変える関数を書く |
| `__init__`に引数を渡す | `LimitedTodoList(3)`のように、作るときに上限の数を渡す |
| 継承して、メソッドを書きかえる | `LimitedTodoList`で、`TodoList`を引き継ぎ、`add`だけを書きかえる |
| 関数を受け取る関数、関数を返す関数 | デコレーターを作るための準備 |
| デコレーターを作る | 関数を作った直後に、その関数を表に登録する |
| 名前を指定できるデコレーター | `CommandBook`の`command("hello")`で、名前を付けて登録する。表にない名前ならエラーを起こす |

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python
```

### クラスを作って、インスタンスを2つ作る

**目的：** `TodoList`は、やることのリスト（`self.items`）を持つクラスです。リストを2つ作れば、それぞれが別々の中身を持ちます。そのもとになる「クラスを作る」「インスタンスを作る」「属性を読む」を、数を1つ持つだけの`Counter`で試します。

```python title="一般形"
class クラス名:
    def __init__(self, 引数):     # インスタンスを作るときに動く
        self.属性名 = 値
    def メソッド名(self, 引数):
        処理

変数 = クラス名(値)   # インスタンスを作る
変数.属性名           # 属性を読む
変数.メソッド名(値)   # メソッドを呼ぶ
```

まず、データだけを持つクラスを作ります。`__init__`の前後は、`_`（アンダースコア）を2つずつ書きます。

```pycon
>>> class Counter:
...     def __init__(self):
...         self.count = 0
...
>>> a = Counter()
>>> b = Counter()
>>> a.count
0
>>> a.count = 5
>>> a.count
5
>>> b.count
0
```

`a`と`b`は、同じクラスから作った別々のインスタンスです。`a.count`を変えても、`b.count`は0のままです。

### メソッドを足す

**目的：** `TodoList`の`add`は、`self.items`にやることを足すメソッドです（TODO 1）。インスタンスの中身を変えるメソッドの書き方と、`self`に何が入るのかを、`Counter`に`up`を足して試します。

次に、`count`を1増やすメソッド`up`を足します。クラスを作り直すので、もう一度全部打ちます。

対話モードでは、何も打たずにEnterを押した（空の行）ところで、入力のまとまりが終わります。そのため、クラスの中のメソッドとメソッドの間には、空の行を入れずに打ちます（ファイルに書くときは、1行あけて読みやすくします）。

```pycon
>>> class Counter:
...     def __init__(self):
...         self.count = 0
...     def up(self):
...         self.count += 1
...         return self.count
...
>>> a = Counter()
>>> a.up()
1
>>> a.up()
2
>>> b = Counter()
>>> b.up()
1
>>> a.count
2
```

`a.up()`と呼ぶと、`up`の中の`self`に`a`が入ります。だから`self.count += 1`は、`a`の`count`だけを増やします。

### `__init__` に引数を渡す

**目的：** `LimitedTodoList(3)`のように、インスタンスを作るときに値（上限の数）を渡せるようにします。その書き方を、`Counter(10)`で試します。

`__init__`に`self`のほかの引数を書くと、インスタンスを作るときに値を渡せます。

```pycon
>>> class Counter:
...     def __init__(self, start):
...         self.count = start
...     def up(self):
...         self.count += 1
...         return self.count
...
>>> c = Counter(10)
>>> c.up()
11
```

`Counter(10)`の`10`が、`__init__`の`start`に入りました。

### 継承して、メソッドを書きかえる

**目的：** `LimitedTodoList`は、`TodoList`の中身を引き継ぎ、`add`だけを「上限を超えたらエラー、そうでなければ親の`add`で足す」に書きかえます（TODO 2）。その書き方を、2ずつ増える`DoubleCounter`で試します。

```python title="一般形"
class 子クラス名(親クラス名):   # 親のクラスを引き継ぐ（継承）
    def メソッド名(self):        # 同じ名前で書くと、書きかえになる
        super().メソッド名()     # 親のメソッドを呼ぶ
```

`Counter`を引き継いで、2ずつ増える`DoubleCounter`を作ります。`up`だけを書きかえ、`__init__`は親のものをそのまま使います。

```pycon
>>> class DoubleCounter(Counter):
...     def up(self):
...         super().up()
...         return super().up()
...
>>> d = DoubleCounter(0)
>>> d.up()
2
>>> d.up()
4
>>> isinstance(d, Counter)
True
```

`super().up()`は、親（`Counter`）の`up`を呼びます。2回呼ぶので、2ずつ増えます。`isinstance`で調べると、`d`は`Counter`の仲間（子）としても扱われることが分かります。

### 関数を受け取る関数、関数を返す関数

**目的：** `CommandBook`は、デコレーターで関数を登録します。デコレーターは「関数を受け取って、関数を返す関数」なので、その前に、関数を値として渡したり返したりする書き方を試します。

関数は、値と同じように、変数に入れたり、ほかの関数に渡したりできます。かっこを付けずに名前だけを書くと、「呼んだ結果」ではなく「関数そのもの」になります。

```pycon
>>> def hello():
...     return "こんにちは"
...
>>> f = hello
>>> f()
'こんにちは'
>>> def call_twice(func):
...     return func() + func()
...
>>> call_twice(hello)
'こんにちはこんにちは'
```

関数の中で関数を作って、それを返すこともできます。

```pycon
>>> def make_greeter(name):
...     def greet():
...         return name + "さん、こんにちは"
...     return greet
...
>>> g = make_greeter("佐藤")
>>> g()
'佐藤さん、こんにちは'
```

`make_greeter("佐藤")`が返した`greet`は、作られたときの`name`（`"佐藤"`）を覚えています。

### デコレーターを作る

**目的：** 関数の上に`@名前`と書くだけで、その関数が表へ登録されるようにします。H1の`CommandBook`の登録は、この形がもとになります。

```python title="一般形"
def デコレーター名(func):
    処理（func を使う）
    return 関数

@デコレーター名     # 下の関数を作った直後に、デコレーター名(関数名) が呼ばれる
def 関数名():
    処理
```

「関数を受け取って、関数を返す関数」がデコレーターです。受け取った関数を辞書に登録して、そのまま返すデコレーターを作ります。

```pycon
>>> table = {}
>>> def register(func):
...     table[func.__name__] = func
...     return func
...
>>> @register
... def hello():
...     return "こんにちは"
...
>>> table
{'hello': <function hello at 0x105c54670>}
>>> table["hello"]()
'こんにちは'
>>> hello()
'こんにちは'
```

`func.__name__`には、関数の名前（`"hello"`）が入っています。`<function hello at 0x…>`は「`hello`という関数」という表示で、`0x…`の数は毎回変わります。`@register`を書いたので、`hello`を作った直後に`register(hello)`が呼ばれ、表に登録されました。`register`が`func`をそのまま返すので、`hello()`もふつうに呼べます。

### 名前を指定できるデコレーター

**目的：** H1では`@book.command("hello")`のように、登録するときに名前を付けます（TODO 3）。また、`run`で表にない名前を呼ばれたら、エラーを起こします。かっこで値を渡せるデコレーターと、エラーの起こし方を試します。

```python title="一般形"
def デコレーターを作る関数(値):
    def デコレーター名(func):
        処理
        return func
    return デコレーター名

@デコレーターを作る関数(値)
def 関数名():
    処理
```

最後に、表にない名前を探したときに、`raise KeyError("説明の文")`でエラーを起こします。`KeyError`は「キーが見つからない」ことを知らせるエラーです。

`@command("hi")`のように、デコレーターにかっこで値を渡したいときは、「デコレーターを返す関数」を作ります。上で試した`make_greeter`と同じ形です。

```pycon
>>> table = {}
>>> def command(name):
...     def register(func):
...         table[name] = func
...         return func
...     return register
...
>>> @command("hi")
... def hello():
...     return "こんにちは"
...
>>> table["hi"]()
'こんにちは'
>>> name = "bye"
>>> if name not in table:
...     raise KeyError(f"{name} というコマンドはありません")
...
Traceback (most recent call last):
  ...
KeyError: 'bye というコマンドはありません'
```

表にない名前のときは、`raise KeyError(...)`で、辞書にないキーを取り出したときと同じ種類のエラーを起こしています（`raise`は04章04で試しました）。H1の`run`メソッドでも、同じ書き方をします。

`@command("hi")`では、まず`command("hi")`が呼ばれて`register`が返り、その`register`に`hello`が渡されます。H1では、この`command`を、クラスのメソッドとして書きます。

試し終わったら、`exit()`で対話モードを終わります。

## 自分で書いてみよう　`B01-PROG-008-H1`

上で試したことを使って、やることリストのクラスと、コマンドを登録するクラスを作ります。3つのSTEPに分けて、STEPごとに動かします。

**作るファイル：** `04-prog/08-class/todo.py`（作業フォルダ`1-workspace`の中）

### STEP 1：やることリストのクラス（TodoList）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 04-prog/08-class
touch 04-prog/08-class/todo.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分（TODO 1）は、自分で考えて書きます。

```python title="04-prog/08-class/todo.py（STEP 1）"
"""クラスとデコレーターを使って、やることリストと、コマンドの登録帳を作る。"""


class TodoList:
    """やることを順番にためておくリスト。"""

    def __init__(self):
        self.items = []                  # やることの文字列を入れるリスト

    def add(self, title):
        """やることを1つ足す。"""
        # TODO 1: self.items の最後に title を足そう
        ...

    def count(self):
        """やることの数を返す。"""
        return len(self.items)


if __name__ == "__main__":
    todo = TodoList()
    todo.add("牛乳を買う")
    todo.add("宿題をする")
    print(todo.items, todo.count())
```

クラスの中のメソッドは、スペース4つ字下げして書きます。メソッドの中身は、さらに4つ（合わせて8つ）字下げします。メソッドとメソッドの間は、1行あけます。

TODO 1のヒント：`self.items`はリストです。リストの最後に足すメソッドは`append`でした。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 04-prog/08-class/todo.py
```

```text
['牛乳を買う', '宿題をする'] 2
```

### STEP 2：上限のあるリスト（LimitedTodoList）

`TodoList`の下に、`TodoList`を継承した`LimitedTodoList`を書き足します。`if __name__ == "__main__":`の中にも、試す行を書き足します。ファイルの後半は次のとおりです。

```python title="04-prog/08-class/todo.py（STEP 2・後半）"
class TodoList:
    # （STEP 1で書いたまま）


class LimitedTodoList(TodoList):
    """入れられる数に上限があるやることリスト（TodoList を引き継ぐ）。"""

    def __init__(self, limit):
        super().__init__()               # 親（TodoList）の __init__ で self.items を作る
        self.limit = limit

    def add(self, title):
        """上限に達していたら ValueError、そうでなければ親の add で足す。"""
        # TODO 2: self.count() が self.limit 以上なら ValueError を起こそう。
        #         そうでなければ、親の add（super().add(title)）で足す
        ...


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
```

`LimitedTodoList`の`__init__`は、まず`super().__init__()`で親の`__init__`を呼んで`self.items`を用意し、そのあと自分の`self.limit`を用意します。`count`は書いていませんが、親の`count`がそのまま使えます。

TODO 2のヒント：

- `if self.count() >= self.limit:`の中で`raise ValueError("これ以上は入れられません")`
- そうでなければ`super().add(title)`（`if`の外に書けば、`raise`しなかったときだけ実行される）

```bash
python 04-prog/08-class/todo.py
```

```text
['牛乳を買う', '宿題をする'] 2
エラー： これ以上は入れられません
```

### STEP 3：コマンドを登録するデコレーター（CommandBook）

最後に、`LimitedTodoList`の下に`CommandBook`と、それを使う2つの関数を書き足します。`if __name__ == "__main__":`の中は、最後に2行を書き足します。ファイルの後半は次のとおりです。

```python title="04-prog/08-class/todo.py（STEP 3・後半）"
class LimitedTodoList(TodoList):
    # （STEP 2で書いたまま）


class CommandBook:
    """名前と関数の対応表。デコレーターで関数を登録し、名前で呼び出す。"""

    def __init__(self):
        self.commands = {}               # 名前 → 関数

    def command(self, name):
        """@book.command("名前") と書いて、関数を登録するためのデコレーター。"""
        def register(func):
            # TODO 3: self.commands の name のところに func を入れよう（func は下の return でそのまま返す）
            ...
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
    # （STEP 2までに書いた行は、そのまま）

    print(book.run("hello"))
    print(book.run("bye"))
```

`command`は、上の「名前を指定できるデコレーター」を、クラスのメソッドにしたものです。表は`self.commands`にあります。`book = CommandBook()`でインスタンスを作ってから、`@book.command("hello")`で`say_hello`を登録しています。

TODO 3のヒント：上で試した`register`の中の`table[name] = func`と同じ形の1行です。表の名前が`table`から`self.commands`に変わります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-PROG-008-H1
python 04-prog/08-class/todo.py
```

```text
['牛乳を買う', '宿題をする'] 2
エラー： これ以上は入れられません
こんにちは
さようなら
```

## 結果を確認しよう

```text
✅ 1 やることを足して数えられる
✅ 2 上限のあるリストは、あふれるとエラーになる
✅ 3 デコレーターで登録した関数を、名前で呼べる

合格：3/3。Claudeと答え合わせをしてみよう。
```

!!! question "考えてみよう　`B01-PROG-008-Q2`"

    `CommandBook`の`command`で、`return func`を書き忘れると、`say_hello()`を呼んだときに何が起きるでしょうか。デコレーターを使わない書き方（`say_hello = book.command("hello")(say_hello)`）に直して考えてみてください。

## Claudeと答え合わせしよう

```text
B01-PROG-008-Q2
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - クラスは「型」、インスタンスはそこから作った「実物」。データ（属性）はインスタンスごとに別々
    - メソッドの`self`には、呼び出したインスタンスが自動で入る
    - 継承すると、親の動きを引き継いで、一部だけを書きかえられる（`super()`で親を呼べる）
    - デコレーターは「関数を受け取って関数を返す関数」。`@`は、関数を作った直後に渡すための書き方

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `TypeError: ... takes 0 positional arguments but 1 was given` | メソッドの1つ目の引数に`self`を書き忘れていないか |
| `NameError: name 'items' is not defined` | メソッドの中で、`items`ではなく`self.items`と書いているか |
| ほかのインスタンスにも中身が入ってしまう | `items = []`をクラスの直下ではなく、`__init__`の中で`self.items = []`としているか |
| 登録した関数が`None`になる | デコレーターの中の関数が、`return func`で関数を返しているか |

!!! next "次のレベル"

    中級では、データを入れるためのクラスを短く書ける「データクラス」や、型ヒントを学びます。
