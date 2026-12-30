"""第1部のまとめ：URLを1つ受け取り、ブラウザが裏でしていることを順番に実行して報告する。

  ① URL を分解する → ② DNS で名前を IPアドレスにする → ③ TCP でつながる → ④ HTTP で頼む
"""
import socket
import sys
import time
from urllib.parse import urlsplit


def inspect(url):
    """url について調べた結果を辞書で返す。"""
    # ① URL を分解する（完成済み）
    parts = urlsplit(url)
    host = parts.hostname
    port = parts.port
    if port is None:          # ポートが書いていなければ、HTTP の 80
        port = 80
    path = parts.path
    if path == "":            # パスが書いていなければ、"/"
        path = "/"

    # TODO 1: ② DNS で、host の IPアドレスを調べよう（socket.gethostbyname）
    ip = socket.gethostbyname(host)

    # ③ TCP でつながる。つながるまでの時間も測る
    start = time.perf_counter()
    # TODO 2: (ip, port) につながろう（socket.create_connection、timeout=10）
    conn = socket.create_connection((ip, port), timeout=10)
    connect_ms = (time.perf_counter() - start) * 1000

    # ④ HTTP で頼む
    with conn:
        request = f"GET {path} HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"
        # TODO 3: request を送り、返事の最初の1行（例：HTTP/1.1 200 OK）から、ステータスコードを取り出そう
        conn.sendall(request.encode("ascii"))
        first_line = conn.recv(4096).split(b"\r\n")[0].decode("ascii")
        status = int(first_line.split()[1])

    return {"host": host, "ip": ip, "port": port, "connect_ms": round(connect_ms, 1), "status": status}


if __name__ == "__main__":
    url = "http://example.com/"
    if len(sys.argv) > 1:
        url = sys.argv[1]
    result = inspect(url)
    print(f"① URLを分解      ホスト={result['host']} ポート={result['port']}")
    print(f"② DNSで名前解決  IPアドレス={result['ip']}")
    print(f"③ TCPで接続      {result['connect_ms']} ミリ秒")
    print(f"④ HTTPで要求     ステータスコード={result['status']}")
