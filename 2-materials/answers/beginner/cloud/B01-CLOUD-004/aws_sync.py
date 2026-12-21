"""手元のフォルダを、Amazon S3 のバケットに同期するプログラム。

使い方：python aws_sync.py バケット名          … 計画を表示するだけ（何も変えない）
        python aws_sync.py バケット名 --apply  … 実際にアップロード・削除する
"""
import sys
from pathlib import Path

import boto3

from sync_plan import local_inventory, make_plan, summary

SITE = Path(__file__).resolve().parent / "site"


def remote_inventory(s3, bucket):
    """バケットの中身について、キーと MD5 の辞書を返す。"""
    result = {}
    pages = s3.get_paginator("list_objects_v2").paginate(Bucket=bucket)
    for page in pages:
        # TODO 1: page.get("Contents", []) の1つずつについて、キー（"Key"）と ETag（"ETag"）を辞書に入れる。
        #         ETag は「"」で囲まれた文字列なので、strip('"') で外す
        for item in page.get("Contents", []):
            result[item["Key"]] = item["ETag"].strip('"')
    return result


def sync(s3, bucket, folder, apply=False):
    """計画を作り、apply が True のときだけアップロードと削除を実行して、計画を返す。"""
    plan = make_plan(local_inventory(folder), remote_inventory(s3, bucket))
    if apply:
        # TODO 2: plan["upload"] のキーは、s3.upload_file(ファイルのパス, bucket, キー) でアップロードする
        # ヒント：plan["delete"] のキーは、s3.delete_object(Bucket=bucket, Key=キー) で削除する
        for key in plan["upload"]:
            s3.upload_file(str(Path(folder) / key), bucket, key)
        for key in plan["delete"]:
            s3.delete_object(Bucket=bucket, Key=key)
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
        sys.exit("使い方：python aws_sync.py バケット名 [--apply]")
    apply = "--apply" in sys.argv
    plan = sync(boto3.client("s3"), sys.argv[1], SITE, apply)
    show(plan, apply)
