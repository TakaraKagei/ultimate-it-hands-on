# 税込み合計を計算するプログラム
# 消費税は10%とし、1円未満は切り捨てる
price = 120
count = 3
total = price * count

# TODO 1: 消費税の金額を計算して、変数 tax に入れよう
#         ヒント：total を 10 で割る。小数を出さない割り算は「//」
tax = total // 10

# TODO 2: 税込み合計を計算して、変数 total_with_tax に入れよう
total_with_tax = total + tax

print("税込み合計:", total_with_tax, "円")
