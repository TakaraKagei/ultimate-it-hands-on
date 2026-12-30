"""B01-CAP-003-H1 のチェック内容（APIの層）。"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from helpers import load, request, running_server  # noqa: E402


def test_1():
    """入力を確かめる"""
    validate = load("server").validate
    assert validate({"title": "SQLのJOIN", "minutes": 30}) is None, "正しいメモでは None を返そう"
    bad = [
        {"title": "", "minutes": 30},
        {"title": "   ", "minutes": 30},
        {"title": "あ" * 101, "minutes": 30},
        {"title": 123, "minutes": 30},
        {"title": "SQL", "minutes": 0},
        {"title": "SQL", "minutes": 1441},
        {"title": "SQL", "minutes": "30"},
        {"title": "SQL", "minutes": True},
    ]
    for data in bad:
        assert validate(data), f"{data} はエラーにしよう"


def test_2():
    """一覧を返す"""
    with running_server() as url:
        status, headers, body = request(url + "/api/notes")
    assert status == 200, f"GET /api/notes のステータスコードが {status} でした"
    assert json.loads(body) == {"notes": [], "total_minutes": 0}, f"最初は空の一覧と合計0を返そう：{body}"


def test_3():
    """メモを追加する"""
    with running_server() as url:
        status, _, body = request(url + "/api/notes", {"title": "  SQLのJOIN  ", "minutes": 30})
        assert status == 201, f"追加に成功したら201を返そう（{status}：{body}）"
        assert json.loads(body) == {"id": 1}, f"追加した id を返そう：{body}"
        _, _, body = request(url + "/api/notes")
    data = json.loads(body)
    assert data["total_minutes"] == 30, "追加したメモが合計に入っていません"
    assert data["notes"][0]["title"] == "SQLのJOIN", "title の前後の空白を除いて保存しよう"


def test_4():
    """おかしな入力は400"""
    with running_server() as url:
        status, _, body = request(url + "/api/notes", {"title": "", "minutes": 30})
        assert status == 400, f"おかしな入力には400を返そう（{status}）"
        assert "error" in json.loads(body), "エラーのときは {\"error\": ...} を返そう"
        _, _, body = request(url + "/api/notes")
    assert json.loads(body)["notes"] == [], "おかしな入力のメモを保存してはいけません"
