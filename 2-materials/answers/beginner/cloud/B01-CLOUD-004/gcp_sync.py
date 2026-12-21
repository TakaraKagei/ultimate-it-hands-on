"""手元のフォルダを、Google Cloud Storage のバケットに同期するプログラム。

使い方：python gcp_sync.py バケット名          … 計画を表示するだけ（何も変えない）
        python gcp_sync.py バケット名 --apply  … 実際にアップロード・削除する
"""
import base64
import sys
from pathlib import Path

from google.cloud import storage

from sync_plan import local_inventory, make_plan, summary

SITE = Path(__file__).resolve().parent / "site"


def to_hex(md5_base64):
    """Cloud Storage の MD5（Base64 の文字列）を、16進数の文字列に直す。"""
    return base64.b64decode(md5_base64).hex()


def remote_inventory(bucket):
    """バケットの中身について、キーと MD5 の辞書を返す。"""
    result = {}
    # TODO 1: bucket.list_blobs() の1つずつ（blob）について、blob.name をキー、to_hex(blob.md5_hash) を値として辞書に入れる
    for blob in bucket.list_blobs():
        result[blob.name] = to_hex(blob.md5_hash)
    return result


def sync(bucket, folder, apply=False):
    """計画を作り、apply が True のときだけアップロードと削除を実行して、計画を返す。"""
    plan = make_plan(local_inventory(folder), remote_inventory(bucket))
    if apply:
        # TODO 2: plan["upload"] のキーは、bucket.blob(キー).upload_from_filename(ファイルのパス) でアップロードする
        # ヒント：plan["delete"] のキーは、bucket.blob(キー).delete() で削除する
        for key in plan["upload"]:
            bucket.blob(key).upload_from_filename(str(Path(folder) / key))
        for key in plan["delete"]:
            bucket.blob(key).delete()
    return plan


def show(plan, apply):
    for key in plan["upload"]:
        print("アップロード：", key)
    for key in plan["delete"]:
        print("削除：", key)
    print(summary(plan))
    if not apply:
        print("（まだ何も変えていません。実行するには --apply を付けます）")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("使い方：python gcp_sync.py バケット名 [--apply]")
    apply = "--apply" in sys.argv
    bucket = storage.Client().bucket(sys.argv[1])
    plan = sync(bucket, SITE, apply)
    show(plan, apply)
