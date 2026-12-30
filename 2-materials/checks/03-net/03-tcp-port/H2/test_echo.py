"""B01-NET-003-H2 のチェック内容。"""

import importlib.util
import os
import sys
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）


def load(name):
    sys.path.insert(0, str(TARGET))
    try:
        spec = importlib.util.spec_from_file_location(name, TARGET / f"{name}.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    finally:
        sys.path.remove(str(TARGET))

import socket
import threading


def start_server(m):
    server_socket = socket.create_server(("127.0.0.1", 0))
    threading.Thread(target=m.serve, args=(server_socket,), daemon=True).start()
    return server_socket.getsockname()[1]


def test_1():
    """サーバーが返事をする"""
    m = load("echo")
    port = start_server(m)
    with socket.create_connection(("127.0.0.1", port), timeout=5) as s:
        s.sendall(b"hello")
        assert s.recv(1024) == b"echo: hello", "届いたデータに echo: を付けて返そう"


def test_2():
    """クライアントで送る"""
    m = load("echo")
    port = start_server(m)
    assert m.send("こんにちは", "127.0.0.1", port) == "echo: こんにちは"
