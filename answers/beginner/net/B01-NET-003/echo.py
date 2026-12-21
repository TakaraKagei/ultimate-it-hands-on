"""TCPでつながって、送った文字をそのまま返す「エコーサーバー」と、そのクライアント。

使い方（ターミナルを2つ使う）:
    python exercises/beginner/net/003/starter/echo.py server
    python exercises/beginner/net/003/starter/echo.py client こんにちは
"""
import socket
import sys

HOST = "127.0.0.1"
PORT = 8007


def handle(conn):
    """1つの接続を受け持つ。届いたデータを、前に「echo: 」を付けて返す。"""
    with conn:
        # TODO 1: データを受け取り（conn.recv(1024)）、b"echo: " を前に付けて送り返そう（conn.sendall）
        data = conn.recv(1024)
        conn.sendall(b"echo: " + data)


def serve(server_socket):
    """接続を待ち、来たら handle に渡す、をくり返す（完成済み）。"""
    while True:
        conn, address = server_socket.accept()
        print(f"{address} からつながりました")
        try:
            handle(conn)
        except Exception as error:      # handle の中でエラーが起きても、サーバーは動き続ける
            print(f"エラー：{error!r}")


def send(message, host=HOST, port=PORT):
    """サーバーにつながり、message を送り、返事を文字列で返す。"""
    # TODO 2: socket.create_connection((host, port)) でつながり、
    #         message を UTF-8 のバイトにして送り、返事を受け取って文字列に戻そう
    with socket.create_connection((host, port)) as s:
        s.sendall(message.encode("utf-8"))
        return s.recv(1024).decode("utf-8")


if __name__ == "__main__":
    if sys.argv[1:2] == ["server"]:
        with socket.create_server((HOST, PORT)) as server_socket:
            print(f"{HOST}:{PORT} で待っています（Ctrl+C で止まります）")
            serve(server_socket)
    else:
        print(send(" ".join(sys.argv[2:]) or "hello"))
