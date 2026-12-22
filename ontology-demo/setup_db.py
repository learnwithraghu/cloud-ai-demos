import sqlite3

PRODUCTS = [
    (1, "MacBook Air", "Laptop"),
    (2, "Pixel 9", "Phone"),
    (3, "Sony WH-1000", "Headphones"),
    (4, "Basic Tee", "T-Shirt"),
    (5, "Running Shoes", "Shoes"),
]

# (id, product_id, amount, status)
ORDERS = [
    (101, 1, 1200, "delivered"),
    (102, 2, 800, "shipped"),
    (103, 3, 150, "refunded"),
    (104, 1, 1100, "cancelled"),
    (105, 4, 25, "delivered"),
    (106, 5, 90, "delivered"),
    (107, 2, 750, "delivered"),
    (108, 3, 120, "delivered"),
]


def main() -> None:
    conn = sqlite3.connect("orders.db")
    conn.executescript(
        """
        DROP TABLE IF EXISTS orders;
        DROP TABLE IF EXISTS products;
        CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT, category TEXT);
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY,
            product_id INTEGER REFERENCES products(id),
            amount REAL,
            status TEXT
        );
        """
    )
    conn.executemany("INSERT INTO products VALUES (?, ?, ?)", PRODUCTS)
    conn.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", ORDERS)
    conn.commit()
    conn.close()
    print(f"Created orders.db with {len(PRODUCTS)} products and {len(ORDERS)} orders.")


if __name__ == "__main__":
    main()
