"""B01-GIT-002-H2 のチェック内容。"""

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

import subprocess
import tempfile


def git(repo, *args):
    env = {**os.environ, "GIT_AUTHOR_NAME": "Test", "GIT_AUTHOR_EMAIL": "test@example.com",
           "GIT_COMMITTER_NAME": "Test", "GIT_COMMITTER_EMAIL": "test@example.com"}
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True, env=env).stdout.strip()


def make_repo():
    repo = Path(tempfile.mkdtemp())
    git(repo, "init", "-q", "-b", "main")
    (repo / "memo.txt").write_text("1行目\n", encoding="utf-8")
    git(repo, "add", "memo.txt")
    git(repo, "commit", "-q", "-m", "最初のコミット")
    (repo / "memo.txt").write_text("1行目\n2行目\n", encoding="utf-8")
    git(repo, "commit", "-q", "-am", "2行目を追加")
    git(repo, "branch", "feature")
    return repo


def test_1():
    """今いるブランチ"""
    m = load("git_peek")
    repo = make_repo()
    assert m.current_branch(repo) == "main"
    git(repo, "switch", "-q", "feature")
    assert m.current_branch(repo) == "feature"


def test_2():
    """ブランチが指すコミット"""
    m = load("git_peek")
    repo = make_repo()
    assert m.branch_commit(repo, "main") == git(repo, "rev-parse", "main")
    assert m.branch_commit(repo, "feature") == git(repo, "rev-parse", "main"), "作ったばかりのブランチは、同じコミットを指す"


def test_3():
    """履歴をたどる"""
    m = load("git_peek")
    repo = make_repo()
    messages = [message for sha, message in m.log(repo, "main")]
    assert messages == ["2行目を追加", "最初のコミット"], "parent をたどって、最初のコミットまで戻ろう"
