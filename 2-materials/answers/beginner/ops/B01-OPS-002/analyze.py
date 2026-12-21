"""アクセスログを集計して、障害の様子を調べるプログラム。

ログの1行の形：
    2026-12-21T10:00:08 GET /api/items 200 51ms
    （時刻 メソッド パス ステータスコード 応答時間）
"""

from pathlib import Path

LOG = Path(__file__).resolve().parents[1] / "logs" / "access.log"


def parse(line):
    """ログの1行を、辞書にして返す。"""
    time, method, path, status, ms = line.split()
    return {
        "time": time,
        "method": method,
        "path": path,
        "status": int(status),
        "ms": int(ms.removesuffix("ms")),
    }


def load(path=LOG):
    """ログファイルを読み、1行ずつ辞書にしたリストを返す。"""
    lines = path.read_text(encoding="utf-8").splitlines()
    return [parse(line) for line in lines if line.strip()]


def error_rate(records):
    """ステータスコードが500以上のリクエストの割合（%）を返す。小数第1位まで（round）。"""
    # TODO 1: 500以上のリクエストを数えて、全体に対する割合（%）を返そう
    errors = [r for r in records if r["status"] >= 500]
    return round(len(errors) / len(records) * 100, 1)


def average_ms(records):
    """応答時間の平均（ミリ秒）を、整数（round）で返す。"""
    # TODO 2: 応答時間（ms）の平均を返そう
    return round(sum(r["ms"] for r in records) / len(records))


def first_error_time(records):
    """最初に500以上のエラーが起きた時刻を返す。エラーがなければ None を返す。"""
    # TODO 3: 先頭から順に見て、最初にステータスコードが500以上になった行の time を返そう
    for r in records:
        if r["status"] >= 500:
            return r["time"]
    return None


if __name__ == "__main__":
    records = load()
    print("リクエスト数:", len(records))
    print("エラー率:", error_rate(records), "%")
    print("平均応答時間:", average_ms(records), "ms")
    print("最初のエラー:", first_error_time(records))
