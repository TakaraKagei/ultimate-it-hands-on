"""UTF-8 が1文字を何バイトで表すかを、自分で計算するプログラム。

UTF-8 では、文字の番号（コードポイント）の大きさで、使うバイト数が決まっている。
  0x0000 〜 0x007F（英数字など）     → 1バイト
  0x0080 〜 0x07FF（éなど）          → 2バイト
  0x0800 〜 0xFFFF（ひらがな・漢字など）→ 3バイト
  それより大きい（絵文字など）        → 4バイト
"""


def utf8_length(ch):
    """1文字 ch を UTF-8 で表したときのバイト数を返す。"""
    code = ord(ch)   # 文字の番号（コードポイント）
    # TODO 1: 上の表のとおりに、1〜4 を返そう。16進数は 0x7F のように書ける
    if code <= 0x7F:
        return 1
    if code <= 0x7FF:
        return 2
    if code <= 0xFFFF:
        return 3
    return 4


def count_bytes(text):
    """文字列 text 全体を UTF-8 で表したときのバイト数を返す。"""
    total = 0
    for ch in text:
        # TODO 2: 1文字ずつ utf8_length を足していこう
        total += utf8_length(ch)
    return total


def to_hex(ch):
    """文字を UTF-8 のバイトにして、16進数で表示する（完成済み）。"""
    parts = []
    for b in ch.encode("utf-8"):
        parts.append(f"{b:02X}")
    return " ".join(parts)


if __name__ == "__main__":
    for ch in ["A", "é", "あ", "漢", "😀"]:
        mine = utf8_length(ch)
        answer = len(ch.encode("utf-8"))
        print(f"{ch}  番号 U+{ord(ch):04X}  自分の計算 {mine}バイト  Pythonの答え {answer}バイト  中身 {to_hex(ch)}")
    text = "Hello、世界"
    print()
    print(f"「{text}」は {len(text)}文字、{count_bytes(text)}バイト")
