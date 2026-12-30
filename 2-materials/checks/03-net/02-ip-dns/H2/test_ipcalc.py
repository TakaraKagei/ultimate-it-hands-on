"""B01-NET-002-H2 のチェック内容。"""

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


def test_1():
    """IPアドレスを数にする"""
    m = load("ipcalc")
    assert m.ip_to_int("0.0.0.1") == 1
    assert m.ip_to_int("0.0.1.0") == 256, "3つ目の区切りの1は、256"
    assert m.ip_to_int("192.168.1.10") == 3232235786


def test_2():
    """ネットワークのアドレス"""
    m = load("ipcalc")
    assert m.network_of("192.168.1.10", 24) == "192.168.1.0"
    assert m.network_of("10.20.30.40", 8) == "10.0.0.0"
    assert m.network_of("172.16.5.4", 12) == "172.16.0.0"


def test_3():
    """同じネットワークか"""
    m = load("ipcalc")
    assert m.same_network("192.168.1.10", "192.168.1.200", 24)
    assert not m.same_network("192.168.1.10", "192.168.2.10", 24)
    assert m.same_network("192.168.1.10", "192.168.2.10", 16), "/16 なら上の2つの区切りだけを比べる"
