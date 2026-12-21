"""RAG（資料を検索して、答えの材料をLLMに渡す）の、検索とプロンプト作りの部分。

本物のRAGでは、文章を数字の並び（Embedding）にして意味の近さを測ります。
ここでは、かんたんのために「同じ2文字の並びが、いくつ共通しているか」で近さを測ります。

使い方:
    python exercises/beginner/aiml/004/starter/rag.py "質問の文"
    python exercises/beginner/aiml/004/starter/rag.py "質問の文" --prompt-only   # プロンプトだけを表示
"""

import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"

INSTRUCTION = (
    "次の資料だけを使って、質問に答えてください。"
    "資料に書かれていないことは「資料にはありません」と答えてください。"
)


def bigrams(text):
    """文章を、2文字ずつの並びの集合にする（完成済み）。例：「有給休暇」→ {"有給", "給休", "休暇"}"""
    text = "".join(text.split())
    return {text[i:i + 2] for i in range(len(text) - 1)}


def score(question, body):
    """質問と資料に、共通する2文字の並びがいくつあるかを返す。"""
    # TODO 1: bigrams(question) と bigrams(body) の両方にある並びの数を返そう
    #         ヒント：集合の & で、両方にあるものだけを取り出せる
    return len(bigrams(question) & bigrams(body))


def search(question, docs_dir=DOCS):
    """docs_dir の中の .md ファイルを、質問に近い順に並べて (点数, ファイル名, 本文) のリストで返す。"""
    results = []
    for path in sorted(docs_dir.glob("*.md")):
        body = path.read_text(encoding="utf-8")
        # TODO 2: score で点数を求めて、(点数, ファイル名, 本文) を results に追加しよう
        results.append((score(question, body), path.name, body))
    # TODO 3: 点数の大きい順に並べて返そう
    #         ヒント：sorted(results, reverse=True)
    return sorted(results, reverse=True)


def build_prompt(question, name, body):
    """LLMに渡すプロンプトを作る。INSTRUCTION・資料・質問の順に並べる。"""
    # TODO 4: 次の形の文字列を返そう（f文字列を使う）
    #   INSTRUCTION
    #   （空行）
    #   資料（ファイル名）:
    #   本文
    #   質問: 質問の文
    return f"{INSTRUCTION}\n\n資料（{name}）:\n{body}\n質問: {question}"


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--prompt-only"]
    question = args[0] if args else "有給休暇は何日前までに申請しますか？"
    results = search(question)
    if "--prompt-only" in sys.argv:
        _, name, body = results[0]
        print(build_prompt(question, name, body))
        sys.exit(0)
    print("【検索の結果（共通する2文字の並びの数）】")
    for points, name, _ in results:
        print(f"  {points:3d}  {name}")
    _, name, body = results[0]
    print()
    print("【LLMに渡すプロンプト】")
    print(build_prompt(question, name, body))
