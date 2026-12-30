"""IPアドレスを計算するプログラム（ipaddress モジュールは答え合わせにだけ使う）。

IPアドレス（IPv4）の正体は、32ビットの1つの数です。
「192.168.1.10」は、8ビットずつ4つに区切って、10進数で書いたものです。
"""
import ipaddress
import socket


def ip_to_int(ip):
    """"192.168.1.10" を、32ビットの整数にする。"""
    value = 0
    for part in ip.split("."):
        # TODO 1: 今までの value を8ビット左にずらして（256倍して）、part の数を足そう
        value = value * 256 + int(part)
    return value


def int_to_ip(value):
    """32ビットの整数を "192.168.1.10" の形に戻す（完成済み）。"""
    parts = []
    for shift in [24, 16, 8, 0]:
        parts.append(str((value >> shift) & 255))   # 8ビットずつ取り出す
    return ".".join(parts)


def network_of(ip, prefix):
    """ip が属するネットワークのアドレスを返す。例：("192.168.1.10", 24) → "192.168.1.0" """
    mask = (0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF   # 上から prefix ビットが1のマスク
    # TODO 2: IPアドレスとマスクの AND（&）をとると、ネットワークの部分だけが残る
    return int_to_ip(ip_to_int(ip) & mask)


def same_network(a, b, prefix):
    """2つのIPアドレスが、同じネットワークにあるかを返す。"""
    # TODO 3: 2つのネットワークのアドレスが同じかを比べよう
    return network_of(a, prefix) == network_of(b, prefix)


if __name__ == "__main__":
    ip = "192.168.1.10"
    print(f"{ip} は 32ビットの数 {ip_to_int(ip)}（2進数 {ip_to_int(ip):032b}）")
    answer = ipaddress.ip_network(ip + "/24", strict=False).network_address   # 答え合わせ用
    print(f"/24 のネットワーク：{network_of(ip, 24)}（答え合わせ：{answer}）")
    print(f"192.168.1.10 と 192.168.1.200 は同じネットワーク（/24）？ {same_network(ip, '192.168.1.200', 24)}")
    print(f"192.168.1.10 と 192.168.2.10 は同じネットワーク（/24）？ {same_network(ip, '192.168.2.10', 24)}")
    print()
    print(f"localhost の IPアドレス：{socket.gethostbyname('localhost')}")
