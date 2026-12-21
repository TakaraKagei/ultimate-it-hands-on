"""「このアプリを動かすのに必要なもの」がそろっているかを確かめるスクリプト。

使い方:
    python exercises/beginner/virt/001/env_check.py
"""

import importlib.util
import platform
import sys

# このアプリが動くのに必要なもの（アプリの作者が決めた条件）
NEEDS_PYTHON = (3, 14)
NEEDS_PACKAGES = ["pytest", "flask"]

print("【この環境】")
print(f"  OS        : {platform.system()} {platform.release()}")
print(f"  CPUの種類 : {platform.machine()}")
print(f"  Python    : {platform.python_version()}（{sys.executable}）")
print()
print("【必要なものがそろっているか】")

ok = True
if sys.version_info[:2] >= NEEDS_PYTHON:
    print(f"  ✅ Python {NEEDS_PYTHON[0]}.{NEEDS_PYTHON[1]} 以上")
else:
    print(f"  ❌ Python {NEEDS_PYTHON[0]}.{NEEDS_PYTHON[1]} 以上が必要です（今は {platform.python_version()}）")
    ok = False

for name in NEEDS_PACKAGES:
    if importlib.util.find_spec(name):
        print(f"  ✅ パッケージ {name}")
    else:
        print(f"  ❌ パッケージ {name} が入っていません")
        ok = False

print()
print("このアプリは動きます" if ok else "このままでは、このアプリは動きません")
