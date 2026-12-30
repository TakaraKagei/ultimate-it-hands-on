"""B01-AIML-004-H1 のチェック内容。"""

import importlib.util
import os
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
HERE = TARGET
DOCS = HERE / "docs"


def load():
    spec = importlib.util.spec_from_file_location("rag", TARGET / "rag.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_1():
    """点数を付ける"""
    m = load()
    assert m.score("有給休暇", "有給休暇は10日") == 3, "「有給」「給休」「休暇」の3つが共通するはず"
    assert m.score("社員食堂", "有給休暇は10日") == 0, "共通する並びがなければ 0"


def test_2():
    """近い順に並べる"""
    m = load()
    results = m.search("有給休暇は何日前までに申請しますか？", DOCS)
    assert results is not None and len(results) == 3, "3つの資料すべての結果を返そう"
    names = [name for _, name, _ in results]
    assert names[0] == "paid-leave.md", f"いちばん上は paid-leave.md のはず：{names}"
    points = [p for p, _, _ in results]
    assert points == sorted(points, reverse=True), f"点数の大きい順に並べよう：{points}"


def test_3():
    """プロンプトを作る"""
    m = load()
    prompt = m.build_prompt("質問A", "doc.md", "本文B\n")
    assert prompt is not None, "build_prompt が何も返していません"
    assert prompt.startswith(m.INSTRUCTION), "最初に INSTRUCTION（指示）を入れよう"
    assert "資料（doc.md）:\n本文B" in prompt, "資料のファイル名と本文を入れよう"
    assert prompt.rstrip().endswith("質問: 質問A"), "最後に「質問: 」と質問の文を入れよう"
