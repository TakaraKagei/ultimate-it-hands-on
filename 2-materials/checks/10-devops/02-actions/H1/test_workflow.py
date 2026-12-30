"""B01-DEVOPS-002-H1 のチェック内容。ワークフローのYAMLを読み取って、書き方を確かめる。"""

import os
from pathlib import Path

import yaml

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
FILE = TARGET / "python-tests.yml"


def load():
    text = FILE.read_text(encoding="utf-8")
    assert "____" not in text, "python-tests.yml に ____ が残っています"
    try:
        return yaml.safe_load(text)
    except yaml.YAMLError as error:
        raise AssertionError(f"YAMLとして読み込めません。インデント（字下げ）を確認しよう → {error}")


def test_1():
    """YAMLとして読み込める"""
    assert isinstance(load(), dict), "ワークフローの中身が空か、形がおかしいです"


def test_2():
    """push と pull_request で動く"""
    data = load()
    # YAML 1.1 では on が True と読まれるため、両方を見る
    trigger = data.get("on", data.get(True))
    assert isinstance(trigger, dict), "on: の下に push: と pull_request: を書こう"
    assert "push" in trigger and "pull_request" in trigger, f"push と pull_request の両方が必要です（今は {list(trigger)}）"


def test_3():
    """ubuntuで動く"""
    job = (load().get("jobs") or {}).get("test") or {}
    assert job.get("runs-on") == "ubuntu-latest", "jobs の test に runs-on: ubuntu-latest を書こう（steps と同じ字下げ）"


def test_4():
    """テストを実行する"""
    job = (load().get("jobs") or {}).get("test") or {}
    runs = [step.get("run", "") for step in job.get("steps") or [] if isinstance(step, dict)]
    assert any("pytest" in r and "1-workspace/10-devops/02-actions/app" in r for r in runs), "最後の手順で python -m pytest 1-workspace/10-devops/02-actions/app を実行しよう"
    assert runs and "pytest" in runs[-1], "テストは、パッケージを入れた後（最後の手順）に実行しよう"
