"""git コマンドを使わずに、.git フォルダを直接読んで、ブランチと履歴を表示するプログラム。

- .git/HEAD          今いるブランチ（例：ref: refs/heads/main）
- .git/refs/heads/   ブランチごとのファイル。中身は、そのブランチが指すコミットのハッシュ
- コミットも .git/objects に保存されたオブジェクト。中身は次のような文字
    tree 1234...
    parent abcd...        ← 1つ前のコミット（最初のコミットにはない）
    author 名前 <メール> 時刻
    committer ...

    コミットメッセージ
"""
import sys
import zlib
from pathlib import Path


def current_branch(repo):
    """今いるブランチの名前を返す。"""
    head = (Path(repo) / ".git" / "HEAD").read_text().strip()
    # TODO 1: head は "ref: refs/heads/main" のような文字。最後の "main" の部分を返そう
    return head.removeprefix("ref: refs/heads/")


def branch_commit(repo, branch):
    """ブランチが指しているコミットのハッシュを返す。"""
    # TODO 2: .git/refs/heads/<ブランチ名> のファイルを読み、前後の空白・改行を取って返そう
    return (Path(repo) / ".git" / "refs" / "heads" / branch).read_text().strip()


def read_commit(repo, sha):
    """コミットを読み、(1つ前のコミットのハッシュ or None, メッセージ) を返す。"""
    path = Path(repo) / ".git" / "objects" / sha[:2] / sha[2:]
    raw = zlib.decompress(path.read_bytes())
    text = raw.partition(b"\0")[2].decode()
    head, _, message = text.partition("\n\n")     # 空の行の前が見出し、後がメッセージ
    parent = None
    for line in head.splitlines():
        # TODO 3: "parent " で始まる行があれば、その後ろのハッシュを parent にしよう
        if line.startswith("parent "):
            parent = line.split()[1]
            break
    return parent, message.strip()


def log(repo, branch):
    """ブランチのコミットを、新しい順に (ハッシュ, メッセージ) のリストで返す（完成済み）。"""
    result = []
    sha = branch_commit(repo, branch)
    while sha:
        parent, message = read_commit(repo, sha)
        result.append((sha, message))
        sha = parent
    return result


if __name__ == "__main__":
    repo = Path("~/git-practice").expanduser()
    if len(sys.argv) > 1:                       # 調べるフォルダを指定されたら、そこにする
        repo = Path(sys.argv[1]).expanduser()
    branch = current_branch(repo)
    print(f"今いるブランチ：{branch}")
    for p in sorted((repo / ".git" / "refs" / "heads").iterdir()):
        print(f"  {p.name:<10} → {branch_commit(repo, p.name)[:7]}")
    print()
    print(f"{branch} の履歴：")
    for sha, message in log(repo, branch):
        print(f"  {sha[:7]} {message}")
