"""B01-OS-004-H2 のチェック内容。"""

import importlib.util
import os
import sys
from pathlib import Path

TARGET = Path(os.environ.get("UITHO_TARGET", Path(__file__).resolve().parents[1] / "starter"))


def load(name):
    sys.path.insert(0, str(TARGET))
    try:
        spec = importlib.util.spec_from_file_location(name, TARGET / f"{name}.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    finally:
        sys.path.remove(str(TARGET))

from pathlib import Path as _P

LOG = _P(__file__).resolve().parents[2] / "sandbox" / "logs" / "app.log"


def test_1_プロセスを起動して止める():
    m = load("proc")
    pid, running, code = m.start_and_stop()
    assert pid > 0
    assert running, "起動してすぐは、動いているはず"
    assert code is not None and code != 0, "terminate で止め、wait で終わるのを待とう"


def test_2_ログのレベルを数える():
    m = load("proc")
    assert m.count_levels(LOG) == {"INFO": 5, "WARN": 1, "ERROR": 1}
