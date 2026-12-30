"""B01-DEVOPS-003-H2 のチェック内容。"""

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

DESIRED = {"web": {"size": "small"}, "db": {"size": "large"}, "cache": {"size": "small"}}
CURRENT = {"web": {"size": "small"}, "db": {"size": "small"}, "old-server": {"size": "small"}}


def test_1():
    """計画を立てる"""
    m = load("mini_iac")
    assert m.plan(DESIRED, CURRENT) == [("+", "cache"), ("~", "db"), ("-", "old-server")]


def test_2():
    """同じなら何もしない"""
    m = load("mini_iac")
    assert m.plan(DESIRED, DESIRED) == [], "あるべき姿と今が同じなら、計画は空"


def test_3():
    """実行する"""
    m = load("mini_iac")
    actions = m.plan(DESIRED, CURRENT)
    new_state = m.apply(DESIRED, CURRENT, actions)
    assert new_state == DESIRED, "実行すると、今の状態があるべき姿と同じになる"
    assert CURRENT["db"] == {"size": "small"}, "元の current は変えずに、新しい状態を返そう"
