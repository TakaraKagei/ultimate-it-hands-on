# 買い物かごの合計金額と、品物ごとの個数を表示するプログラム
prices = {"りんご": 150, "バナナ": 100, "みかん": 80}
cart = ["りんご", "みかん", "バナナ", "みかん"]

# TODO 1: かごの中の品物の値段を合計して、total に入れよう
total = 0
for item in cart:
    total = total + prices[item]

print("合計:", total, "円")

# TODO 2: 品物ごとの個数を数えて、辞書 counts に入れよう
counts = {}
for item in cart:
    if item not in counts:
        counts[item] = 0
    counts[item] = counts[item] + 1

for item in counts:
    print(item, "×", counts[item])
