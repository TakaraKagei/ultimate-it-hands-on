"""B01-DEVOPS-002-H1 の動作確認スクリプト。

使い方（教材のフォルダで実行）:
    python exercises/beginner/devops/002/check.py

このスクリプトは「プログラムが正しく動くか」を確かめます。
理解できているかどうかは、Claudeとの答え合わせで確かめましょう。
（チェックの中身は tests/ フォルダにあります。pytest でも実行できます）
"""

import importlib.util
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
os.environ.setdefault("UITHO_TARGET", str(HERE / "starter"))

passed = 0
failed = 0
for test_file in sorted((HERE / "tests").glob("test_*.py")):
    spec = importlib.util.spec_from_file_location(test_file.stem, test_file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for name in sorted(n for n in dir(module) if n.startswith("test_")):
        label = name.removeprefix("test_").replace("_", " ", 1).replace("_", "")
        try:
            getattr(module, name)()
        except AssertionError as error:
            failed += 1
            print(f"❌ {label}\n   → {error}")
        except Exception as error:  # ____ が残っているなど、プログラム自体がエラーになった場合
            failed += 1
            print(f"❌ {label}\n   → プログラムがエラーで止まりました：{type(error).__name__}: {error}")
        else:
            passed += 1
            print(f"✅ {label}")

print()
if failed == 0:
    print(f"合格：{passed}/{passed}。Claudeと答え合わせをしてみよう。")
else:
    print(f"合格：{passed}/{passed + failed}。❌ のメッセージを読んで、直してからもう一度実行しよう。")
sys.exit(1 if failed else 0)
