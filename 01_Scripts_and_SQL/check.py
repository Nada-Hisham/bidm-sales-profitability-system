import pandas as pd

fact = pd.read_csv("Fact_Sales.csv")
customer = pd.read_csv("Dim_Customer.csv")
product = pd.read_csv("Dim_Product.csv")
location = pd.read_csv("Dim_Location.csv")
date = pd.read_csv("Dim_Date.csv")

print("FACT ROWS:", len(fact))

checks = {
    "Customer_Key": customer,
    "Product_Key": product,
    "Location_Key": location,
    "Date_Key": date
}

for key, table in checks.items():
    print("\n", key)
    print("Unique keys:", table[key].nunique())
    print("Duplicate keys:", table[key].duplicated().sum())
    print("Missing keys in Fact:", fact[key].isna().sum())
    print("Unmatched keys:", 
          len(set(fact[key].dropna()) - set(table[key].dropna())))

print("\nQUALITY CHECK COMPLETED")