"""RAG（検索して、答えの材料をLLMに渡す）の「検索」の部分を体験するプログラム。

本物のRAGでは、文章を数字の並び（Embedding）にして意味の近さを測ります。
このプログラムでは、かんたんのために「同じ2文字の並びが、いくつ共通しているか」で近さを測ります。
LLMには接続しません。作ったプロンプトを表示するだけです。

使い方:
    python exercises/beginner/aiml/003/rag_demo.py "質問の文"
"""

import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent / "docs"


def bigrams(text):
    """文章を、2文字ずつの並びの集合にする。例：「休暇」→ {"休暇"}、「有給休暇」→ {"有給", "給休", "休暇"}"""
    text = "".join(text.split())
    return {text[i:i + 2] for i in range(len(text) - 1)}


def search(question):
    """質問にいちばん近い文書を探して、(点数, ファイル名, 本文) を返す。"""
    q = bigrams(question)
    results = []
    for path in sorted(DOCS.glob("*.md")):
        body = path.read_text(encoding="utf-8")
        score = len(q & bigrams(body))
        results.append((score, path.name, body))
    return sorted(results, reverse=True)


if __name__ == "__main__":
    question = sys.argv[1] if len(sys.argv) > 1 else "有給休暇は何日前までに申請しますか？"
    results = search(question)

    print("【検索の結果（共通する2文字の並びの数）】")
    for score, name, _ in results:
        print(f"  {score:3d}  {name}")

    _, name, body = results[0]
    print()
    print("【LLMに渡すプロンプト】")
    print("次の資料だけを使って、質問に答えてください。資料に書かれていないことは「資料にはありません」と答えてください。")
    print()
    print(f"資料（{name}）:")
    print(body)
    print(f"質問: {question}")
