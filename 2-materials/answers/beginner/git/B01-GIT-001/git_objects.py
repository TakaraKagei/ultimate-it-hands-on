"""Git がファイルをどう保存しているかを、自分で確かめるプログラム。

Git は、ファイルの中身を「blob（ブロブ）」というオブジェクトにして、.git/objects に保存します。
オブジェクトの名前は、中身から計算したハッシュ（SHA-1）です。
  名前 = SHA-1( "blob " + 中身のバイト数 + "\0" + 中身 )
"""
import hashlib
import subprocess
import sys
import zlib
from pathlib import Path


def blob_hash(content):
    """ファイルの中身（バイト列）から、Git の blob の名前（40文字のハッシュ）を計算する。"""
    # TODO 1: 先頭に付ける「見出し」を作ろう。例：中身が6バイトなら b"blob 6\0"
    header = f"blob {len(content)}\0".encode()
    return hashlib.sha1(header + content).hexdigest()


def read_object(repo, sha):
    """.git/objects からオブジェクトを読み、(種類, 中身) を返す。"""
    path = Path(repo) / ".git" / "objects" / sha[:2] / sha[2:]   # 最初の2文字がフォルダ名
    # TODO 2: ファイルは zlib で圧縮されている。読み込んで zlib.decompress で元に戻そう
    raw = zlib.decompress(path.read_bytes())
    header, _, content = raw.partition(b"\0")   # 「見出し\0中身」に分ける
    kind = header.split(b" ")[0].decode()       # 見出しは「種類 バイト数」
    return kind, content


if __name__ == "__main__":
    repo = Path("~/git-practice").expanduser()
    if len(sys.argv) > 1:                       # 調べるフォルダを指定されたら、そこにする
        repo = Path(sys.argv[1]).expanduser()
    for file in sorted(repo.iterdir()):
        if not file.is_file():
            continue
        mine = blob_hash(file.read_bytes())
        result = subprocess.run(["git", "-C", str(repo), "hash-object", file.name],
                                capture_output=True, text=True)
        real = result.stdout.strip()
        print(file.name)
        print(f"  自分の計算    {mine}")
        print(f"  git の計算    {real}")
        try:
            kind, content = read_object(repo, mine)
            text = content.decode(errors="replace")
            print(f"  .git から読む 種類={kind} 中身={text!r}")
        except FileNotFoundError:
            print("  .git から読む まだ保存されていません（git add すると保存されます）")
