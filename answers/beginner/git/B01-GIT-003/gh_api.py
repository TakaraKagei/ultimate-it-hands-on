"""GitHub の API から、自分のリポジトリとプルリクエストの情報を取り出すプログラム。

GitHub の画面でできることの多くは、API（プログラム用の窓口）からもできます。
ここでは gh コマンド（GitHub CLI）で API を呼び、返ってきた JSON を自分のコードで読み解きます。
"""
import json
import subprocess
import sys


def call_api(path):
    """gh api で GitHub の API を呼び、JSON を Python のデータにして返す（完成済み）。"""
    out = subprocess.run(["gh", "api", path], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def summarize_repo(data):
    """リポジトリの JSON から、必要な情報だけを取り出す。"""
    # TODO 1: data["full_name"]、data["default_branch"]、data["fork"] を取り出そう。
    #         Fork なら、元のリポジトリの名前 data["parent"]["full_name"] も入れる（Fork でなければ None）
    return {
        "name": data["full_name"],
        "default_branch": data["default_branch"],
        "is_fork": data["fork"],
        "parent": data["parent"]["full_name"] if data["fork"] else None,
    }


def count_pulls(pulls):
    """プルリクエストの一覧から、状態ごとの数を数える。"""
    counts = {"open": 0, "merged": 0, "closed": 0}
    for pr in pulls:
        # TODO 2: state が "open" なら open、
        #         閉じていて merged_at に日時が入っていれば merged、入っていなければ closed を1増やそう
        if pr["state"] == "open":
            counts["open"] += 1
        elif pr["merged_at"]:
            counts["merged"] += 1
        else:
            counts["closed"] += 1
    return counts


if __name__ == "__main__":
    repo = sys.argv[1]           # 例：your-name/ultimate-it-hands-on
    info = summarize_repo(call_api(f"repos/{repo}"))
    print(f"リポジトリ：{info['name']}")
    print(f"既定のブランチ：{info['default_branch']}")
    print(f"Fork：{info['is_fork']}（元：{info['parent']}）")
    pulls = call_api(f"repos/{repo}/pulls?state=all&per_page=100")
    print(f"プルリクエスト：{count_pulls(pulls)}")
