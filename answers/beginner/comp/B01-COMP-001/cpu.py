"""とても小さなCPUのシミュレーター。

CPUは「命令を取り出す → 何の命令か調べる → 実行する」を、ひたすらくり返しています。
このプログラムでは、その動きをPythonで再現します。

- memory：メモリ。数を入れておく箱が並んだもの（番地 0, 1, 2, ...）
- acc：CPUの中にある、計算用の小さな箱（アキュムレータ）
- pc：次に実行する命令の番号（プログラムカウンタ）
"""


def run(program, memory, trace=False):
    """program の命令を順に実行し、実行した命令の数を返す。"""
    pc = 0
    acc = 0
    steps = 0
    while True:
        # TODO 1: 命令を取り出そう（フェッチ）。
        #         program[pc] は ("ADD", 0) のような組。op と arg に分けて受け取り、pc を1増やす
        op, arg = program[pc]
        pc += 1
        steps += 1

        if op == "LOAD":      # メモリの arg 番地の数を acc に入れる
            acc = memory[arg]
        elif op == "ADD":     # acc に、メモリの arg 番地の数を足す
            # TODO 2: acc に memory[arg] を足そう
            acc = acc + memory[arg]
        elif op == "SUB":     # acc から、メモリの arg 番地の数を引く
            acc = acc - memory[arg]
        elif op == "STORE":   # acc の数を、メモリの arg 番地に書き込む
            # TODO 3: acc の数を memory の arg 番地に書き込もう
            memory[arg] = acc
        elif op == "JUMP":    # 次に実行する命令を arg 番にする
            pc = arg
        elif op == "JZ":      # acc が 0 のときだけ、次に実行する命令を arg 番にする
            # TODO 4: acc が 0 なら、pc を arg にしよう
            if acc == 0:
                pc = arg
        elif op == "HALT":    # 止まる
            return steps

        if trace:
            print(f"{steps:>2}回目  {op:<5} {arg!s:<4} → acc={acc:<3} memory={memory}")


# 1から5までを足すプログラム。memory[0]=数える数, memory[1]=合計, memory[2]=1（引く用）
SUM_PROGRAM = [
    ("LOAD", 1),    # 0: 合計を acc に
    ("ADD", 0),     # 1: 数える数を足す
    ("STORE", 1),   # 2: 合計に書き戻す
    ("LOAD", 0),    # 3: 数える数を acc に
    ("SUB", 2),     # 4: 1を引く
    ("STORE", 0),   # 5: 数える数に書き戻す
    ("JZ", 8),      # 6: 0になったら8番（HALT）へ
    ("JUMP", 0),    # 7: 0番に戻ってくり返す
    ("HALT", None), # 8: 止まる
]

if __name__ == "__main__":
    memory = [5, 0, 1]
    steps = run(SUM_PROGRAM, memory, trace=True)
    print(f"\n合計：{memory[1]}（実行した命令：{steps}個）")
