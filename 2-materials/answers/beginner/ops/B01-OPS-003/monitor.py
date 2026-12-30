"""Webサーバーを定期的に確かめ、続けて失敗したら知らせる、小さな監視ツール（第4部のまとめ）。

1回の失敗ですぐ知らせると、たまたまの失敗で何度も起こされてしまいます。
「3回続けて失敗したら知らせる」「直ったら知らせる」とするのが、よくある工夫です。
"""
import sys
import time
import urllib.request


def check(url, timeout=2):
    """URL にアクセスし、(成功したか, かかったミリ秒) を返す。200番台なら成功。"""
    start = time.perf_counter()
    try:
        # TODO 1: urllib.request.urlopen(url, timeout=timeout) で開き、ステータス（status）が 200〜299 なら ok を True にしよう
        with urllib.request.urlopen(url, timeout=timeout) as response:
            ok = 200 <= response.status < 300
    except OSError:          # つながらない・時間切れ・404 や 500（HTTPError）など
        ok = False
    return ok, round((time.perf_counter() - start) * 1000)


class Alerter:
    """結果を順に受け取り、知らせるべきときに文字列を返す。"""

    def __init__(self, threshold=3):
        self.threshold = threshold
        self.failures = 0        # 続けて失敗した回数
        self.alerting = False    # 今、異常を知らせている最中か

    def record(self, ok):
        """1回分の結果（成功なら True）を受け取り、"ALERT"・"RECOVERED"・None のどれかを返す。"""
        # TODO 2: 成功したとき：知らせている最中なら "RECOVERED" を返し、状態を戻す。
        #         失敗したとき：回数を1増やし、threshold 回目で1回だけ "ALERT" を返す。
        #         それ以外は None を返す
        if ok:
            self.failures = 0
            if self.alerting:
                self.alerting = False
                return "RECOVERED"
            return None
        self.failures += 1
        if self.failures == self.threshold:
            self.alerting = True
            return "ALERT"
        return None


if __name__ == "__main__":
    url = "http://localhost:8011/"
    if len(sys.argv) > 1:              # 確かめる URL を指定されたら、そこにする
        url = sys.argv[1]
    alerter = Alerter()
    print(f"{url} を2秒ごとに確かめます。Ctrl+C で終わります。")
    try:
        while True:
            ok, ms = check(url)
            event = alerter.record(ok)
            mark = "NG "
            if ok:
                mark = "OK "
            if event is None:
                event = ""
            print(f"{time.strftime('%H:%M:%S')} {mark} {ms}ms {event}")
            time.sleep(2)
    except KeyboardInterrupt:
        print("\n終わります")
