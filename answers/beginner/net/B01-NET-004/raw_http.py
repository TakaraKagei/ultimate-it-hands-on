"""curl やブラウザを使わずに、ソケットだけで HTTP のやり取りをするプログラム。

HTTP の正体は、決まった形で書かれた「文字の列」です。
行の終わりは \r\n（改行）で、見出し（ヘッダー）の終わりには空の行が入ります。
"""
import socket
import sys


def build_request(host, path):
    """GET リクエストの文字列を作る。"""
    # TODO 1: 次の4行をつなげた文字列を返そう（各行の終わりは \r\n、最後は空の行）
    #   GET {path} HTTP/1.1
    #   Host: {host}
    #   Connection: close
    #   （空の行）
    return f"GET {path} HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"


def parse_response(raw):
    """レスポンスのバイト列を、(ステータスコード, ヘッダーの辞書, 本文) に分ける。"""
    head, _, body = raw.partition(b"\r\n\r\n")       # 空の行で、見出しと本文に分かれる
    lines = head.decode("iso-8859-1").split("\r\n")
    # TODO 2: 1行目「HTTP/1.1 200 OK」の2つ目（200）を、整数のステータスコードにしよう
    status = int(lines[0].split()[1])
    headers = {}
    for line in lines[1:]:
        # TODO 3: 「Content-Type: text/html」を「:」で2つに分け、名前と値の前後の空白を取って headers に入れよう
        name, value = line.split(":", 1)
        headers[name.strip()] = value.strip()
    return status, headers, body


def fetch(host, path="/", port=80):
    """ソケットでサーバーにつながり、リクエストを送り、レスポンスを読む（完成済み）。"""
    with socket.create_connection((host, port), timeout=10) as s:
        s.sendall(build_request(host, path).encode("ascii"))
        chunks = []
        while chunk := s.recv(4096):            # サーバーが接続を閉じるまで読む
            chunks.append(chunk)
    return parse_response(b"".join(chunks))


if __name__ == "__main__":
    host = sys.argv[1] if len(sys.argv) > 1 else "example.com"
    path = sys.argv[2] if len(sys.argv) > 2 else "/"
    print("送ったリクエスト：")
    print(build_request(host, path).replace("\r\n", "\\r\\n\n"))
    status, headers, body = fetch(host, path)
    print(f"ステータスコード：{status}")
    for name in ["Content-Type", "Content-Length", "Transfer-Encoding"]:
        if name in headers:
            print(f"{name}: {headers[name]}")
    print(f"本文の最初の100バイト：{body[:100]!r}")
