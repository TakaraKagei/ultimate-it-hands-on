"""B01-DEVOPS-004-H1 のチェック内容。"""

import importlib.util
import os
import sys
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）


def load(name):
    sys.path.insert(0, str(TARGET))
    try:
        spec = importlib.util.spec_from_file_location(name, TARGET / f"{name}.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    finally:
        sys.path.remove(str(TARGET))

import sys as _sys
import tempfile


def test_1():
    """チェックを順に実行する"""
    m = load("pipeline")
    ok = [_sys.executable, "-c", "pass"]
    ng = [_sys.executable, "-c", "import sys; sys.exit(1)"]
    assert m.run_checks([ok, ok]) is True
    assert m.run_checks([ok, ng, ok]) is False, "失敗したところで止めて False"


def test_2():
    """次の版の名前"""
    m = load("pipeline")
    folder = Path(tempfile.mkdtemp())
    assert m.next_version(folder) == "v1"
    (folder / "v1").mkdir()
    (folder / "v2").mkdir()
    assert m.next_version(folder) == "v3"


def test_3():
    """リリースする"""
    m = load("pipeline")
    app = Path(tempfile.mkdtemp())
    (app / "calc.py").write_text("x = 1\n")
    releases = Path(tempfile.mkdtemp()) / "releases"
    assert m.release(app, releases) == "v1"
    assert m.release(app, releases) == "v2"
    assert (releases / "v2" / "calc.py").exists()
    assert (releases / "current.txt").read_text().strip() == "v2", "current.txt に今の版を書こう"
