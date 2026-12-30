---
id: B01-AIML-004
title: RAGとAIエージェント
level: 初級
area: AI・機械学習
required: true
time_min: 40
cost: 無料（Claudeの有料プランを使用）
env: [macOS, Linux, WSL2]
checked: 2026-12-21
versions:
  python: "3.14"
  claude-code: "2.1.353"
sources:
  - title: "Claude Docs：用語集"
    url: "https://platform.claude.com/docs/ja/about-claude/glossary"
  - title: "Model Context Protocol"
    url: "https://modelcontextprotocol.io/"
  - title: "Claude Code Docs：概要"
    url: "https://code.claude.com/docs/ja/overview"
---

# RAGとAIエージェント

## このページでできるようになること

- RAGの「資料を探す」「プロンプトに加える」部分を、自分でコードに書ける
- 資料が見つからないときに起きることと、その対策を説明できる
- AIエージェントが道具を使って作業を進める様子を観察し、説明できる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `14-aiml/04-rag/rag.py` | 自分で作る（`B01-AIML-004-H1`） |
| `14-aiml/04-rag/docs/` | 演習で使う資料 |

!!! mydiagram "今回の構成図"

    14章の最初に描いた自分の構成図（`14-aiml/01-ml/architecture.drawio`）を開いて、横に置こう。

    - 今回作るのは、図の「資料を検索して、LLMに渡す」ところ（RAG）です
    - 図のアプリからLLMへの矢印に、渡すもの（指示・資料・質問）を書きこもう

## まずイメージをつかもう

LLMは、学習していない情報（社内の決まり、新しいニュース）を知りません。そこで、質問に関係する資料を**検索**して、その資料をプロンプトに加えてから答えさせます。これが**RAG**（検索拡張生成）です。

```mermaid
flowchart LR
  Q["質問<br>有給休暇は何日前？"] --> S["検索<br>近い資料を探す"]
  D[("資料<br>docs/*.md")] --> S
  S --> P["プロンプトを作る<br>指示＋資料＋質問"]
  P --> L["LLM"] --> A["資料にもとづく答え"]
```

このページでは、検索とプロンプト作りを自分で書き、できたプロンプトをClaudeに渡して答えさせます。

## 仕組みを知ろう

### 近さの測り方

本物のRAGでは、文章を意味を表す数字の並び（**Embedding**、**ベクトル**）にして、意味の近さを測ることが多いです。この演習では、かんたんのために「同じ2文字の並びが、いくつ共通しているか」で近さを測ります。

```text
「有給休暇」→ {"有給", "給休", "休暇"}
```

`14-aiml/04-rag/docs/`には、架空の会社の3つの決まり（リモートワーク・経費・有給休暇）があります。

### AIエージェントとMCP

**AIエージェント**は、LLMが「考える → 道具（ツール）を使う → 結果を見る → また考える」をくり返して、目的に向かって自分で作業を進める仕組みです。この教材で使っているClaude Codeも、ファイルを読む・探す・コマンドを実行する、といった道具を使うAIエージェントです（15章）。

**MCP**（Model Context Protocol）は、AIエージェントと、外部の道具やデータ（データベース、Webサービスなど）をつなぐための共通の決まりの1つです。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>RAG | 資料を検索してプロンプトに加え、答えさせる方法 |
| <span class="term-star">★</span>AIエージェント | 道具を使いながら、自分で作業を進めるAI |
| ☆Embedding / ベクトル | 文章などを、意味を表す数字の並びにしたもの |
| ☆MCP | AIエージェントと外部の道具・データをつなぐ共通の決まり |

## 自分で書いてみよう　`B01-AIML-004-H1`

`score`は、質問と資料を2文字ずつの並びに分けて、共通するものを数えます。

```mermaid
flowchart TD
  Q["質問<br>有給休暇は何日前？"] --> QB["有給 給休 休暇 暇は …"]
  B["資料の本文"] --> BB["2文字の並びの集合"]
  QB -->|"&（両方にある）"| S["共通する数 ＝ score"]
  BB --> S
  S -->|"search：3つの資料を<br>点数の高い順に"| R["いちばん近い資料"]
```

`build_prompt`は、LLMに渡す文章を、次の順に組み立てます。

```mermaid
flowchart TB
  I["INSTRUCTION<br>次の資料だけを使って答えてください…"] --> D["資料（paid-leave.md）:<br>いちばん近い資料の本文"]
  D --> Q["質問: 有給休暇は何日前？"]
```

**作るファイル：** `14-aiml/04-rag/rag.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 14-aiml/04-rag
touch 14-aiml/04-rag/rag.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次の設計を見ながら、コードを一から自分で書きます（書き方は「[設計からプログラムを書こう](../04-prog/07-from-design.md)」で学びます）。

<!-- design:14-aiml/04-rag/rag.py -->
**`14-aiml/04-rag/rag.py`の設計**

ファイル全体は、次の形になります。`...  # 自分で書く`のところが、自分で中身を考えて書く部分です。それ以外は完成済みなので、このまま打ち込みます。インデント（字下げ）も、この形のとおりにします。必要なら、自分で小さな関数を足してもかまいません。

```python title="14-aiml/04-rag/rag.py（ファイル全体の形）"
"""RAG（資料を検索して、答えの材料をLLMに渡す）の、検索とプロンプト作りの部分。"""

import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent / "docs"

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
    ...  # 自分で書く


def search(question, docs_dir=DOCS):
    """docs_dir の中の .md ファイルを、質問に近い順に並べて (点数, ファイル名, 本文) のリストで返す。"""
    ...  # 自分で書く


def build_prompt(question, name, body):
    """LLMに渡すプロンプトを作る。INSTRUCTION・資料・質問の順に並べる。"""
    ...  # 自分で書く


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
```

`...`は「まだ書いていない」という印です（Pythonでは、何もしない値として扱われます）。書くときは、`...  # 自分で書く`の行を消して、そこに中身を書きます。

上から順に、何を書くかを確かめます。

1. ファイルの最初に、何をするファイルかを書きます（docstring）。例：`"""RAG（資料を検索して、答えの材料をLLMに渡す）の、検索とプロンプト作りの部分。"""`
2. 使うモジュールを読み込みます（形のいちばん上の`import`の行）。

3. 決まった値を、形のとおりに書きます。

4. 下準備の関数`bigrams`は、形のとおりに打ち込みます。

5. 次の関数を、**中身を自分で考えて**書きます。

    | 関数 | すること |
    |---|---|
    | `score(question, body)` | 質問と資料に、共通する2文字の並びがいくつあるかを返す。 |
    | `search(question, docs_dir=DOCS)` | `docs_dir` の中の `.md` ファイルを、質問に近い順に並べて (点数, ファイル名, 本文) のリストで返す。 |
    | `build_prompt(question, name, body)` | LLMに渡すプロンプトを作る。INSTRUCTION・資料・質問の順に並べる。 |

6. 最後に、動かして確かめる部分（`if __name__ == "__main__":`から下）を、形のとおりに打ち込みます。

**書き方のヒント**（迷ったときに読みます）

- `score`：`bigrams(question)` と `bigrams(body)` の両方にある並びの数を返す。ヒント：集合の & で、両方にあるものだけを取り出せる
- `search`：`sorted(docs_dir.glob("*.md"))` で資料のファイルを1つずつ取り出し、`read_text(encoding="utf-8")` で本文を読む。`score` で点数を求めて、`(点数, path.name, 本文)` を `results` に追加する
- `search`：点数の大きい順に並べて返す。ヒント：`sorted(results, reverse=True)`
- `build_prompt`：「INSTRUCTION」「空の行」「資料（ファイル名）:」「本文」「質問: 質問の文」を、この順に改行でつないだ文字列を返す。ヒント：`f"{INSTRUCTION}\n\n資料（{name}）:\n{body}\n質問: {question}"`
<!-- /design -->

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-AIML-004-H1
```

```text
✅ 1 点数を付ける
✅ 2 近い順に並べる
✅ 3 プロンプトを作る

合格：3/3。Claudeと答え合わせをしてみよう。
```

合格したら、3つの質問で試します。

```bash
python 14-aiml/04-rag/rag.py "有給休暇は何日前までに申請しますか？"
python 14-aiml/04-rag/rag.py "カフェで仕事をするときの注意は？"
python 14-aiml/04-rag/rag.py "社員食堂は何時から使えますか？"
```

1つ目の結果です。

```text
【検索の結果（共通する2文字の並びの数）】
   12  paid-leave.md
    3  remote-work.md
    2  expenses.md

【LLMに渡すプロンプト】
次の資料だけを使って、質問に答えてください。資料に書かれていないことは「資料にはありません」と答えてください。

資料（paid-leave.md）:
# 有給休暇の決まり（架空の会社の例）
…
質問: 有給休暇は何日前までに申請しますか？
```

3つ目（社員食堂）では、3つの資料の点数がすべて2になり、関係のない資料が選ばれます。

## Claudeに答えさせよう　`B01-AIML-004-H2`

作ったプロンプトを、`claude -p`（答えを表示して終わるモード）に渡します。`--prompt-only`を付けると、プロンプトだけが表示されます。資料はすべて架空のものなので、送っても問題ありません。

```bash
python 14-aiml/04-rag/rag.py "有給休暇は何日前までに申請しますか？" --prompt-only | claude -p
python 14-aiml/04-rag/rag.py "社員食堂は何時から使えますか？" --prompt-only | claude -p
```

制作時に実行したときの答えの例です（答えの文は、実行するたびに変わります）。

```text
休む日の3日前までに、勤怠システムで申請します。
…
資料にはありません。

この資料（remote-work.md）に書かれているのはリモートワークの決まりだけで、社員食堂の利用時間については触れられていません。
```

**確認：** 1つ目では資料にもとづいた答えが、2つ目では「資料にはありません」が返ってくれば成功です。

!!! warning "本物の資料を送るときは"

    仕事の資料や個人情報を、許可なくAIに送ってはいけません（SEC-004）。この演習の資料は架空のものです。

!!! question "考えてみよう　`B01-AIML-004-Q1`"

    社員食堂の質問では、検索で関係のない資料が選ばれました。それでもClaudeが「資料にはありません」と答えられたのは、プロンプトのどの部分のおかげでしょうか。もし、その一文がなかったら、どんな答えが返ってくるおそれがあるでしょうか。

## AIエージェントを観察しよう　`B01-AIML-004-H3`

Claude Codeで、ファイルの場所を教えずに質問します。

```text
1-workspace/14-aiml/04-rag の中の資料から、経費は何日以内に精算するか調べて、どのファイルに書いてあったかも教えてください。
```

答えが返ってくるまでの画面を見て、Claudeが使った道具（ファイルの一覧を見る、ファイルを読む、など）を順番にメモします。

**確認：** Claudeが道具を使った順番と、それぞれで何を知ったかをこの章のノート（`progress/note_14.md`）に書けたら成功です。

!!! question "考えてみよう　`B01-AIML-004-Q2`"

    あなたが書いた`rag.py`と、H3で観察したClaude Codeは、どちらも「資料を探して答える」ことをしました。2つの違いは何でしょうか。「どの資料を読むか、誰が・どうやって決めたか」に注目して説明してください。

## Claudeと答え合わせしよう

```text
B01-AIML-004-Q2
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - RAGは、資料を検索してプロンプトに加え、資料にもとづいて答えさせる
    - 検索で正しい資料が見つかるとは限らない。「分からないときは分からないと言う」指示が大事
    - AIエージェントは、自分で道具を選んで使い、結果を見ながら作業を進める

!!! next "次のレベル"

    中級では、Embeddingを使った本物の検索でRAGを作り、MCPで外部の道具をClaude Codeにつなぎます。
