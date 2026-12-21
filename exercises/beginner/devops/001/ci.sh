#!/bin/bash
# 自分のパソコンで動かす、小さなCI（自動チェック）のスクリプト。
# 使い方：bash exercises/beginner/devops/001/ci.sh

set -e   # どれかのコマンドが失敗したら、そこで止める

APP=exercises/beginner/devops/001/app

echo "1. Pythonの文法チェック"
python -m py_compile "$APP/calc.py"

echo "2. テスト"
# TODO: ここに、$APP のテストを pytest で実行するコマンドを1行書こう
#       ヒント：python -m pytest -q "$APP"

echo "3. 秘密情報が書かれていないかチェック"
if grep -rn --include="*.py" "API_KEY" "$APP"; then
  echo "❌ API_KEY という文字が見つかりました。秘密情報をコードに書いていませんか？"
  exit 1
fi

echo "✅ すべてのチェックに合格しました"
