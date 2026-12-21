# Ultimate IT Hands-on

IT全般を初級からSpecialistまで段階的に学べる、オープンな実践教材のリポジトリ。教材本文は日本語。

## 役割の切り替え

このリポジトリでは、Claude Code を2つの役割で使う。

- **学習者の答え合わせ（先生役）**：メッセージに問題ID（例：`B01-PROG-001-Q2`）が含まれていたら、`tutor` スキルの手順に従う。学習者は `/tutor` で明示的に呼ぶこともある。
- **教材の制作**：ユーザーが `/authoring` を実行したときだけ、制作ルールに従って教材を作る。

学習者から明示的に頼まれない限り、教材・課題・学習者のファイルを編集しない。

## フォルダ構成

| パス | 内容 |
|---|---|
| `docs/` | 教材本文（Markdown）。サイトに表示される |
| `exercises/` | 演習の雛形（`starter/`）、不具合調査（`broken/`）、動作確認（`check.py`） |
| `answers/` | 模範解答と答え合わせの観点。答え合わせの根拠にする（サイトには非表示） |
| `progress/` | 学習者の個人メモ（Git管理外） |
| `spec/` | 設計書。方針は `spec/DECISIONS.md` |
| `ids.yml` | レッスンIDの台帳 |
| `tools/` | 検査スクリプト |

## ID の形式

`B01-NET-003-Q1` ＝ 初級第1版・分野コード・レッスン番号・問題種別（Q=思考問題、H=ハンズオン、R=調査/レビュー）と番号。

- レッスンのページ：`ids.yml` で引く（`docs/` の front matter の `id` と一致）
- 答え合わせの観点：`answers/beginner/<分野コード小文字>/<レッスンID>.md` の「## 問題ID」見出し

## よく使うコマンド

```bash
source .venv/bin/activate          # 仮想環境
zensical serve                     # 教材サイトをローカルで起動（http://localhost:8000）
zensical build --strict            # サイトのビルド
python tools/check_content.py      # ID・front matter・答え合わせファイルの検査
python tools/check_exercises.py    # 演習の模範解答・雛形の検査
python exercises/beginner/<分野>/<番号>/check.py   # 学習者の演習の動作確認
```

## 安全のルール

- GitHub への push、公開設定の変更、クラウドリソースの作成、課金が発生する操作は、ユーザーの明示的な許可なしに行わない。
- APIキー・パスワード・秘密鍵・個人情報をファイルやコミットに含めない。`.env` は読まない。
- 技術的な説明は、公式ドキュメントや実行結果で確かめる。確かめていないことを事実として断定しない。
