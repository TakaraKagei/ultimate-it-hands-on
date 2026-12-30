"""B01-PROG-002-H1 のチェック内容。"""

import os
import subprocess
import sys
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
TASK = TARGET / "task.py"
ORIGINAL = "scores = [92, 55, 78, 60, 31]"


def run_source(source: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-c", source], capture_output=True, text=True, timeout=10, cwd=TARGET)


def last_error_line(stderr: str) -> str:
    lines = [line for line in stderr.strip().splitlines() if line.strip()]
    return lines[-1] if lines else ""


def test_1():
    """エラーなく動く"""
    result = run_source(TASK.read_text(encoding="utf-8"))
    assert result.returncode == 0, "task.py を実行するとエラーになります → " + last_error_line(result.stderr)


def test_2():
    """評価が正しい"""
    out = run_source(TASK.read_text(encoding="utf-8")).stdout
    for expected in ["92 点: よくできました", "55 点: もう少し", "78 点: 合格", "60 点: 合格", "31 点: もう少し"]:
        assert expected in out, f"「{expected}」が表示されていません。境目の点数（80点・60点ちょうど）の扱いも確認しよう"


def test_3():
    """合格した人数が正しい"""
    out = run_source(TASK.read_text(encoding="utf-8")).stdout
    assert "合格した人数: 3 人" in out, f"合格した人数は3人のはずです。表示：{out.strip().splitlines()[-1:] }"


def test_4():
    """点数を変えても正しく動く"""
    source = TASK.read_text(encoding="utf-8")
    assert ORIGINAL in source, f"「{ORIGINAL}」の行は変えずに残してください"
    out = run_source(source.replace(ORIGINAL, "scores = [80, 79, 59, 100]", 1)).stdout
    for expected in ["80 点: よくできました", "79 点: 合格", "59 点: もう少し", "100 点: よくできました", "合格した人数: 3 人"]:
        assert expected in out, f"点数を変えたとき「{expected}」が表示されません。数字を直接書かず、条件で判定できているか確認しよう"
