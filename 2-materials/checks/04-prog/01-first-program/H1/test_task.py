"""B01-PROG-001-H1 のチェック内容。"""

import os
import subprocess
import sys
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
TASK = TARGET / "task.py"


def run_source(source: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-c", source],
        capture_output=True, text=True, timeout=10, cwd=TARGET,
    )


def last_error_line(stderr: str) -> str:
    lines = [line for line in stderr.strip().splitlines() if line.strip()]
    return lines[-1] if lines else ""


def test_1():
    """エラーなく動く"""
    result = run_source(TASK.read_text(encoding="utf-8"))
    assert result.returncode == 0, (
        "task.py を実行するとエラーになります → " + last_error_line(result.stderr)
    )


def test_2():
    """税込み合計が正しい"""
    result = run_source(TASK.read_text(encoding="utf-8"))
    assert "税込み合計: 396 円" in result.stdout, (
        f"「税込み合計: 396 円」と表示されるはずですが、表示は「{result.stdout.strip()}」でした"
    )


def test_3():
    """値段を変えても正しく計算できる"""
    source = TASK.read_text(encoding="utf-8")
    assert "price = 120" in source, "「price = 120」の行は変えずに残してください"
    result = run_source(source.replace("price = 120", "price = 250", 1))
    assert "税込み合計: 825 円" in result.stdout, (
        "price を 250 に変えると 825 円になるはずです。"
        "答えの数字を直接書かずに、変数を使って計算できているか確認しよう"
    )
