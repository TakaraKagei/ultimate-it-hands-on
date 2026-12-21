"""学習メモアプリのAPIサーバー。画面のファイル（static/）も配る。

起動：python 17-cap/app/server.py
開く：http://127.0.0.1:8005
止める：Ctrl + C
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import notes_db

PORT = 8005
STATIC = Path(__file__).resolve().parent / "static"
FILES = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
    "/app.js": ("app.js", "text/javascript; charset=utf-8"),
}


def validate(data):
    """送られてきたメモを確かめる。問題があればエラーの文、なければ None を返す。

    - data は辞書であること
    - title は文字列で、前後の空白を除いて1〜100文字
    - minutes は整数（int）で、1〜1440（1日の分数）
    """
    if not isinstance(data, dict):
        return "JSONのオブジェクトで送ってください"
    title = data.get("title")
    minutes = data.get("minutes")
    # TODO 4: title が文字列でない、または前後の空白を除いて空・100文字より長いときは、
    #         "title は1〜100文字で入力してください" を返そう
    if not isinstance(title, str) or not 1 <= len(title.strip()) <= 100:
        return "title は1〜100文字で入力してください"
    # TODO 5: minutes が整数でない、または1〜1440の範囲の外のときは、
    #         "minutes は1〜1440の整数で入力してください" を返そう
    #         注意：True / False も int の仲間なので、bool は除く
    if isinstance(minutes, bool) or not isinstance(minutes, int) or not 1 <= minutes <= 1440:
        return "minutes は1〜1440の整数で入力してください"
    return None


class Handler(BaseHTTPRequestHandler):
    db_path = notes_db.DB_PATH

    def send_body(self, status, body, content_type):
        """body（バイト列）を、ステータスコードと種類（Content-Type）を付けて返す。"""
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, status, data):
        """data をJSONにして返す。"""
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_body(status, body, "application/json; charset=utf-8")

    def do_GET(self):
        """GET のリクエストに答える。FILES にあるパス → 画面のファイル、/api/notes → メモの一覧と合計時間、それ以外 → 404。"""
        # ヒント：画面のファイルは (STATIC / name).read_bytes() で読み、send_body で返す
        if self.path in FILES:
            name, content_type = FILES[self.path]
            self.send_body(200, (STATIC / name).read_bytes(), content_type)
        elif self.path == "/api/notes":
            # TODO 6: データベースからメモの一覧と合計時間を取り出し、
            #         {"notes": [...], "total_minutes": 合計} をステータス200で返そう
            conn = notes_db.connect(self.db_path)
            try:
                data = {
                    "notes": notes_db.list_notes(conn),
                    "total_minutes": notes_db.total_minutes(conn),
                }
            finally:
                conn.close()
            self.send_json(200, data)
        else:
            self.send_json(404, {"error": "見つかりません"})

    def do_POST(self):
        """POST /api/notes で届いた JSON を確かめ、メモを追加する。それ以外のパス → 404。"""
        # ヒント：届いたデータの長さは int(self.headers.get("Content-Length", 0))、中身は self.rfile.read(長さ)。
        #         json.loads で辞書に戻す。JSON として読めなければ（json.JSONDecodeError）400 を返す
        if self.path != "/api/notes":
            self.send_json(404, {"error": "見つかりません"})
            return
        length = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(length) or b"null")
        except json.JSONDecodeError:
            self.send_json(400, {"error": "JSONの形が正しくありません"})
            return
        # TODO 7: validate(data) でエラーがあれば、ステータス400で {"error": エラーの文} を返そう。
        #         問題がなければ、title の前後の空白を除いてデータベースに追加し、
        #         ステータス201で {"id": 追加した id} を返そう
        error = validate(data)
        if error:
            self.send_json(400, {"error": error})
            return
        conn = notes_db.connect(self.db_path)
        try:
            note_id = notes_db.add_note(conn, data["title"].strip(), data["minutes"])
        finally:
            conn.close()
        self.send_json(201, {"id": note_id})


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"http://127.0.0.1:{PORT} で待ち受けています（Ctrl + C で止める）")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n止めました")
