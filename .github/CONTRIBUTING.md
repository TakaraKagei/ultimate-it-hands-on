# 教材づくりへの参加方法

誤字の修正、分かりにくい説明の改善、動かないコマンドの報告など、どんな貢献も歓迎します。

## 報告だけしたいとき

[Issue](https://github.com/TakaraKagei/ultimate-it-hands-on/issues/new/choose) から「教材の誤りを報告する」または「改善の提案」を選んでください。

## 修正を提案するとき（Pull Request）

1. このリポジトリをForkし、ブランチを作って修正します。
2. 公開元（`TakaraKagei/ultimate-it-hands-on`）の `main` に向けて Pull Request を作ります。
3. 自動チェックが通ることを確認します。

ローカルでのチェック方法：

```bash
source .venv/bin/activate
pip install -r requirements.txt
python tools/check_content.py
python tools/check_exercises.py
zensical build --strict
npm ci && npm run lint
```

## 書き方のルール

- 設計とルールは [`spec/`](spec/) にあります。特に [`spec/PROJECT_RULES.md`](spec/PROJECT_RULES.md) と [`spec/LESSON_TEMPLATE.md`](spec/LESSON_TEMPLATE.md) を読んでください。
- 文章は中学生でも読みやすく、内容は実務で通用する正確さにします。
- コマンドやコードは、実際に実行して確かめたものだけを書きます。

## ライセンス

貢献した内容は、文章・図は CC BY 4.0、コードは MIT で公開されることに同意したものとみなします。
