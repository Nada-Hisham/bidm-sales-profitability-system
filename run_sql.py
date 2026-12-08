import sqlite3
import pandas as pd

# Connect to an in-memory SQLite database and load the tables
conn = sqlite3.connect(":memory:")

tables = ["Fact_Sales", "Dim_Customer", "Dim_Product", "Dim_Location", "Dim_Date"]
for table in tables:
    df = pd.read_csv(f"{table}.csv")
    df.to_sql(table, conn, index=False, if_exists="replace")

# Read the OLAP queries 
with open("olap_queries.sql", "r", encoding="utf-8") as f:
    sql_script = f.read()

queries = [q.strip() for q in sql_script.split(";") if q.strip()]

titles = [
    "1. SLICE (Year == 2014 across Product Categories)",
    "2. DICE (Year == 2014, Market == 'APAC', Segment == 'Consumer')",
    "3. ROLL-UP (Aggregating Sales & Profit by Year & Quarter)",
    "4. DRILL-DOWN (Market -> Region -> Top Countries by Sales)",
    "5. PIVOT (Sales by Category and Customer Segment)",
]

for title, query in zip(titles, queries):
    print(f"\n--- {title} ---")
    result = pd.read_sql_query(query, conn)
    print(result.head(10).to_string(index=False))

conn.close()