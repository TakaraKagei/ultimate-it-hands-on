"""B01-CAP-004-H1 のチェック内容（画面の層）。

画面の見た目と動きは、ブラウザで自分の目で確かめよう。ここでは、ファイルが配られることと、
app.js の TODO が書かれていることを確かめる。
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from helpers import TARGET, request, running_server  # noqa: E402

APP_JS = TARGET / "static" / "app.js"


def test_1():
    """画面のファイルが配られる"""
    with running_server() as url:
        status, headers, body = request(url + "/")
        assert status == 200 and "note-form" in body, "GET / で index.html が返っていません"
        status, headers, _ = request(url + "/app.js")
    assert status == 200 and "javascript" in headers["Content-Type"], "GET /app.js で JavaScript が返っていません"


def test_2():
    """一覧を取り出す"""
    code = APP_JS.read_text(encoding="utf-8")
    load_notes = code.split("form.addEventListener")[0]
    assert "____" not in load_notes, "TODO 8 の ____ が残っています"
    assert re.search(r"fetch\(\s*[\"']/api/notes[\"']\s*\)", load_notes), "TODO 8：fetch(\"/api/notes\") で一覧を取り出そう"
    assert ".json()" in load_notes, "TODO 8：response.json() で JSON を取り出そう"


def test_3():
    """メモを送る"""
    code = APP_JS.read_text(encoding="utf-8")
    submit = code.split("form.addEventListener")[1]
    assert "____" not in submit, "TODO 9 の ____ が残っています"
    assert re.search(r"method:\s*[\"']POST[\"']", submit), "TODO 9：method: \"POST\" を指定しよう"
    assert "application/json" in submit, "TODO 9：Content-Type を application/json にしよう"
    assert "JSON.stringify(note)" in submit, "TODO 9：body は JSON.stringify(note) にしよう"
