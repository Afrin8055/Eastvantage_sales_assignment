import sqlite3
import csv
import os

# Database path
db_path = "database/sales.db"
output_file = "output/result_sql.csv"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

query = """
SELECT
    c.customer_id AS Customer,
    c.age AS Age,
    ri.item AS Item,
    SUM(COALESCE(ri.quantity, 0)) AS Quantity
FROM customers c
JOIN receipts r ON c.customer_id = r.customer_id
JOIN receipt_items ri ON r.receipt_id = ri.receipt_id
WHERE c.age BETWEEN 18 AND 35
GROUP BY c.customer_id, c.age, ri.item
HAVING Quantity > 0
ORDER BY c.customer_id;
"""

cursor.execute(query)
rows = cursor.fetchall()

os.makedirs("output", exist_ok=True)

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["Customer", "Age", "Item", "Quantity"])
    writer.writerows(rows)

conn.close()

print(" SQL CSV generated")
