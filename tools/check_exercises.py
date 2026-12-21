"""演習（exercises/）を検査するスクリプト。

モード:
  （指定なし） 制作者向け。すべての演習について、
               - 模範解答（solution）が check.py に合格する
               - 雛形（starter）が check.py に不合格になる
               を確かめる。
  --changed BASE_REF
               学習者向け。BASE_REF から変更された演習だけ、
               学習者の starter が check.py に合格するかを確かめる。

使い方:
    python tools/check_exercises.py
    python tools/check_exercises.py --changed origin/main
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def run_check(exercise_dir: Path, target: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(exercise_dir / "check.py")],
        capture_output=True, text=True, timeout=120,
        env={**os.environ, "UITHO_TARGET": str(target)},
    )


def starter_of(exercise_dir: Path) -> Path:
    """学習者が書き換える場所。exercise.yml の starter（リポジトリからのパス）、なければ starter/。"""
    meta = yaml.safe_load((exercise_dir / "exercise.yml").read_text(encoding="utf-8"))
    return ROOT / meta["starter"] if meta.get("starter") else exercise_dir / "starter"


def all_exercises() -> list[Path]:
    return sorted(p.parent for p in (ROOT / "exercises").rglob("exercise.yml"))


def changed_exercises(base: str) -> list[Path]:
    out = subprocess.run(
        ["git", "diff", "--name-only", f"{base}...HEAD"],
        capture_output=True, text=True, check=True, cwd=ROOT,
    ).stdout.split()
    dirs = set()
    for name in out:
        path = (ROOT / name).resolve()
        for exercise in all_exercises():
            if exercise in path.parents or starter_of(exercise) in path.parents:
                dirs.add(exercise)
    return sorted(dirs)


def author_mode() -> int:
    failures = 0
    for ex in all_exercises():
        meta = yaml.safe_load((ex / "exercise.yml").read_text(encoding="utf-8"))
        rel = ex.relative_to(ROOT)
        solution = ROOT / meta["solution"]
        ok_solution = run_check(ex, solution).returncode == 0
        ok_starter_fails = run_check(ex, starter_of(ex)).returncode != 0
        if ok_solution and ok_starter_fails:
            print(f"✅ {meta['id']}（{rel}）")
        else:
            failures += 1
            if not ok_solution:
                print(f"❌ {meta['id']}: 模範解答 {meta['solution']} が check.py に合格しません")
            if not ok_starter_fails:
                print(f"❌ {meta['id']}: 雛形 {starter_of(ex).relative_to(ROOT)} が最初から check.py に合格してしまいます")
    return 1 if failures else 0


def learner_mode(base: str) -> int:
    targets = changed_exercises(base)
    if not targets:
        print("変更された演習はありません。")
        return 0
    failures = 0
    for ex in targets:
        result = run_check(ex, starter_of(ex))
        print(f"===== {ex.relative_to(ROOT)} =====")
        print(result.stdout)
        failures += result.returncode != 0
    return 1 if failures else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--changed", metavar="BASE_REF")
    args = parser.parse_args()
    sys.exit(learner_mode(args.changed) if args.changed else author_mode())
