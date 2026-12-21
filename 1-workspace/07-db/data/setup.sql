-- 練習用のお店のデータ
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS products;

CREATE TABLE products (
    id       INTEGER PRIMARY KEY,
    name     TEXT    NOT NULL,
    price    INTEGER NOT NULL,
    category TEXT    NOT NULL
);

CREATE TABLE customers (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL
);

CREATE TABLE orders (
    id          INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(id),
    product_id  INTEGER NOT NULL REFERENCES products(id),
    quantity    INTEGER NOT NULL
);

INSERT INTO products (id, name, price, category) VALUES
    (1, 'りんご', 150, '果物'),
    (2, 'バナナ', 100, '果物'),
    (3, 'みかん', 80, '果物'),
    (4, '牛乳', 200, '飲み物'),
    (5, 'お茶', 120, '飲み物');

INSERT INTO customers (id, name, city) VALUES
    (1, '山田', '東京'),
    (2, '佐藤', '大阪'),
    (3, '鈴木', '東京');

INSERT INTO orders (id, customer_id, product_id, quantity) VALUES
    (1, 1, 1, 3),
    (2, 1, 4, 1),
    (3, 2, 2, 5),
    (4, 3, 3, 10),
    (5, 3, 1, 2),
    (6, 2, 5, 2);
