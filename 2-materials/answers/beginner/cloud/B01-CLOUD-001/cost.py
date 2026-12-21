"""サーバーを「クラウドで借りる」場合と「自分で買う（オンプレミス）」場合の、1か月の費用を比べるプログラム。

注意：ここで使う金額は、計算の練習のための架空の値です。実際の料金は、各社の公式サイトで確かめましょう。
"""

CLOUD_PRICE_PER_HOUR = 25        # クラウドのサーバー1台を1時間借りる料金（円、架空）
SERVER_PRICE = 360_000           # サーバー1台を買う値段（円、架空）
SERVER_LIFE_MONTHS = 36          # 買ったサーバーを使う期間（か月）
UPKEEP_PER_MONTH = 5_000         # 1台あたりの毎月の電気代・場所代など（円、架空）
DAYS_PER_MONTH = 30


def cloud_monthly(servers, hours_per_day):
    """クラウドで、servers 台を1日 hours_per_day 時間ずつ使ったときの、1か月の料金を返す。"""
    # TODO 1: 台数 × 1日の時間 × 30日 × 1時間の料金 を返そう（従量課金）
    return servers * hours_per_day * DAYS_PER_MONTH * CLOUD_PRICE_PER_HOUR


def onprem_monthly(servers):
    """servers 台を買って使うときの、1か月あたりの費用を返す。

    買った値段を使う期間で割った「1か月分」と、毎月の電気代などを足す。
    使っていない時間があっても、費用は変わらない。
    """
    # TODO 2: 台数 × (サーバーの値段 ÷ 使う期間 + 毎月の電気代など) を返そう
    return servers * (SERVER_PRICE / SERVER_LIFE_MONTHS + UPKEEP_PER_MONTH)


def cheaper(servers, hours_per_day):
    """クラウドとオンプレミスで、安いほうの名前（"クラウド" か "オンプレミス"）を返す。同じならクラウド。"""
    # TODO 3: cloud_monthly と onprem_monthly を比べて、安いほうの名前を返そう
    if cloud_monthly(servers, hours_per_day) <= onprem_monthly(servers):
        return "クラウド"
    return "オンプレミス"


if __name__ == "__main__":
    cases = [
        ("社内ツール（1台・毎日 8時間だけ）", 1, 8),
        ("ネットショップ（2台・24時間）", 2, 24),
        ("セールの1か月だけ（10台・24時間）", 10, 24),
    ]
    print("※ 金額は練習用の架空の値です")
    for name, servers, hours in cases:
        print(f"\n{name}")
        print(f"  クラウド    : {cloud_monthly(servers, hours):>9,.0f} 円/月")
        print(f"  オンプレミス: {onprem_monthly(servers):>9,.0f} 円/月")
        print(f"  → 安いのは {cheaper(servers, hours)}")
