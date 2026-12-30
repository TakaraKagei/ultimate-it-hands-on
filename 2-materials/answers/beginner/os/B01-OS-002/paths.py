"""パスの解決と、ファイル探しを自分で書くプログラム。"""
import os


def resolve(cwd, path):
    """今いる場所 cwd から見た path を、絶対パスにする（os.path は使わない）。

    例：resolve("/home/taro/docs", "../music/./a.mp3") → "/home/taro/music/a.mp3"
    """
    if path.startswith("/"):
        parts = []                       # 絶対パスなら、cwd は使わない
    elif cwd == "/":
        parts = []                       # cwd が一番上なら、空から始める
    else:
        parts = cwd.strip("/").split("/")
    for name in path.split("/"):
        if name in ("", "."):
            continue                     # 「//」や「.」（今の場所）は何もしない
        # TODO 1: ".." なら1つ上へ（parts の最後を取り除く。ただし parts が空なら何もしない）。
        #         それ以外の名前なら、parts の最後に付け足す
        if name == "..":
            if parts:
                parts.pop()
        else:
            parts.append(name)
    return "/" + "/".join(parts)


def find_files(folder, ext):
    """folder の中（下の階層もすべて）から、拡張子が ext のファイルのパスを、名前順のリストで返す。"""
    found = []
    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)
        if os.path.isdir(path):
            # TODO 2: フォルダなら、その中も同じように探して、結果を found に足す（自分自身を呼ぶ）
            found += find_files(path, ext)
        elif name.endswith(ext):
            found.append(path)
    return found


if __name__ == "__main__":
    print(resolve("/home/taro/docs", "report.txt"))
    print(resolve("/home/taro/docs", "../music/./a.mp3"))
    print(resolve("/home/taro/docs", "/etc/hosts"))
    print(resolve("/", "../.."))
    print()
    for p in find_files("02-os/sandbox", ".txt"):
        print(p)
