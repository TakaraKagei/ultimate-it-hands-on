"""とても小さなシェル。

シェルは「打たれた1行を読み、プログラムを起動して、終わるのを待つ」プログラムです。
このプログラムで、ターミナルの中で起きていることを再現します。
"""
import os
import shlex
import subprocess


def execute(line):
    """1行のコマンドを実行し、終了コードを返す。"""
    # TODO 1: 1行を、コマンドと引数のリストに分けよう。
    #         shlex.split("ls -l 'my file'") → ["ls", "-l", "my file"]
    args = shlex.split(line)
    if not args:
        return 0

    if args[0] == "cd":
        # TODO 2: cd だけは、シェル自身が場所を移動する（os.chdir を使う）。
        #         行き先があれば（args が2つ以上なら）そこへ、なければホームフォルダ（os.path.expanduser("~")）へ
        if len(args) > 1:
            os.chdir(args[1])
        else:
            os.chdir(os.path.expanduser("~"))
        return 0

    try:
        # TODO 3: ほかのコマンドは、新しいプロセスとして起動し、終わるのを待つ。
        #         subprocess.run(args) の結果の returncode が終了コード
        return subprocess.run(args).returncode
    except FileNotFoundError:
        print(f"minishell: {args[0]}: コマンドが見つかりません")
        return 127


if __name__ == "__main__":
    print("minishell を起動しました。exit で終わります。")
    code = 0
    while True:
        folder = os.path.basename(os.getcwd())
        try:
            line = input(f"[{code}] {folder} $ ")
        except EOFError:
            break
        if line.strip() == "exit":
            break
        code = execute(line)
