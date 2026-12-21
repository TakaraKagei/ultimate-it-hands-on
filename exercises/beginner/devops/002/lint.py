"""ワークフローのYAMLファイルを読み込めるか確かめる。

使い方:
    python exercises/beginner/devops/002/lint.py ファイルのパス
"""

import sys
from pathlib import Path

import yaml

path = Path(sys.argv[1])
try:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
except yaml.YAMLError as error:
    print(f"❌ {path} をYAMLとして読み込めません")
    print(error)
    sys.exit(1)

print(f"✅ {path} をYAMLとして読み込めました")
for name, job in (data.get("jobs") or {}).items():
    for i, step in enumerate(job.get("steps") or [], start=1):
        print(f"   ジョブ {name} の手順{i}: {step}")
