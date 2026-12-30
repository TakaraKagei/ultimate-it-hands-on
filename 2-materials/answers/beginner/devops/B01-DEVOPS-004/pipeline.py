"""第3部のまとめ：テストに合格したときだけ、アプリをリリース（配布用のフォルダへコピー）するパイプライン。

  ① チェック（テストなど）を順に実行 → ② すべて合格なら、新しい版としてリリース → ③ 失敗なら止める
  リリースした版は releases/v1, v2, … に残し、current.txt に「今どの版か」を書く（戻すのも簡単）
"""
import shutil
import subprocess
import sys
from pathlib import Path

APP = Path("10-devops/01-cicd/app")              # リリースするアプリ（DEVOPS-001 で使ったもの）
RELEASES = Path("10-devops/04-review/releases")  # リリース先


def run_checks(commands):
    """コマンドを順に実行する。すべて成功なら True。1つでも失敗したら、そこで止めて False。"""
    for command in commands:
        print(f"▶ {' '.join(command)}", flush=True)
        # TODO 1: subprocess.run(command) で実行し、終了コード（returncode）が 0 でなければ False を返そう
        if subprocess.run(command).returncode != 0:
            return False
    return True


def next_version(releases):
    """次の版の名前（v1, v2, …）を返す。"""
    releases.mkdir(parents=True, exist_ok=True)
    numbers = [int(p.name[1:]) for p in releases.iterdir() if p.is_dir() and p.name.startswith("v")]
    # TODO 2: 今ある番号の最大＋1（何もなければ1）を使って、"v3" のような名前を返そう
    if not numbers:                          # まだ1つもリリースしていなければ v1
        return "v1"
    return f"v{max(numbers) + 1}"


def release(app, releases):
    """app を releases/<次の版> にコピーし、current.txt に版の名前を書く。版の名前を返す。"""
    version = next_version(releases)
    # TODO 3: shutil.copytree で app を releases / version にコピーし、
    #         releases / "current.txt" に version を書き込もう
    shutil.copytree(app, releases / version, ignore=shutil.ignore_patterns("__pycache__"))
    (releases / "current.txt").write_text(version, encoding="utf-8")
    return version


if __name__ == "__main__":
    checks = [
        [sys.executable, "-m", "py_compile", str(APP / "calc.py")],
        [sys.executable, "-m", "pytest", "-q", str(APP)],
    ]
    if run_checks(checks):
        version = release(APP, RELEASES)
        print(f"✅ すべてのチェックに合格したので、{version} をリリースしました")
    else:
        print("❌ チェックに失敗したので、リリースしませんでした")
        sys.exit(1)
