# SQLを書いて、データベースから情報を取り出そう
# データの中身は exercises/beginner/db/data/setup.sql を見てください

# TODO 1: 値段が100円以上の商品の「名前」と「値段」を、値段の高い順に取り出そう
Q1 = """
SELECT name, price
FROM products
WHERE price >= 100
ORDER BY price DESC
"""

# TODO 2: 注文ごとに「客の名前」「商品名」「個数」を、注文のid順に取り出そう
Q2 = """
SELECT customers.name, products.name, orders.quantity
FROM orders
JOIN customers ON orders.customer_id = customers.id
JOIN products ON orders.product_id = products.id
ORDER BY orders.id
"""

# TODO 3: 「みかん」の値段だけを 90 円に変えよう
Q3 = """
UPDATE products
SET price = 90
WHERE name = 'みかん'
"""
