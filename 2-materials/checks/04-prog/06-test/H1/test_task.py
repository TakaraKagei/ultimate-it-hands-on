"""B01-PROG-006-H1 のチェック内容。

学習者が書いたテスト（test_grade.py）が、
- 正しい grade では合格し、
- わざと壊した grade（境目や範囲チェックの間違い）では不合格になる
かを確かめる。
"""

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
GRADE = (Path(__file__).resolve().parent / "grade_correct.py").read_text(encoding="utf-8")   # 正しい grade


def run_tests_with(grade_source: str) -> subprocess.CompletedProcess:
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(TARGET / "test_grade.py", Path(tmp) / "test_grade.py")
        (Path(tmp) / "grade.py").write_text(grade_source, encoding="utf-8")
        return subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "test_grade.py"],
            capture_output=True, text=True, timeout=30, cwd=tmp,
        )


def test_1():
    """正しいgradeでテストが合格する"""
    result = run_tests_with(GRADE)
    assert result.returncode == 0, "正しい grade.py なのに、あなたのテストが不合格になります。____ が残っていないか、期待する値が正しいか確認しよう"


def require_correct_tests_pass():
    assert run_tests_with(GRADE).returncode == 0, "まず「正しいgradeでテストが合格する」を合格させよう"


def test_2():
    """境目の間違いを見つけられる"""
    require_correct_tests_pass()
    broken = GRADE.replace("score >= 80", "score > 80")
    assert run_tests_with(broken).returncode != 0, "80点をBと判定する間違った grade でも、テストが合格してしまいます。境目（80点ちょうど）を確かめよう"


def test_3():
    """もう1つの境目の間違いを見つけられる"""
    require_correct_tests_pass()
    broken = GRADE.replace("score >= 60", "score >= 59")
    assert run_tests_with(broken).returncode != 0, "59点をCと判定する間違った grade でも、テストが合格してしまいます。59点も確かめよう"


def test_4():
    """範囲チェックの間違いを見つけられる"""
    require_correct_tests_pass()
    broken = GRADE.replace("score < 0 or score > 100", "score > 100")
    assert run_tests_with(broken).returncode != 0, "マイナスの点数を受け付けてしまう grade でも、テストが合格してしまいます。-1 で ValueError を確かめよう"
