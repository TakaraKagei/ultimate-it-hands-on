"""買い物の合計金額を計算するモジュール。"""


def total_price(prices):
    """値段のリストを受け取り、合計金額を返す。"""
    total = 0
    for price in prices:
        total = total + price
    return total
