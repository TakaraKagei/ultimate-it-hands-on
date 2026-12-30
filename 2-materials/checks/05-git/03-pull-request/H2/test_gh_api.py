"""B01-GIT-003-H2 のチェック内容。"""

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


FORK = {"full_name": "you/ultimate-it-hands-on", "default_branch": "main", "fork": True,
        "parent": {"full_name": "owner/ultimate-it-hands-on"}, "stargazers_count": 0}
ORIGINAL = {"full_name": "owner/ultimate-it-hands-on", "default_branch": "main", "fork": False}


def test_1():
    """リポジトリの情報"""
    m = load("gh_api")
    assert m.summarize_repo(FORK) == {"name": "you/ultimate-it-hands-on", "default_branch": "main",
                                      "is_fork": True, "parent": "owner/ultimate-it-hands-on"}
    assert m.summarize_repo(ORIGINAL)["parent"] is None, "Fork でないときは parent が None"


def test_2():
    """プルリクエストを数える"""
    m = load("gh_api")
    pulls = [{"state": "open", "merged_at": None},
             {"state": "closed", "merged_at": "2026-12-21T01:00:00Z"},
             {"state": "closed", "merged_at": "2026-12-21T02:00:00Z"},
             {"state": "closed", "merged_at": None}]
    assert m.count_pulls(pulls) == {"open": 1, "merged": 2, "closed": 1}
