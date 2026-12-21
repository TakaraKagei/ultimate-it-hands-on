# 点数を3段階で評価し、合格した人数を数えるプログラム
# 80点以上は「よくできました」、60点以上は「合格」、それ以外は「もう少し」
scores = [92, 55, 78, 60, 31]
passed = 0  # 合格（60点以上）した人数

for score in scores:
    # TODO 1: 点数に合わせて、次のどれかを表示しよう
    if score >= 80:
        print(score, "点: よくできました")
    elif score >= 60:
        print(score, "点: 合格")
    else:
        print(score, "点: もう少し")

    # TODO 2: 60点以上なら、passed を1増やそう
    if score >= 60:
        passed = passed + 1

print("合格した人数:", passed, "人")
