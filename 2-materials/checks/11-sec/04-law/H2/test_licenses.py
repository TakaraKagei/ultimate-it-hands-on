"""B01-SEC-004-H2 のチェック内容。"""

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

def test_1():
    """ライセンスを読む"""
    m = load("licenses")
    assert m.license_of("pytest") == "MIT"
    assert m.license_of("PyYAML") in ("MIT", "MIT License"), "Classifier からも読めるようにしよう"


def test_2():
    """requirementsを読む"""
    m = load("licenses")
    import tempfile
    p = Path(tempfile.mkdtemp()) / "req.txt"
    p.write_text("# コメント\nzensical==0.1.7\n\npytest==9.2.0\n", encoding="utf-8")
    assert m.read_requirements(p) == ["zensical", "pytest"]
