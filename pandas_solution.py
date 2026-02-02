import sqlite3
import pandas as pd
import os

db_path = "database/sales.db"
output_file = "output/result_pandas.csv"

conn = sqlite3.connect(db_path)

customers = pd.read_sql("SELECT * FROM customers", conn)
receipts = pd.read_sql("SELECT * FROM receipts", conn)
items = pd.read_sql("SELECT * FROM receipt_items", conn)

df = customers.merge(receipts, on="customer_id")
df = df.merge(items, on="receipt_id")

df = df[(df["age"] >= 18) & (df["age"] <= 35)]

df["quantity"] = df["quantity"].fillna(0)

result = (
    df.groupby(["customer_id", "age", "item"], as_index=False)
    .agg({"quantity": "sum"})
)

result = result[result["quantity"] > 0]

result.columns = ["Customer", "Age", "Item", "Quantity"]

os.makedirs("output", exist_ok=True)
result.to_csv(output_file, sep=";", index=False)

conn.close()

print("Pandas CSV generated")
