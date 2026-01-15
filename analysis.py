import pandas as pd
import sqlite3

# Load CSV
df = pd.read_csv("data/sales.csv")

# Create SQLite DB
conn = sqlite3.connect("sales.db")
df.to_sql("sales", conn, if_exists="replace", index=False)

# SQL Query: Total sales per customer
query = """
SELECT customer_name,
       SUM(quantity * price) AS total_sales
FROM sales
GROUP BY customer_name
ORDER BY total_sales DESC;
"""

result = pd.read_sql(query, conn)
print(result)

conn.close()
