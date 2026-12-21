# Ultimate IT Hands-on

IT全般を初級からSpecialistまで段階的に学べる、オープンな実践教材です（初級編を制作中）。

- **自分の手でファイルを作り、コードを打ち込んで**学びます。穴埋めではなく、毎回、自分で一から作ります。
- 答え合わせは、Claude Code との対話で行います（Claudeの有料プランが必要です）。
- 教材サイト：<https://takarakagei.github.io/ultimate-it-hands-on/>

## はじめ方

詳しい手順は、教材の「[00 学習の始め方](2-materials/lessons/beginner/00-start/index.md)」にあります。

まず、ブラウザでこのリポジトリをForkします（コマンドではなく、GitHubの画面で行います）。

1. <https://github.com/TakaraKagei/ultimate-it-hands-on> を開く。
2. 右上の「Fork」ボタンを押し、「Create fork」を押す。
3. ページ左上が「あなたのユーザー名 / ultimate-it-hands-on」になれば、Forkできている。

続けて、ターミナルで次を実行します。

```bash
# 1. 自分のFork（元のリポジトリではない）をcloneし、元の教材を upstream として登録する
git clone https://github.com/<あなたのユーザー名>/ultimate-it-hands-on.git
cd ultimate-it-hands-on
git remote add upstream https://github.com/TakaraKagei/ultimate-it-hands-on.git

# 2. 仮想環境を作り、必要なパッケージを入れる
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# （14章 AI・機械学習の演習を行うときだけ）pip install -r requirements-ml.txt
# （09章の発展レッスンで、選んだクラウドに合わせて）pip install -r requirements-aws.txt または requirements-gcp.txt

# 3. 作業フォルダをVS Codeで開く（ここでファイルを作っていく）
code 1-workspace

# 4. 演習の動作確認（作業フォルダの中で）
cd 1-workspace
python check.py B01-PROG-001-H1
```

## フォルダ構成

大きく3つに分かれています。学習者が触るのは、基本的に`1-workspace`だけです。

| パス | 内容 | 学習者は |
|---|---|---|
| [`1-workspace/`](1-workspace/) | **作業フォルダ**。自分でフォルダとファイルを作り、コードを書く場所。演習で使うデータと、動作確認の入口`check.py`、学習メモ`progress/`がある | VS Codeで開いて作業する |
| `2-materials/` | **教材**。`lessons/`（教材サイトの本文）、`answers/`（模範解答と答え合わせの観点）、`checks/`（動作確認のテスト）、`tools/`（検査スクリプト） | 教材サイトで読む（直接開かなくてよい） |
| `3-documents/` | **設計資料**。方針は [`3-documents/DECISIONS.md`](3-documents/DECISIONS.md) | 読まなくてよい |
| `.claude/` | Claude Code の設定（先生役 `tutor`、制作用 `authoring`） | — |

## 参加する

誤りの報告や改善の提案は [CONTRIBUTING.md](.github/CONTRIBUTING.md) をご覧ください。

## ライセンス

- 教材の文章・図：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja)（[LICENSE-CONTENT](LICENSE-CONTENT)）
- コード（演習コード・スクリプト・サイト設定など）：[MIT](LICENSE)

作者名（TakaraKagei）とライセンスを表示すれば、改変・再配布・商用利用を含めて自由に使えます。
