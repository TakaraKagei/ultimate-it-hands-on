"""B01-PROG-003-H1 のチェック内容。"""

import os
import subprocess
import sys
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
TASK = TARGET / "task.py"
ORIGINAL = 'cart = ["りんご", "みかん", "バナナ", "みかん"]'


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
    """合計が正しい"""
    out = run_source(TASK.read_text(encoding="utf-8")).stdout
    assert "合計: 410 円" in out, "合計は 150 + 80 + 100 + 80 = 410 円のはずです"


def test_3():
    """個数が正しい"""
    out = run_source(TASK.read_text(encoding="utf-8")).stdout
    for expected in ["りんご × 1", "みかん × 2", "バナナ × 1"]:
        assert expected in out, f"「{expected}」が表示されていません"


def test_4():
    """かごの中身を変えても正しく動く"""
    source = TASK.read_text(encoding="utf-8")
    assert ORIGINAL in source, "「cart = [...]」の行は変えずに残してください"
    out = run_source(source.replace(ORIGINAL, 'cart = ["バナナ", "バナナ", "バナナ"]', 1)).stdout
    assert "合計: 300 円" in out and "バナナ × 3" in out, "かごの中身を変えると正しく計算できません。数字を直接書いていないか確認しよう"
