# Ultimate IT Hands-on

IT全般を初級からSpecialistまで段階的に学べる、オープンな実践教材です（初級編を制作中）。

- **読む・考える・手を動かす**をくり返して学びます。
- 答え合わせは、Claude Code との対話で行います（Claudeの有料プランが必要です）。
- 教材サイト：<https://takarakagei.github.io/ultimate-it-hands-on/>

## はじめ方

詳しい手順は、教材の「[00 学習の始め方](docs/beginner/00-start/index.md)」にあります。

```bash
# 1. このリポジトリを自分のアカウントにForkしてから、Forkをcloneする
git clone https://github.com/<あなたのユーザー名>/ultimate-it-hands-on.git
cd ultimate-it-hands-on

# 2. 教材サイトをローカルで起動する
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
zensical serve          # http://localhost:8000 を開く

# （14章 AI・機械学習の演習を行うときだけ）追加のパッケージを入れる
pip install -r requirements-ml.txt
```

## フォルダ構成

| パス | 内容 |
|---|---|
| `docs/` | 教材本文（Markdown） |
| `exercises/` | 演習の雛形・不具合調査・動作確認スクリプト |
| `answers/` | 模範解答と答え合わせの観点（Claudeが答え合わせに使う） |
| `progress/` | 自分の学習メモ（GitHubには送られません） |
| `spec/` | 設計資料（まず [`spec/DECISIONS.md`](spec/DECISIONS.md)） |
| `tools/` | 教材の検査スクリプト |
| `.claude/` | Claude Code の設定（先生役 `tutor`、制作用 `authoring`） |

## 参加する

誤りの報告や改善の提案は [CONTRIBUTING.md](CONTRIBUTING.md) をご覧ください。

## ライセンス

- 教材の文章・図：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja)（[LICENSE-CONTENT](LICENSE-CONTENT)）
- コード（演習コード・スクリプト・サイト設定など）：[MIT](LICENSE)

作者名（TakaraKagei）とライセンスを表示すれば、改変・再配布・商用利用を含めて自由に使えます。
