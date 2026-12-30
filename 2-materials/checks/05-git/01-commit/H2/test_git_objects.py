"""B01-GIT-001-H2 のチェック内容。"""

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
    """blobのハッシュ"""
    m = load("git_objects")
    assert m.blob_hash(b"hello\n") == "ce013625030ba8dba906f756967f9e9ca394464a", "見出しは b\"blob 6\\0\" のような形"
    assert m.blob_hash(b"") == "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391"


def test_2():
    """gitと同じ答え"""
    m = load("git_objects")
    repo = make_repo()
    content = (repo / "memo.txt").read_bytes()
    assert m.blob_hash(content) == git(repo, "hash-object", "memo.txt")


def test_3():
    """オブジェクトを読む"""
    m = load("git_objects")
    repo = make_repo()
    sha = git(repo, "hash-object", "memo.txt")
    assert m.read_object(repo, sha) == ("blob", "1行目\n2行目\n".encode())
