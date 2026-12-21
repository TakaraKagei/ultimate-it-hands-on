"""Docker のビルドで、どの層（レイヤー）が作り直しになるかを計算するプログラム。

Docker は Dockerfile の命令を上から順に実行し、命令ごとに「層」を作って保存（キャッシュ）します。
次のビルドでは、前と同じ命令で、使うファイルも変わっていなければ、保存した層をそのまま使います。
ただし、ある層を作り直すと、それより下の層は、すべて作り直しになります（上の層の上に積み重なっているため）。
"""


def uses_changed_file(instruction, changed):
    """命令が、変更されたファイルを使うかを返す。COPY の命令だけがファイルを使うとする。"""
    parts = instruction.split()
    if parts[0] != "COPY":
        return False
    sources = parts[1:-1]                 # COPY 元1 元2 … 先 の「元」の部分
    # TODO 1: sources に "." がある（全部コピーする）か、changed のファイルが sources にあれば True
    return "." in sources or any(f in sources for f in changed)


def rebuild_steps(instructions, changed):
    """作り直しになる命令の番号（0から）のリストを返す。"""
    result = []
    rebuilding = False
    for i, instruction in enumerate(instructions):
        # TODO 2: まだ作り直しが始まっていなくても、この命令が変更されたファイルを使うなら、作り直しが始まる。
        #         作り直しが始まったら、それより下の命令は、すべて作り直しにする
        if rebuilding or uses_changed_file(instruction, changed):
            rebuilding = True
            result.append(i)
    return result


GOOD = [  # 先に必要なパッケージだけを入れ、アプリのコードは最後にコピーする
    "FROM python:3.14-slim",
    "WORKDIR /app",
    "COPY requirements.txt .",
    "RUN pip install -r requirements.txt",
    "COPY app.py .",
    'CMD ["python", "app.py"]',
]
BAD = [  # 最初に全部コピーしてから、パッケージを入れる
    "FROM python:3.14-slim",
    "WORKDIR /app",
    "COPY . .",
    "RUN pip install -r requirements.txt",
    'CMD ["python", "app.py"]',
]

if __name__ == "__main__":
    for name, dockerfile in [("よい順番", GOOD), ("よくない順番", BAD)]:
        steps = rebuild_steps(dockerfile, ["app.py"])
        print(f"{name}：app.py だけを変えたとき、作り直す命令")
        for i in steps:
            print(f"  {i}: {dockerfile[i]}")
        slow = any(dockerfile[i].startswith("RUN pip") for i in steps)
        print(f"  → パッケージの入れ直し：{'あり（遅い）' if slow else 'なし（速い）'}\n")
