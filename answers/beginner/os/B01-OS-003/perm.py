"""権限の数字（755など）と記号（rwxr-xr-xなど）を変換するプログラム。

権限の数字の1けたは、3つのビット（4=r, 2=w, 1=x）の足し算です。
  7 = 4+2+1 = rwx,  5 = 4+0+1 = r-x,  4 = 4+0+0 = r--
"""
import os
import stat


def digit_to_symbol(d):
    """数字1けた（0〜7）を、3文字の記号にする。例：5 → "r-x" """
    # TODO 1: d に 4 のビットが入っていれば "r"、なければ "-"。2 なら "w"、1 なら "x"。
    #         ビットが入っているかは、d & 4 が 0 でないかで調べる
    return ("r" if d & 4 else "-") + ("w" if d & 2 else "-") + ("x" if d & 1 else "-")


def to_symbolic(octal):
    """"755" のような3けたの文字列を、"rwxr-xr-x" にする。"""
    return "".join(digit_to_symbol(int(ch)) for ch in octal)


def to_octal(symbolic):
    """"rw-r--r--" のような9文字を、"644" にする。"""
    result = ""
    for i in range(0, 9, 3):
        part = symbolic[i:i + 3]          # 3文字ずつ（持ち主・グループ・その他）
        # TODO 2: r なら4、w なら2、x なら1 を足して、1けたの数にしよう
        d = (4 if part[0] == "r" else 0) + (2 if part[1] == "w" else 0) + (1 if part[2] == "x" else 0)
        result += str(d)
    return result


def mode_of(path):
    """実際のファイルの権限を "644" のような文字列で返す（完成済み）。"""
    return format(stat.S_IMODE(os.stat(path).st_mode), "03o")


if __name__ == "__main__":
    for octal in ["755", "644", "600", "777"]:
        print(f"{octal} → {to_symbolic(octal)} → {to_octal(to_symbolic(octal))}")
    print()
    path = "exercises/beginner/os/sandbox/scripts/hello.sh"
    print(f"{path} の権限：{mode_of(path)}（{to_symbolic(mode_of(path))}）")
