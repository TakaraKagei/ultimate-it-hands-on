# SQLを書いて、データベースから情報を取り出そう
# データの中身は exercises/beginner/db/data/setup.sql を見てください

# TODO 1: 値段が100円以上の商品の「名前」と「値段」を、値段の高い順に取り出そう
# ヒント：SELECT 列 FROM 表 WHERE 条件 ORDER BY 列 DESC
Q1 = """
____
"""

# TODO 2: 注文ごとに「客の名前」「商品名」「個数」を、注文のid順に取り出そう
# ヒント：orders に customers と products を JOIN する
#   SELECT customers.name, products.name, orders.quantity
#   FROM orders
#   JOIN customers ON orders.customer_id = customers.id
#   JOIN ...
Q2 = """
____
"""

# TODO 3: 「みかん」の値段だけを 90 円に変えよう
# 注意：WHERE を忘れると、すべての商品の値段が変わってしまう
Q3 = """
____
"""
