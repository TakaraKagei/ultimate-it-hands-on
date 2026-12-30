"""URL を分解し、静的なページと動的なページを返す、小さな Web サーバー。

使い方:
    python 06-web/01-web/mini_web.py
    ブラウザで http://127.0.0.1:8009/index.html と http://127.0.0.1:8009/hello?name=太郎 を開く
"""
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import unquote

PORT = 8009
PUBLIC = Path(__file__).parent / "public"     # 静的なファイルを置くフォルダ


def parse_url(url):
    """URL を、部品ごとの辞書に分ける。例：
    "https://example.com:8443/search?q=it&page=2#top" →
    {"scheme": "https", "host": "example.com", "port": 8443, "path": "/search",
     "query": {"q": "it", "page": "2"}}
    """
    url = url.split("#")[0]                               # # から後ろ（ページ内の場所）は使わない
    scheme, rest = url.split("://", 1)
    host_port, slash, path_query = rest.partition("/")
    path, _, query_text = ("/" + path_query).partition("?")
    # TODO 1: host_port が "example.com:8443" ならホストとポートに分ける。
    #         ポートがなければ、http なら 80、https なら 443
    if ":" in host_port:
        host, port = host_port.split(":")
        port = int(port)
    else:
        host = host_port
        if scheme == "https":
            port = 443
        else:
            port = 80
    return {"scheme": scheme, "host": host, "port": port, "path": path, "query": parse_query(query_text)}


def parse_query(text):
    """"q=it&page=2" を {"q": "it", "page": "2"} にする。"""
    query = {}
    for pair in text.split("&"):
        if not pair:
            continue
        # TODO 2: "名前=値" を「=」で分け、値は unquote で日本語などに戻して、query に入れよう
        name, _, value = pair.partition("=")
        query[name] = unquote(value)
    return query


def make_response(path_and_query):
    """リクエストのパス（例："/hello?name=太郎"）から、(ステータスコード, 本文) を作る。"""
    info = parse_url("http://localhost" + path_and_query)
    if info["path"] == "/hello":
        # TODO 3: 動的なページ。名前（なければ「ゲスト」）を入れて「こんにちは、〇〇さん」を返そう
        name = info["query"].get("name", "ゲスト")
        return 200, f"<h1>こんにちは、{name}さん</h1>"
    file = PUBLIC / info["path"].lstrip("/")             # 静的なページ：ファイルをそのまま返す
    if file.is_file():
        return 200, file.read_text(encoding="utf-8")
    return 404, "<h1>ページが見つかりません</h1>"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, body = make_response(self.path)
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    for url in ["https://example.com/", "http://127.0.0.1:8009/hello?name=%E5%A4%AA%E9%83%8E#top"]:
        print(parse_url(url))
    print(f"\nhttp://127.0.0.1:{PORT}/index.html で待っています（Ctrl+C で止まります）")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
