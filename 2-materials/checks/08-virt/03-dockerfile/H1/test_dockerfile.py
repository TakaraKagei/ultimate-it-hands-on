"""B01-VIRT-003-H1 のチェック内容。

Dockerがなくても確かめられるように、Dockerfileの書き方を読み取って確認する。
（実際にイメージを作れるかは、Dockerを入れた環境で docker build を実行して確かめる）
"""

import os
import shlex
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）


def instructions():
    """コメントと空行を除いた (命令, 引数) のリストを返す。"""
    result = []
    for line in (TARGET / "Dockerfile").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        name, _, args = line.partition(" ")
        result.append((name.upper(), args.strip()))
    return result


def test_1():
    """書きかけが残っていない"""
    assert all(name != "____" for name, _ in instructions()), "Dockerfile に ____ が残っています"


def test_2():
    """もとにするイメージ"""
    ins = instructions()
    assert ins and ins[0][0] == "FROM", "Dockerfile の最初の命令は FROM にしよう"
    assert ins[0][1] == "python:3.14-slim", f"FROM には python:3.14-slim を指定しよう（今は「{ins[0][1]}」）"


def test_3():
    """app.py をコピーしている"""
    copies = [shlex.split(args) for name, args in instructions() if name == "COPY"]
    assert copies, "COPY 命令がありません"
    assert any(c[:-1] == ["app.py"] and c[-1] in (".", "./", "/app", "/app/", "/app/app.py") for c in copies), "app.py を作業フォルダ（. または /app）にコピーしよう"


def test_4():
    """起動するコマンド"""
    cmds = [args for name, args in instructions() if name == "CMD"]
    assert cmds, "CMD 命令がありません"
    assert cmds[-1].replace(" ", "") == '["python","app.py"]', f'CMD は ["python", "app.py"] と書こう（今は {cmds[-1]}）'
