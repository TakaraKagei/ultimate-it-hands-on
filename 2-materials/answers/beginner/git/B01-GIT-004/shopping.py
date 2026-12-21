"""買い物の合計金額を計算するモジュール。"""

import os

# クーポンサービスのキーは、コードに書かず環境変数から読む
COUPON_API_KEY = os.environ.get("COUPON_API_KEY", "")

COUPON_THRESHOLD = 5000  # この金額以上で割引する
COUPON_RATE_PERCENT = 10  # 割引率（%）


def total_price(prices):
    """値段のリストを受け取り、合計金額を返す。"""
    total = 0
    for price in prices:
        total = total + price
    return total


def apply_coupon(total):
    """合計金額が5000円以上なら10%引きにした金額を返す（1円未満は切り捨て）。"""
    if total >= COUPON_THRESHOLD:
        return total - total * COUPON_RATE_PERCENT // 100
    return total
