# 税込み価格を計算する関数を作ろう


def price_with_tax(price):
    """税抜き価格 price を受け取り、10%の消費税を足した金額（整数）を返す。

    price がマイナスのときは ValueError を起こす。
    """
    # TODO 1: price がマイナスなら、ValueError を起こそう
    # ヒント：raise ValueError("価格はマイナスにできません")
    ____

    # TODO 2: 税込み価格を計算して返そう（1円未満は切り捨て）
    # ヒント：price + price // 10
    ____


if __name__ == "__main__":
    print(price_with_tax(360), "円")
    print(price_with_tax(1000), "円")
