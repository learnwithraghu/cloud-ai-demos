import sqlite3

db = sqlite3.connect("orders.db")

db.executescript("""
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;

CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT, category TEXT);
CREATE TABLE orders (id INTEGER PRIMARY KEY, product_id INTEGER, amount REAL, status TEXT);
""")

# Note: there is no "Electronics" category in the data
db.executemany("INSERT INTO products VALUES (?, ?, ?)", [
    (1, "MacBook Air", "Laptop"),
    (2, "Pixel 9", "Phone"),
    (3, "Sony WH-1000", "Headphones"),
    (4, "Basic Tee", "T-Shirt"),
    (5, "Running Shoes", "Shoes"),
])

# Note: some orders were cancelled or refunded
db.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", [
    (101, 1, 1200, "delivered"),
    (102, 2, 800, "shipped"),
    (103, 3, 150, "refunded"),
    (104, 1, 1100, "cancelled"),
    (105, 4, 25, "delivered"),
    (106, 5, 90, "delivered"),
    (107, 2, 750, "delivered"),
    (108, 3, 120, "delivered"),
])

db.commit()
print("Created orders.db with 5 products and 8 orders.")
