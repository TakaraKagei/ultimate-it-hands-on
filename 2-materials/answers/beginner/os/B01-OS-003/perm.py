"""権限の数字（755など）と記号（rwxr-xr-xなど）を変換するプログラム。

権限の数字の1けたは、3つのビット（4=r, 2=w, 1=x）の足し算です。
  7 = 4+2+1 = rwx,  5 = 4+0+1 = r-x,  4 = 4+0+0 = r--
"""
import os
import stat


def digit_to_symbol(d):
    """数字1けた（0〜7）を、3文字の記号にする。例：5 → "r-x" """
    result = ""
    if d & 4:
        result += "r"
    else:
        result += "-"
    # TODO 1: 同じように、2 のビットが入っていれば "w"、1 のビットが入っていれば "x" を足そう
    if d & 2:
        result += "w"
    else:
        result += "-"
    if d & 1:
        result += "x"
    else:
        result += "-"
    return result


def to_symbolic(octal):
    """"755" のような3けたの文字列を、"rwxr-xr-x" にする。"""
    result = ""
    for ch in octal:
        result += digit_to_symbol(int(ch))
    return result


def to_octal(symbolic):
    """"rw-r--r--" のような9文字を、"644" にする。"""
    result = ""
    for i in range(0, 9, 3):
        part = symbolic[i:i + 3]          # 3文字ずつ（持ち主・グループ・その他）
        d = 0
        # TODO 2: part[0] が "r" なら4、part[1] が "w" なら2、part[2] が "x" なら1 を、d に足そう
        if part[0] == "r":
            d += 4
        if part[1] == "w":
            d += 2
        if part[2] == "x":
            d += 1
        result += str(d)
    return result


def mode_of(path):
    """実際のファイルの権限を "644" のような文字列で返す（完成済み）。"""
    mode = stat.S_IMODE(os.stat(path).st_mode)
    return f"{mode:03o}"


if __name__ == "__main__":
    for octal in ["755", "644", "600", "777"]:
        print(f"{octal} → {to_symbolic(octal)} → {to_octal(to_symbolic(octal))}")
    print()
    path = "02-os/sandbox/scripts/hello.sh"
    print(f"{path} の権限：{mode_of(path)}（{to_symbolic(mode_of(path))}）")
