"""B01-VIRT-003-H2 のチェック内容。"""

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

GOOD = ["FROM python:3.14-slim", "WORKDIR /app", "COPY requirements.txt .", "RUN pip install -r requirements.txt", "COPY app.py .", 'CMD ["python", "app.py"]']
BAD = ["FROM python:3.14-slim", "WORKDIR /app", "COPY . .", "RUN pip install -r requirements.txt", 'CMD ["python", "app.py"]']


def test_1():
    """ファイルを使う命令か"""
    m = load("layers")
    assert m.uses_changed_file("COPY app.py .", ["app.py"])
    assert not m.uses_changed_file("COPY requirements.txt .", ["app.py"])
    assert m.uses_changed_file("COPY . .", ["app.py"]), "COPY . . はフォルダの全部を使う"
    assert not m.uses_changed_file("RUN pip install -r requirements.txt", ["app.py"])


def test_2():
    """よい順番"""
    m = load("layers")
    assert m.rebuild_steps(GOOD, ["app.py"]) == [4, 5], "app.py を使う命令（4）と、その下（5）だけが作り直し"
    assert m.rebuild_steps(GOOD, ["requirements.txt"]) == [2, 3, 4, 5]


def test_3():
    """よくない順番"""
    m = load("layers")
    assert m.rebuild_steps(BAD, ["app.py"]) == [2, 3, 4], "COPY . . から下は、すべて作り直し"
    assert m.rebuild_steps(GOOD, []) == [], "何も変えなければ、すべてキャッシュを使う"
