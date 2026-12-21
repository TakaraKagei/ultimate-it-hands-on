"""同じログを「バッチ」と「ストリーム」の2つのやり方で処理して、違いを確かめるプログラム。

バッチ    ：データをためておき、あとでまとめて処理する（例：毎晩0時に、前の日の分を集計）
ストリーム：データが届くたびに1件ずつ処理する（例：エラーが増えたら、すぐ知らせる）
"""
LOG = "12-ops/02-incident/logs/access.log"


def minute_of(line):
    """"2026-12-21T10:00:08 ..." から "10:00" を取り出す。"""
    return line.split()[0][11:16]


def batch_errors_per_minute(lines):
    """バッチ：すべての行を読んでから、1分ごとの 5xx の数を {"10:00": 0, ...} で返す。"""
    counts = {}
    for line in lines:
        # TODO 1: その行の分を counts に入れ（最初は0）、ステータス（4つ目）が500以上なら1増やそう
        minute = minute_of(line)
        counts.setdefault(minute, 0)
        if int(line.split()[3]) >= 500:
            counts[minute] += 1
    return counts


class StreamDetector:
    """ストリーム：1行ずつ受け取り、同じ1分の中の 5xx が limit 件に達した瞬間、知らせる。"""

    def __init__(self, limit=3):
        self.limit = limit       # 何件で知らせるか
        self.minute = None       # 今数えている分（"10:00" など）
        self.errors = 0          # 今の1分の中の 5xx の数

    def add(self, line):
        """1行を受け取る。知らせるときは文字列、それ以外は None を返す。"""
        minute = minute_of(line)
        # TODO 2: 前の行と分が変わったら、errors を0に戻す
        if minute != self.minute:
            self.minute = minute
            self.errors = 0
        if int(line.split()[3]) >= 500:
            self.errors += 1
            # TODO 3: errors がちょうど limit になったら、"⚠ {minute} にエラーが{limit}件" の文字列を返そう
            if self.errors == self.limit:
                return f"⚠ {minute} にエラーが{self.limit}件"
        return None


if __name__ == "__main__":
    with open(LOG, encoding="utf-8") as f:
        lines = [line for line in f if line.strip()]

    print("■ バッチ（全部読んでから集計）")
    for minute, n in batch_errors_per_minute(lines).items():
        if n:
            print(f"  {minute}  エラー {n}件")

    print("■ ストリーム（1行ずつ処理して、すぐ知らせる）")
    detector = StreamDetector()
    for number, line in enumerate(lines, start=1):
        alert = detector.add(line)
        if alert:
            print(f"  {number}行目を読んだ時点で：{alert}")
