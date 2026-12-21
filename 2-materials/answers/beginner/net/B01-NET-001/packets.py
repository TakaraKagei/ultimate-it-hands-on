"""メッセージをパケットに分けて送り、受け取った側で組み立て直すプログラム。

インターネットでは、データは小さなパケットに分けて送られます。
パケットは別々の道を通ることがあり、届く順番がばらばらになったり、途中でなくなったりします。
そこで、それぞれのパケットに「番号」を付けておきます。
"""
import random


def split_message(message, size):
    """message を size 文字ずつに分け、(番号, 中身) のリストにする。番号は0から。"""
    packets = []
    # TODO 1: range(0, len(message), size) で、size 文字ずつ切り出し、番号を付けて packets に入れよう
    for number, start in enumerate(range(0, len(message), size)):
        packets.append((number, message[start:start + size]))
    return packets


def reassemble(packets):
    """届いたパケット（順番はばらばら）を、番号の順に並べて、元のメッセージに戻す。"""
    # TODO 2: 番号の順に並べ替えて（sorted）、中身をつなげよう
    return "".join(data for number, data in sorted(packets))


def find_missing(packets, total):
    """全部で total 個のはずのパケットのうち、届いていない番号をリストで返す。"""
    # TODO 3: 0〜total-1 の番号のうち、届いたパケットにない番号を集めよう
    received = {number for number, data in packets}
    return [n for n in range(total) if n not in received]


if __name__ == "__main__":
    message = "インターネットでは、データを小さなパケットに分けて送ります。"
    packets = split_message(message, 5)
    print(f"{len(packets)}個のパケットに分けました：{packets[:3]} …")

    random.seed(1)
    arrived = packets[:]
    random.shuffle(arrived)                       # 届く順番がばらばらになる
    print(f"届いた順番：{[n for n, d in arrived]}")
    print(f"組み立て直した結果：{reassemble(arrived)}")

    lost = arrived[:]
    lost.pop(2)                                   # 途中で1つなくなる
    print(f"\n1つなくなった場合、届いていない番号：{find_missing(lost, len(packets))}")
