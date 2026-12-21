"""プロセスを起動して止める、ログを数える。"""
import subprocess
import sys
import time


def start_and_stop():
    """子プロセスを起動し、動いていることを確かめてから止める。(PID, 動いていたか, 終了コード) を返す。"""
    # 10秒待つだけの Python のプログラムを、子プロセスとして起動する
    child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(10)"])
    time.sleep(0.5)
    running = child.poll() is None       # poll() が None なら、まだ動いている
    print(f"子プロセスを起動しました。PID={child.pid}、動いている={running}")
    # TODO 1: 子プロセスに「終わって」と知らせて（terminate）、終わるのを待とう（wait）
    child.terminate()
    child.wait()
    print(f"子プロセスを止めました。終了コード={child.returncode}")
    return child.pid, running, child.returncode


def count_levels(path):
    """ログファイルを読み、レベル（INFO, WARN, ERROR）ごとの行数を辞書で返す。"""
    counts = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) < 3:
                continue
            level = parts[2]             # 「日付 時刻 レベル メッセージ」の3つ目
            # TODO 2: counts[level] を1増やそう（まだなければ 0 から）
            counts[level] = counts.get(level, 0) + 1
    return counts


if __name__ == "__main__":
    start_and_stop()
    print(count_levels("exercises/beginner/os/sandbox/logs/app.log"))
