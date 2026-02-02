import sqlite3
import os

# Database path
os.makedirs("database", exist_ok=True)
db_path = "database/sales.db"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# =========================
# CREATE TABLES
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    age INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS receipts (
    receipt_id INTEGER PRIMARY KEY,
    customer_id INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS receipt_items (
    receipt_id INTEGER,
    item TEXT,
    quantity INTEGER
)
""")

# =========================
# INSERT DUMMY DATA
# =========================

# Customers
cursor.executemany(
    "INSERT INTO customers VALUES (?, ?)",
    [
        (1, 21),
        (2, 23),
        (3, 35),
        (4, 40)   # age > 35 (should be ignored)
    ]
)

# Receipts
cursor.executemany(
    "INSERT INTO receipts VALUES (?, ?)",
    [
        (101, 1),
        (102, 1),
        (103, 2),
        (104, 3),
        (105, 4)
    ]
)

# Receipt items
cursor.executemany(
    "INSERT INTO receipt_items VALUES (?, ?, ?)",
    [
        (101, 'x', 5),
        (102, 'x', 5),
        (103, 'x', 1),
        (103, 'y', 1),
        (103, 'z', 1),
        (104, 'z', 1),
        (104, 'z', 1),
        (105, 'x', None)   # NULL quantity
    ]
)

conn.commit()
conn.close()

print("✅ Dummy database created successfully")
