"""アクセスログから、監視の数字（可用性・p95・エラーバジェット）を計算するプログラム。

ログの1行： 2026-12-21T10:00:08 GET /api/items 200 51ms
"""
import math

LOG = "12-ops/02-incident/logs/access.log"   # 12章 OPS-002 でも使うログ


def parse(line):
    """1行から (ステータスコード, 応答時間ミリ秒) を取り出す。"""
    parts = line.split()
    # TODO 1: 4つ目（parts[3]）を整数に、5つ目（parts[4]）から "ms" を取り除いて整数にして返そう
    return int(parts[3]), int(parts[4].removesuffix("ms"))


def availability(statuses):
    """5xx（サーバーのエラー）ではないリクエストの割合（0〜1）を返す。"""
    # TODO 2: 500 未満のステータスの数 ÷ 全体の数 を返そう
    good = 0
    for s in statuses:
        if s < 500:
            good += 1
    return good / len(statuses)


def percentile(values, p):
    """小さい順に並べて、p パーセントの位置にある値を返す（p95 なら、95% はこれ以下）。"""
    ordered = sorted(values)
    # TODO 3: 位置は「全体の数 × p ÷ 100 を切り上げた番号」（1から数える）。リストの番号は0からなので、1を引く
    index = math.ceil(len(ordered) * p / 100) - 1
    return ordered[max(index, 0)]


def error_budget_minutes(slo, days=30):
    """SLO（例：0.999）のとき、days 日のうち止まってよい分数を返す。"""
    return days * 24 * 60 * (1 - slo)


if __name__ == "__main__":
    with open(LOG, encoding="utf-8") as f:
        rows = [parse(line) for line in f if line.strip()]
    statuses = [s for s, _ in rows]
    times = [t for _, t in rows]
    print(f"リクエスト数：{len(rows)}")
    print(f"可用性　　　：{availability(statuses):.2%}")
    print(f"p50 の応答　：{percentile(times, 50)}ms")
    print(f"p95 の応答　：{percentile(times, 95)}ms")
    print(f"SLO 99.9% の、30日のエラーバジェット：{error_budget_minutes(0.999):.1f}分")
