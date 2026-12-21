# テストの点数から、合格か不合格かを表示するプログラム
scores = [85, 42, 70]

for score in scores:
    if score >= 60:
        print(score, "点: 合格")
    else:
        print(score, "点: 不合格")
