"""手元のフォルダとバケットの中身を比べて、アップロードと削除の計画を作るプログラム。

クラウドの事業者（AWS・Google Cloud）に関係なく使える部分だけを、このファイルにまとめる。
"""
import hashlib
from pathlib import Path


def md5_of(path):
    """ファイルの MD5（16進数の文字列）を返す。"""
    return hashlib.md5(Path(path).read_bytes()).hexdigest()


def local_inventory(folder):
    """フォルダの中のファイルについて、キーと MD5 の辞書を返す。キーは「/」区切りの相対パス。"""
    folder = Path(folder)
    result = {}
    for path in sorted(folder.rglob("*")):
        # TODO 1: ファイルだけを対象にし、名前が「.」で始まるもの（.DS_Store など）は飛ばす。
        #         キーは path.relative_to(folder).as_posix() で作る（Windowsでも「/」区切りになる）
        if path.is_file() and not path.name.startswith("."):
            result[path.relative_to(folder).as_posix()] = md5_of(path)
    return result


def make_plan(local, remote):
    """手元とバケットの「キーと MD5 の辞書」を比べ、upload・delete・same の3つのリストを持つ辞書を返す。"""
    # TODO 2: upload は「手元にあり、バケットにないか MD5 が違う」キー、delete は「バケットにだけある」キー、
    #         same は「MD5 が同じ」キー。それぞれ名前順（sorted）のリストにする
    upload = sorted(key for key in local if remote.get(key) != local[key])
    delete = sorted(key for key in remote if key not in local)
    same = sorted(key for key in local if remote.get(key) == local[key])
    return {"upload": upload, "delete": delete, "same": same}


def summary(plan):
    """計画を1行の文にする。"""
    return f"アップロード {len(plan['upload'])} 件、削除 {len(plan['delete'])} 件、変更なし {len(plan['same'])} 件"


if __name__ == "__main__":
    site = Path(__file__).resolve().parent / "site"
    local = local_inventory(site)
    for key, md5 in local.items():
        print(md5, key)
    # バケットの中身の例：index.html は同じ、about.html は古い、old.html は手元で消したもの
    remote = {"index.html": local["index.html"], "about.html": "0" * 32, "old.html": "1" * 32}
    plan = make_plan(local, remote)
    print(plan)
    print(summary(plan))
