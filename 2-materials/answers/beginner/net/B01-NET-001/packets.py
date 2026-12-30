"""メッセージをパケットに分けて送り、受け取った側で組み立て直すプログラム。

インターネットでは、データは小さなパケットに分けて送られます。
パケットは別々の道を通ることがあり、届く順番がばらばらになったり、途中でなくなったりします。
そこで、それぞれのパケットに「番号」を付けておきます。
"""
import random


def split_message(message, size):
    """message を size 文字ずつに分け、(番号, 中身) のリストにする。番号は0から。"""
    packets = []
    number = 0
    for start in range(0, len(message), size):
        # TODO 1: message の start 文字目から size 文字を切り出し、(number, 中身) の組にして packets に足そう。
        #         そのあと number を1増やす
        packets.append((number, message[start:start + size]))
        number += 1
    return packets


def reassemble(packets):
    """届いたパケット（順番はばらばら）を、番号の順に並べて、元のメッセージに戻す。"""
    message = ""
    for number, data in sorted(packets):
        # TODO 2: data を message の後ろにつなげよう
        message += data
    return message


def find_missing(packets, total):
    """全部で total 個のはずのパケットのうち、届いていない番号をリストで返す。"""
    received = []
    for number, data in packets:
        received.append(number)
    missing = []
    for n in range(total):
        # TODO 3: n が received の中になければ、missing に足そう
        if n not in received:
            missing.append(n)
    return missing


if __name__ == "__main__":
    message = "インターネットでは、データを小さなパケットに分けて送ります。"
    packets = split_message(message, 5)
    print(f"{len(packets)}個のパケットに分けました：{packets[:3]} …")

    random.seed(1)
    arrived = packets[:]
    random.shuffle(arrived)                       # 届く順番がばらばらになる
    order = []
    for number, data in arrived:
        order.append(number)
    print(f"届いた順番：{order}")
    print(f"組み立て直した結果：{reassemble(arrived)}")

    lost = arrived[:]
    lost.pop(2)                                   # 途中で1つなくなる
    print()
    print(f"1つなくなった場合、届いていない番号：{find_missing(lost, len(packets))}")
