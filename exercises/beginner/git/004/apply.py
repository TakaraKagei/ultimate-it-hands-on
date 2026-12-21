"""B01-GIT-004 レビュー演習：レビューしてもらう変更（change.patch）を適用する。

使い方（教材のフォルダで、レビュー用のブランチに切り替えてから実行）:
    python exercises/beginner/git/004/apply.py
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], capture_output=True, text=True, cwd=ROOT)


branch = git("branch", "--show-current").stdout.strip()
if branch in ("main", "master", ""):
    print(f"今のブランチは「{branch or '（不明）'}」です。")
    print("main では作業しません。先にレビュー用のブランチを作ってください：")
    print("    git switch -c review/B01-GIT-004")
    sys.exit(1)

if git("status", "--porcelain").stdout.strip():
    print("まだコミットしていない変更があります。先にコミットするか、元に戻してください。")
    print("    git status で確かめられます。")
    sys.exit(1)

result = git("apply", str(HERE / "change.patch"))
if result.returncode != 0:
    print("変更を適用できませんでした。すでに適用済みかもしれません。")
    print(result.stderr)
    sys.exit(1)

print("✅ レビューしてもらう変更を適用しました。")
print("次は git diff で変更を確かめてから、コミットしましょう。")
